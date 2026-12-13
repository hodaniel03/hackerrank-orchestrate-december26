"""Independent evaluator for the campaign agent.

    python3 code/evaluation/main.py            # scored run: ./output.csv + code/traces/
    python3 code/evaluation/main.py --samples  # sample run: code/runs/sample_output.csv + code/runs/sample_traces/
                                               #   and a diff against dataset/sample_output.csv
    python3 code/evaluation/main.py --judge    # add the optional LLM judge (skipped without credentials)

Every check below recomputes its expectation from the raw dataset tables (agent/data.py loaders only).
It deliberately does not import agent.engine / agent.planner / agent.compose, so a bug there shows up
here as a disagreement instead of being echoed. agent.rules.parse is used only to read the constraints
stated in the question text.

Verdict per case: FAIL if any hard check fails, WARN if only soft checks fail, otherwise PASS.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import math
import os
import re
import sys
from collections import Counter, OrderedDict
from typing import Optional

HERE = os.path.dirname(os.path.abspath(__file__))
CODE_DIR = os.path.dirname(HERE)
sys.path.insert(0, CODE_DIR)

from agent import data  # noqa: E402
from agent import rules as R  # noqa: E402  (question constraints only)

HEADER = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
          "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale"]
JSON_COLS = [c for c in HEADER if c.endswith("_json")]
TOL = 0.01
JUDGE_MODEL = "claude-haiku-5-5"

FAIL, WARN = "FAIL", "WARN"
AREAS = ("structure", "evidence", "reasoning", "decision")


# =====================================================================================
# Independent recomputation from raw tables
# =====================================================================================

def _fnum(x) -> Optional[float]:
    if x is None or x == "":
        return None
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def close(a, b, tol: float = TOL) -> bool:
    if a is None or b is None:
        return a is None and b is None
    try:
        return abs(float(a) - float(b)) <= tol + 1e-9
    except (TypeError, ValueError):
        return False


def money(x) -> str:
    if x is None:
        return "n/a"
    x = float(x)
    return f"${x:,.0f}" if abs(x - round(x)) < 1e-9 else f"${x:,.2f}"


class Index:
    """Own indexes over the raw tables, built once."""

    def __init__(self):
        self.scopes = {r["scope_id"]: r for r in data.table("case_scopes")}
        self.case_scopes: dict[str, list[dict]] = {}
        for r in data.table("case_scopes"):
            if r["case_id"]:
                self.case_scopes.setdefault(r["case_id"], []).append(r)
        self.deliveries = {r["delivery_id"]: r for r in data.table("delivery_report")}
        self.dels_by_scope_ad: dict[tuple, list[dict]] = {}
        for r in data.table("delivery_report"):
            self.dels_by_scope_ad.setdefault((r["scope_id"], r["ad_id"]), []).append(r)
        self.outcomes = {r["report_id"]: r for r in data.table("outcome_reports")}
        self.out_by_del_ev: dict[tuple, list[dict]] = {}
        for r in data.table("outcome_reports"):
            self.out_by_del_ev.setdefault((r["delivery_id"], r["event"]), []).append(r)
        self.secondary = {r["report_id"]: r for r in data.table("secondary_reports")}
        self.sec_by_del_metric: dict[tuple, list[dict]] = {}
        for r in data.table("secondary_reports"):
            self.sec_by_del_metric.setdefault((r["delivery_id"], r["metric"]), []).append(r)
        self.limits = {r["limit_id"]: r for r in data.table("ad_limits")}
        self.limits_by_scope_ad: dict[tuple, list[dict]] = {}
        for r in data.table("ad_limits"):
            self.limits_by_scope_ad.setdefault((r["scope_id"], r["ad_id"]), []).append(r)
        self.ab_rows: dict[str, list[dict]] = {}
        self.ab_by_delivery: dict[str, set] = {}
        self.arm_ids: set = set()
        for r in data.table("ab_tests"):
            self.ab_rows.setdefault(r["comparison_id"], []).append(r)
            self.ab_by_delivery.setdefault(r["delivery_id"], set()).add(r["comparison_id"])
            self.arm_ids.add(r["arm_id"])
        self.segments = {r["segment_report_id"]: r for r in data.table("video_segment_metrics")}
        self.ads = {r["ad_id"]: r for r in data.table("ads")}
        self.briefs = data.brief_by_campaign()
        self.brief_paths = {b["path"] for b in self.briefs.values()}


IDX: Optional[Index] = None


def latest_visible(reports: list[dict], as_of: str) -> Optional[dict]:
    vis = [r for r in reports if r["reported_on"] <= as_of]
    if not vis:
        return None
    return sorted(vis, key=lambda r: r["reported_on"])[-1]


def outcome_status(delivery_id: str, event: str, as_of: str) -> tuple[str, Optional[int], Optional[str]]:
    reps = IDX.out_by_del_ev.get((delivery_id, event), [])
    snap = latest_visible(reps, as_of)
    if snap is None:
        later = any(r["reported_on"] > as_of for r in reps)
        return ("pending" if later else "unavailable"), None, None
    if snap["count"] is None:
        return "pending", None, snap["report_id"]
    return "confirmed", int(snap["count"]), snap["report_id"]


def secondary_status(delivery_id: str, metric: str, as_of: str):
    """-> (status, numerator, denominator, report_id)"""
    reps = IDX.sec_by_del_metric.get((delivery_id, metric), [])
    snap = latest_visible(reps, as_of)
    if snap is None:
        later = any(r["reported_on"] > as_of for r in reps)
        return ("pending" if later else "unavailable"), None, None, None
    if snap["numerator"] is None:
        return "pending", None, snap["denominator"], snap["report_id"]
    return "confirmed", int(snap["numerator"]), snap["denominator"], snap["report_id"]


def compare_op(value: float, op: str, limit: float) -> Optional[bool]:
    v = round(value, 9)
    return {"<=": v <= limit, ">=": v >= limit, "<": v < limit, ">": v > limit}.get(op)


def pool(req: dict, delivery_ids: list[str]) -> dict:
    """Pool outcomes and the secondary metric across deliveries that ran by the cutoff."""
    as_of = req["as_of"]
    dels = [IDX.deliveries[d] for d in delivery_ids if d in IDX.deliveries]
    dels = [d for d in dels if d["delivery_date"] <= as_of]
    spend = sum(float(d["spend_usd"]) for d in dels)
    outs = [outcome_status(d["delivery_id"], req["success_event"], as_of) for d in dels]
    secs = [secondary_status(d["delivery_id"], req["secondary_metric"], as_of) for d in dels]
    if not dels:
        ost, ocount = "unavailable", None
    elif all(o[0] == "confirmed" for o in outs):
        ost, ocount = "confirmed", sum(o[1] for o in outs)
    elif any(o[0] == "pending" for o in outs):
        ost, ocount = "pending", None
    else:
        ost, ocount = "unavailable", None
    if not dels:
        sst, n, dd = "unavailable", None, None
    elif all(s[0] == "confirmed" for s in secs):
        n, dd = sum(s[1] for s in secs), sum(s[2] or 0 for s in secs)
        sst = "confirmed" if dd > 0 else "unavailable"
    elif any(s[0] == "pending" for s in secs):
        sst, n, dd = "pending", None, None
    else:
        sst, n, dd = "unavailable", None, None
    sval = 100.0 * n / dd if sst == "confirmed" else None
    meets = compare_op(sval, req["secondary_operator"], float(req["secondary_limit_pct"])) if sval is not None else None
    return {
        "deliveries": [d["delivery_id"] for d in dels],
        "spend": spend,
        "out_status": ost,
        "outcomes": ocount,
        "out_ids": [o[2] for o in outs if o[2]],
        "sec_status": sst,
        "num": n if sst == "confirmed" else None,
        "den": dd if sst == "confirmed" else None,
        "sec_value": sval,
        "sec_ids": [s[3] for s in secs if s[3]],
        "meets": meets,
    }


PROVISIONAL = re.compile(r"provisional|preliminary|unsigned|supersede", re.I)


def is_provisional(reason: str) -> bool:
    return bool(PROVISIONAL.search(reason)) and not reason.startswith("Signed")


def effective_limit(scope_id: str, ad_id: str, as_of: str) -> Optional[dict]:
    """Latest limit effective and reported by the cutoff; a signed row beats a provisional one on the same date."""
    rows = [l for l in IDX.limits_by_scope_ad.get((scope_id, ad_id), [])
            if l["effective_on"] <= as_of and l["reported_on"] <= as_of]
    if not rows:
        return None
    rows.sort(key=lambda l: (l["effective_on"], 0 if is_provisional(l["reason"]) else 1, l["reported_on"],
                             l["limit_id"]))
    return rows[-1]


BLOCK_RE = re.compile(r"Signed indivisible booking[^$]*\$([0-9][0-9,]*(?:\.[0-9]+)?) total")
FINANCE_RE = re.compile(r"Signed account finance terms for this full \$([0-9][0-9,]*(?:\.[0-9]+)?) booking\. "
                        r"Contribution is \$([0-9][0-9,]*(?:\.[0-9]+)?)")


def signed_term_row(scope_id: str, ad_id: str, as_of: str, pattern: re.Pattern) -> Optional[dict]:
    """Latest visible limit row whose reason carries the signed booking/finance terms."""
    rows = [l for l in IDX.limits_by_scope_ad.get((scope_id, ad_id), [])
            if l["effective_on"] <= as_of and l["reported_on"] <= as_of and pattern.search(l["reason"])]
    return sorted(rows, key=lambda l: (l["effective_on"], l["reported_on"]))[-1] if rows else None


class CaseModel:
    """Everything the evaluator independently knows about one request."""

    def __init__(self, req: dict):
        self.req = req
        self.as_of = req["as_of"]
        self.budget = float(req["budget_usd"])
        self.rr = R.parse(req["question"])
        self.scopes = {s["scope_id"]: s for s in IDX.case_scopes.get(req["case_id"], [])}
        self.eligible = {k for k, s in self.scopes.items() if s["eligible"] == 1}
        self.cands: dict[tuple, dict] = {}
        for (sid, ad), dels in IDX.dels_by_scope_ad.items():
            if sid in self.scopes:
                c = pool(req, [d["delivery_id"] for d in dels])
                c["limit"] = effective_limit(sid, ad, self.as_of)
                c["primary_cpo"] = c["spend"] / c["outcomes"] if c["outcomes"] else None
                c["net"] = self._net(ad, c)
                self.cands[(sid, ad)] = c

    def value_per(self, ad: str) -> Optional[float]:
        rr = self.rr
        if rr.per_ad_value and ad in rr.per_ad_value and (not rr.per_ad_value_date or rr.per_ad_value_date <= self.as_of):
            return rr.per_ad_value[ad]
        v = _fnum(self.req.get("outcome_value_usd"))
        if v is None:
            return None
        return v - (_fnum(self.req.get("incentive_cost_usd")) or 0.0)

    def _net(self, ad: str, c: dict) -> Optional[float]:
        vp = self.value_per(ad)
        if vp is None or c["outcomes"] is None:
            return None
        return c["outcomes"] * vp - c["spend"]

    def primary(self, name: str, sid: str, ad: str) -> Optional[float]:
        c = self.cands[(sid, ad)]
        if c["out_status"] != "confirmed":
            return None
        if name == "cost_per_outcome":
            return c["primary_cpo"]
        if name in ("confirmed_outcomes", "max_confirmed_outcomes", "qualifying_outcomes"):
            return float(c["outcomes"])
        if name == "net_value":
            return c["net"]
        return None

    def expected_primary_name(self) -> str:
        o = self.req["objective"]
        if o == "max_confirmed_outcomes":
            return "confirmed_outcomes"
        return o

    def rank_value(self, sid: str, ad: str) -> Optional[float]:
        """Lower is better. Efficiency per dollar for the objective."""
        c = self.cands[(sid, ad)]
        if c["out_status"] != "confirmed" or not c["spend"]:
            return None
        o = self.req["objective"]
        if o == "cost_per_outcome":
            return c["primary_cpo"]
        if o == "max_confirmed_outcomes":
            return -c["outcomes"] / c["spend"]
        if o == "net_value":
            if c["net"] is None:
                return c["primary_cpo"]
            return -c["net"] / c["spend"]
        return None

    def fundable(self, sid: str, ad: str) -> tuple[bool, str]:
        if sid not in self.eligible:
            return False, "ineligible scope"
        c = self.cands.get((sid, ad))
        if c is None:
            return False, "no delivery history"
        if c["out_status"] != "confirmed":
            return False, f"outcomes {c['out_status']}"
        if c["meets"] is not True:
            return False, f"secondary {c['sec_status']}" + ("" if c["sec_status"] != "confirmed" else " fails limit")
        if self.rr.min_outcomes and c["outcomes"] < self.rr.min_outcomes:
            return False, f"below {self.rr.min_outcomes} confirmed outcomes"
        lim = c["limit"]
        if lim is not None and lim["max_spend_usd"] is not None and float(lim["max_spend_usd"]) <= 0:
            return False, f"zero ad limit ({lim['limit_id']})"
        return True, ""


# =====================================================================================
# Result bookkeeping
# =====================================================================================

class CaseResult:
    def __init__(self, case_id: str):
        self.case_id = case_id
        self.issues: list[dict] = []
        self.notes: dict[str, list[str]] = {a: [] for a in AREAS}

    def add(self, sev: str, area: str, cat: str, msg: str):
        self.issues.append({"severity": sev, "area": area, "category": cat, "message": msg})

    def note(self, area: str, msg: str):
        self.notes[area].append(msg)

    @property
    def verdict(self) -> str:
        sevs = {i["severity"] for i in self.issues}
        return FAIL if FAIL in sevs else (WARN if WARN in sevs else "PASS")

    def reason(self) -> str:
        if not self.issues:
            return "All structural, evidence, metric and decision checks agree with the independent recomputation."
        top = [i for i in self.issues if i["severity"] == self.verdict]
        cats = Counter(i["category"] for i in top)
        first = top[0]["message"]
        more = f" (+{len(top) - 1} more)" if len(top) > 1 else ""
        return f"{', '.join(cats)}: {first}{more}"


# =====================================================================================
# File-level structure
# =====================================================================================

def read_output(path: str, glob_issues: list[str]) -> "OrderedDict[str, dict]":
    rows: "OrderedDict[str, dict]" = OrderedDict()
    if not os.path.exists(path):
        glob_issues.append(f"output file missing: {path}")
        return rows
    raw = open(path, "rb").read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as e:
        glob_issues.append(f"not UTF-8: {e}")
        text = raw.decode("utf-8", errors="replace")
    if text.startswith("﻿"):
        glob_issues.append("file starts with a UTF-8 BOM")
        text = text[1:]
    if "\r" in text:
        glob_issues.append("CRLF / CR line endings found (expected LF)")
    rdr = csv.reader(io.StringIO(text, newline=""))
    try:
        header = next(rdr)
    except StopIteration:
        glob_issues.append("empty output file")
        return rows
    if header != HEADER:
        glob_issues.append(f"header mismatch: {header}")
    for i, rec in enumerate(rdr, 2):
        if not rec:
            continue
        if len(rec) != len(HEADER):
            glob_issues.append(f"line {i}: {len(rec)} columns")
            rec = (rec + [""] * len(HEADER))[:len(HEADER)]
        row = dict(zip(HEADER, rec))
        if row["case_id"] in rows:
            glob_issues.append(f"duplicate case_id {row['case_id']}")
            continue
        rows[row["case_id"]] = row
    return rows


def parse_row(row: dict, res: CaseResult) -> dict:
    """Parse JSON cells; structure issues are hard failures."""
    parsed = {}
    for col in JSON_COLS:
        cell = row.get(col, "")
        try:
            val = json.loads(cell)
        except Exception as e:  # noqa: BLE001
            res.add(FAIL, "structure", "structure.json_parse", f"{col} is not valid JSON ({e})")
            parsed[col] = []
            continue
        if not isinstance(val, list) or not all(isinstance(x, dict) for x in val):
            res.add(FAIL, "structure", "structure.json_shape", f"{col} is not an array of objects")
            val = [x for x in val if isinstance(x, dict)] if isinstance(val, list) else []
        if "\n" in cell or "\r" in cell:
            res.add(FAIL, "structure", "structure.not_compact", f"{col} spans several lines")
        elif cell not in (json.dumps(val, ensure_ascii=False, separators=(",", ":")),
                          json.dumps(val, ensure_ascii=True, separators=(",", ":"))):
            res.add(WARN, "structure", "structure.not_compact", f"{col} is not compact single-line JSON")
        parsed[col] = val
    u = row.get("unallocated_budget_usd", "")
    parsed["unallocated"] = _fnum(u)
    if parsed["unallocated"] is None or not re.fullmatch(r"-?\d+(\.\d+)?", u.strip()):
        res.add(FAIL, "structure", "structure.unallocated_not_numeric", f"unallocated_budget_usd={u!r}")
    parsed["rationale"] = row.get("rationale", "")
    return parsed


# =====================================================================================
# Per-case checks
# =====================================================================================

def key_of(entry: dict) -> tuple:
    scope = entry.get("scope") or {}
    return (scope.get("scope_id") if isinstance(scope, dict) else None, entry.get("ad_variant_id"))


def check_decision(cm: CaseModel, p: dict, res: CaseResult, trace_plan: Optional[dict]):
    req = cm.req
    allocs = p["allocations_json"]
    unalloc = p["unallocated"]
    total = 0.0
    per_scope: dict[str, float] = {}
    per_pair: dict[tuple, float] = {}
    per_ad: dict[str, float] = {}
    for a in allocs:
        sid, ad = key_of(a)
        amt = _fnum(a.get("allocation_usd"))
        if amt is None:
            res.add(FAIL, "structure", "structure.allocation_amount", f"{ad}@{sid} has no numeric allocation_usd")
            continue
        if amt < 0:
            res.add(FAIL, "decision", "budget.negative", f"{ad}@{sid} allocation {amt} is negative")
        total += amt
        per_scope[sid] = per_scope.get(sid, 0.0) + amt
        per_pair[(sid, ad)] = per_pair.get((sid, ad), 0.0) + amt
        per_ad[ad] = per_ad.get(ad, 0.0) + amt

    # ---- budget
    if unalloc is not None:
        if unalloc < -1e-9:
            res.add(FAIL, "decision", "budget.negative", f"unallocated {unalloc} is negative")
        if not close(total + unalloc, cm.budget):
            res.add(FAIL, "decision", "budget.reconcile",
                    f"allocations {money(total)} + unallocated {money(unalloc)} != budget {money(cm.budget)}")
    if total > cm.budget + TOL:
        res.add(FAIL, "decision", "budget.overspend", f"allocations {money(total)} exceed budget {money(cm.budget)}")

    # ---- eligibility, caps, secondary
    for (sid, ad), amt in per_pair.items():
        if sid not in cm.scopes:
            res.add(FAIL, "decision", "eligibility.foreign_scope", f"{ad}@{sid}: scope is not one of this case's scopes")
            continue
        if sid not in cm.eligible:
            res.add(FAIL, "decision", "eligibility.ineligible_scope", f"{ad}@{sid}: scope has eligible=0")
        c = cm.cands.get((sid, ad))
        if c is None:
            res.add(FAIL, "decision", "eligibility.no_history", f"{ad}@{sid}: no delivery history for this ad in scope")
            continue
        lim = c["limit"]
        if lim is not None and lim["max_spend_usd"] is not None:
            cap = float(lim["max_spend_usd"])
            if cap <= 0:
                res.add(FAIL, "decision", "caps.zero_limit", f"{ad}@{sid}: effective limit {lim['limit_id']} is $0")
            elif amt > cap + TOL:
                res.add(FAIL, "decision", "caps.ad_limit", f"{ad}@{sid}: {money(amt)} > ad limit {money(cap)} ({lim['limit_id']})")
        if c["out_status"] != "confirmed":
            res.add(FAIL, "decision", "objective.unsettled_primary", f"{ad}@{sid}: funded with outcomes {c['out_status']} at cutoff")
        if c["sec_status"] != "confirmed":
            res.add(FAIL, "decision", "secondary.unsettled",
                    f"{ad}@{sid}: funded with secondary {c['sec_status']} at cutoff (reports {','.join(c['sec_ids']) or 'none'})")
        elif c["meets"] is False:
            res.add(FAIL, "decision", "secondary.fails_limit",
                    f"{ad}@{sid}: funded at {c['sec_value']:.2f}% vs {req['secondary_operator']} {req['secondary_limit_pct']}%")
        if cm.rr.min_outcomes and c["outcomes"] is not None and c["outcomes"] < cm.rr.min_outcomes:
            res.add(FAIL, "decision", "constraint.min_outcomes",
                    f"{ad}@{sid}: {c['outcomes']} confirmed outcomes < required {cm.rr.min_outcomes}")
    for sid, amt in per_scope.items():
        s = cm.scopes.get(sid)
        if s and s["max_spend_usd"] is not None and amt > float(s["max_spend_usd"]) + TOL:
            res.add(FAIL, "decision", "caps.scope_cap", f"{sid}: {money(amt)} > scope cap {money(s['max_spend_usd'])}")
    for sc in cm.rr.shared_caps:
        amt_cap = sc.amount_at(cm.as_of)
        used = sum(per_ad.get(a, 0.0) for a in sc.ads)
        if amt_cap is not None and used > amt_cap + TOL:
            res.add(FAIL, "decision", "caps.shared_cap", f"{'+'.join(sc.ads)}: {money(used)} > shared cap {money(amt_cap)}")

    # ---- mode-specific objective checks
    if cm.rr.block_mode or cm.rr.alternatives_mode:
        check_single_pick(cm, per_pair, res)
    else:
        check_greedy(cm, per_pair, per_scope, per_ad, unalloc, res, trace_plan)

    # decision notes
    if allocs:
        parts = []
        for (sid, ad), amt in per_pair.items():
            c = cm.cands.get((sid, ad)) or {}
            s = cm.scopes.get(sid) or {}
            lim = c.get("limit")
            bits = [f"{ad}@{sid} {money(amt)}"]
            if s.get("max_spend_usd") is not None:
                bits.append(f"scope cap {money(s['max_spend_usd'])}")
            if lim is not None and lim["max_spend_usd"] is not None:
                bits.append(f"limit {lim['limit_id']} {money(lim['max_spend_usd'])}")
            if c.get("sec_value") is not None:
                bits.append(f"sec {c['sec_value']:.2f}% {req['secondary_operator']} {float(req['secondary_limit_pct']):g}")
            parts.append(" / ".join(bits))
        res.note("decision", "; ".join(parts) + f"; unallocated {money(unalloc)} of {money(cm.budget)}")
    else:
        res.note("decision", f"no allocation; unallocated {money(unalloc)} of {money(cm.budget)}")


def check_greedy(cm: CaseModel, per_pair, per_scope, per_ad, unalloc, res: CaseResult, trace_plan):
    """WARN when a strictly better fundable option still had room while a worse one was funded or money idle."""
    excluded_by_plan = {}
    if trace_plan:
        for x in trace_plan.get("excluded", []) or []:
            excluded_by_plan[(x.get("scope_id"), x.get("ad_id"))] = x.get("why")
    funded_ranks = []
    for (sid, ad) in per_pair:
        if (sid, ad) in cm.cands:
            rv = cm.rank_value(sid, ad)
            if rv is not None:
                funded_ranks.append((rv, sid, ad))
    worst = max(funded_ranks) if funded_ranks else None
    remaining = unalloc if unalloc is not None else 0.0
    for (sid, ad), c in sorted(cm.cands.items()):
        ok, _ = cm.fundable(sid, ad)
        if not ok:
            continue
        rv = cm.rank_value(sid, ad)
        if rv is None:
            continue
        room = math.inf
        s = cm.scopes[sid]
        if s["max_spend_usd"] is not None:
            room = min(room, float(s["max_spend_usd"]) - per_scope.get(sid, 0.0))
        lim = c["limit"]
        if lim is not None and lim["max_spend_usd"] is not None:
            room = min(room, float(lim["max_spend_usd"]) - per_pair.get((sid, ad), 0.0))
        for sc in cm.rr.shared_caps:
            amt_cap = sc.amount_at(cm.as_of)
            if ad in sc.ads and amt_cap is not None:
                room = min(room, amt_cap - sum(per_ad.get(a, 0.0) for a in sc.ads))
        if room <= TOL:
            continue
        why = excluded_by_plan.get((sid, ad))
        why_s = f" (plan excluded it: {why})" if why else ""
        if remaining > TOL:
            res.add(WARN, "decision", "objective.idle_budget",
                    f"{money(remaining)} left unallocated while fundable {ad}@{sid} still had {money(min(room, 1e12))} room{why_s}")
            remaining = 0.0  # report once
        if worst is not None and rv < worst[0] - 1e-9 and (sid, ad) not in per_pair:
            res.add(WARN, "decision", "objective.better_option_unfunded",
                    f"{ad}@{sid} ranks better ({rv:.4g}) than funded {worst[2]}@{worst[1]} ({worst[0]:.4g}) and had room{why_s}")


def check_single_pick(cm: CaseModel, per_pair, res: CaseResult):
    pattern = BLOCK_RE if cm.rr.block_mode else FINANCE_RE
    mode = "block" if cm.rr.block_mode else "alternatives"
    if len(per_pair) > 1:
        res.add(FAIL, "decision", f"{mode}.multiple_bookings", f"{len(per_pair)} allocations in a book-at-most-one request")
    for (sid, ad), amt in per_pair.items():
        row = signed_term_row(sid, ad, cm.as_of, pattern)
        if row is None:
            res.add(FAIL, "decision", f"{mode}.no_signed_terms", f"{ad}@{sid}: no signed booking terms visible at cutoff")
            continue
        price = float(pattern.search(row["reason"]).group(1).replace(",", ""))
        if not close(amt, price):
            res.add(FAIL, "decision", f"{mode}.price_mismatch", f"{ad}@{sid}: booked {money(amt)} but signed price is {money(price)} ({row['limit_id']})")
    # independent best pick
    best = None
    inc = _fnum(cm.req.get("incentive_cost_usd")) or 0.0
    for (sid, ad), c in cm.cands.items():
        ok, _ = cm.fundable(sid, ad)
        if not ok or not c["spend"]:
            continue
        row = signed_term_row(sid, ad, cm.as_of, pattern)
        if row is None:
            continue
        m = pattern.search(row["reason"])
        price = float(m.group(1).replace(",", ""))
        cap = cm.scopes[sid]["max_spend_usd"]
        if price > cm.budget + TOL or (cap is not None and price > float(cap) + TOL):
            continue
        proj = math.floor(price * c["outcomes"] / c["spend"] + 1e-9)
        if cm.rr.block_mode:
            score = proj
        else:
            score = proj * (float(m.group(2).replace(",", "")) - inc) - price
            if score <= 0:
                continue
        if best is None or score > best[0] + 1e-9:
            best = (score, sid, ad, price, row["limit_id"])
    chosen = list(per_pair)
    if best is None and chosen:
        res.add(WARN, "decision", f"{mode}.unexpected_booking", f"booked {chosen[0][1]}@{chosen[0][0]} but no positive signed option found")
    elif best is not None and (best[1], best[2]) not in chosen:
        res.add(WARN, "decision", f"{mode}.not_best",
                f"independent pick is {best[2]}@{best[1]} at {money(best[3])} (score {best[0]:g}, {best[4]}); plan booked "
                f"{', '.join(f'{a}@{s}' for s, a in chosen) or 'nothing'}")


def projected_primary(cm: CaseModel, sid: str, ad: str, c: dict, name: str) -> Optional[float]:
    """floor(signed price x historical outcomes / historical spend); net value subtracts incentive and price."""
    if not c["spend"] or c["outcomes"] is None:
        return None
    pattern = FINANCE_RE if name == "net_value" else BLOCK_RE
    row = signed_term_row(sid, ad, cm.as_of, pattern)
    rows = [l for l in IDX.limits_by_scope_ad.get((sid, ad), [])
            if l["effective_on"] <= cm.as_of and l["reported_on"] <= cm.as_of and pattern.search(l["reason"])
            and "Not approved for the current booking" not in l["reason"]]
    row = sorted(rows, key=lambda l: (l["effective_on"], l["reported_on"]))[-1] if rows else row
    if row is None:
        return None
    m = pattern.search(row["reason"])
    price = float(m.group(1).replace(",", ""))
    proj = math.floor(price * c["outcomes"] / c["spend"] + 1e-9)
    if name != "net_value":
        return float(proj)
    inc = _fnum(cm.req.get("incentive_cost_usd")) or 0.0
    return proj * (float(m.group(2).replace(",", "")) - inc) - price


def check_metrics(cm: CaseModel, p: dict, res: CaseResult):
    req = cm.req
    entries = p["decision_metrics_json"]
    seen = set()
    ok = 0
    exp_name = cm.expected_primary_name()
    for e in entries:
        sid, ad = key_of(e)
        seen.add((sid, ad))
        tag = f"{ad}@{sid}"
        c = cm.cands.get((sid, ad))
        if c is None:
            res.add(FAIL, "reasoning", "metrics.unknown_pair", f"{tag}: no delivery history in this case")
            continue
        pr, sc = e.get("primary") or {}, e.get("secondary") or {}
        bad = False
        name = pr.get("name")
        exp_status = c["out_status"]
        if pr.get("status") == "projected":
            # Forecast for a signed block / full-budget alternative: recompute it independently.
            expv = projected_primary(cm, sid, ad, c, name)
            if expv is None or not close(pr.get("value"), round(expv, 2)):
                res.add(FAIL, "reasoning", "metrics.projected_value",
                        f"{tag}: projected {name}={pr.get('value')} vs recomputed {None if expv is None else round(expv, 2)}")
                bad = True
            ok += not bad
            continue
        expv = cm.primary(name, sid, ad)
        allowed = {exp_status, "partial_window"}
        if exp_status == "confirmed" and expv is None:
            allowed.add("unavailable")  # zero settled outcomes: cost per outcome has a zero denominator
        if pr.get("status") not in allowed:
            res.add(FAIL, "reasoning", "metrics.primary_status", f"{tag}: primary status {pr.get('status')} vs recomputed {exp_status}")
            bad = True
        if name != exp_name:
            res.add(WARN, "reasoning", "metrics.primary_name", f"{tag}: primary name {name} but objective is {req['objective']}")
        if exp_status != "confirmed":
            if pr.get("value") is not None:
                res.add(FAIL, "reasoning", "metrics.pending_not_null", f"{tag}: primary value {pr.get('value')} reported for {exp_status} outcomes")
                bad = True
        elif name in ("cost_per_outcome", "confirmed_outcomes", "max_confirmed_outcomes", "net_value"):
            if not close(pr.get("value"), expv if expv is None else round(expv, 2)):
                hint = ""
                if name != "cost_per_outcome" and c["primary_cpo"] is not None and close(pr.get("value"), round(c["primary_cpo"], 2)):
                    hint = " (the value is cost per outcome mislabelled as " + str(name) + ")"
                res.add(FAIL, "reasoning", "metrics.primary_value",
                        f"{tag}: primary {name}={pr.get('value')} vs recomputed {None if expv is None else round(expv, 2)}{hint}")
                bad = True
            elif pr.get("value") is None and pr.get("status") == "confirmed":
                res.add(WARN, "reasoning", "metrics.confirmed_null",
                        f"{tag}: primary status confirmed but value null (e.g. zero outcomes) - use unavailable or report the zero")
        if "qualifying_outcomes" in e and exp_status == "confirmed" and e["qualifying_outcomes"] != c["outcomes"]:
            res.add(FAIL, "reasoning", "metrics.outcome_count", f"{tag}: qualifying_outcomes {e['qualifying_outcomes']} vs {c['outcomes']}")
            bad = True
        if "spend_usd" in e and not close(e["spend_usd"], round(c["spend"], 2)):
            res.add(FAIL, "reasoning", "metrics.spend", f"{tag}: spend_usd {e['spend_usd']} vs recomputed {round(c['spend'], 2)} (deliveries ≤ as_of)")
            bad = True
        # secondary
        if sc.get("name") != req["secondary_metric"]:
            res.add(WARN, "reasoning", "metrics.secondary_name", f"{tag}: secondary name {sc.get('name')}")
        if sc.get("operator") != req["secondary_operator"] or not close(sc.get("limit"), float(req["secondary_limit_pct"])):
            res.add(FAIL, "reasoning", "metrics.secondary_limit_spec", f"{tag}: operator/limit {sc.get('operator')} {sc.get('limit')} vs request")
            bad = True
        if sc.get("status") != c["sec_status"]:
            res.add(FAIL, "reasoning", "metrics.secondary_status", f"{tag}: secondary status {sc.get('status')} vs recomputed {c['sec_status']}")
            bad = True
        if c["sec_status"] == "confirmed":
            if not close(sc.get("value"), round(c["sec_value"], 2)):
                res.add(FAIL, "reasoning", "metrics.secondary_value",
                        f"{tag}: secondary {sc.get('value')} vs recomputed {round(c['sec_value'], 2)} ({c['num']}/{c['den']})")
                bad = True
        elif sc.get("value") is not None:
            res.add(FAIL, "reasoning", "metrics.pending_not_null", f"{tag}: secondary value {sc.get('value')} reported while {c['sec_status']}")
            bad = True
        if sc.get("meets_limit") != c["meets"]:
            res.add(FAIL, "reasoning", "metrics.meets_limit", f"{tag}: meets_limit {sc.get('meets_limit')} vs recomputed {c['meets']}")
            bad = True
        ok += not bad
    for a in p["allocations_json"]:
        if key_of(a) not in seen:
            res.add(FAIL, "reasoning", "metrics.funded_missing", f"funded {key_of(a)[1]}@{key_of(a)[0]} has no decision_metrics entry")
    elig_pairs = [k for k in cm.cands if k[0] in cm.eligible]
    missing = [k for k in elig_pairs if k not in seen]
    if missing:
        res.add(WARN, "reasoning", "metrics.eligible_missing",
                f"{len(missing)} eligible ad×scope without metrics, e.g. {missing[0][1]}@{missing[0][0]}")
    res.note("reasoning", f"metrics {ok}/{len(entries)} entries match the recomputation")


def source_date(sid: str) -> tuple[bool, Optional[str], str]:
    """-> (exists, date-or-None, kind)"""
    if sid.startswith("outcome-report_"):
        r = IDX.outcomes.get(sid)
        return (r is not None, r and r["reported_on"], "outcome")
    if sid.startswith("secondary-report_"):
        r = IDX.secondary.get(sid)
        return (r is not None, r and r["reported_on"], "secondary")
    if sid.startswith("ad-limit_"):
        r = IDX.limits.get(sid)
        return (r is not None, r and r["reported_on"], "limit")
    if sid.startswith("ab-test_"):
        rows = IDX.ab_rows.get(sid)
        return (rows is not None, rows and min(r["reported_on"] for r in rows), "ab")
    if sid.startswith("video-segment_"):
        r = IDX.segments.get(sid)
        return (r is not None, r and r["reported_on"], "segment")
    if sid.startswith("delivery_"):
        r = IDX.deliveries.get(sid)
        return (r is not None, r and r["delivery_date"], "delivery")
    if sid.startswith("scope_"):
        return (sid in IDX.scopes, None, "scope")
    if sid.startswith("ad_"):
        return (sid in IDX.ads, None, "ad")
    if sid.startswith("arm_"):
        return (sid in IDX.arm_ids, None, "arm")
    if sid.startswith("case_"):
        return (True, None, "case")
    if sid.startswith("campaign_briefs/"):
        return (sid in IDX.brief_paths or os.path.exists(os.path.join(data.DATASET, sid)), None, "brief")
    if sid.startswith("media/"):
        return (os.path.exists(os.path.join(data.DATASET, sid)), None, "media")
    return (False, None, "unknown")


def check_citations(cm: CaseModel, p: dict, res: CaseResult, case_ids: set):
    refs = p["evidence_refs_json"]
    cited = []
    kinds = Counter()
    for r in refs:
        sid = r.get("source_id")
        if not isinstance(sid, str) or not sid:
            res.add(FAIL, "evidence", "citations.missing_id", f"evidence ref without source_id: {r}")
            continue
        if not str(r.get("detail") or "").strip():
            res.add(WARN, "evidence", "citations.empty_detail", f"{sid}: empty detail")
        exists, date, kind = source_date(sid)
        kinds[kind] += 1
        cited.append(sid)
        if not exists:
            res.add(FAIL, "evidence", "citations.unknown_source", f"{sid} does not exist in the dataset")
            continue
        if kind == "case" and sid != cm.req["case_id"]:
            res.add(FAIL if sid not in case_ids else WARN, "evidence", "citations.other_case", f"cites {sid}, not this case")
        if kind == "scope":
            owner = IDX.scopes[sid]["case_id"]
            if owner is not None and owner != cm.req["case_id"]:
                res.add(WARN, "evidence", "citations.other_scope", f"{sid} belongs to {owner}")
        if kind == "brief":
            b = IDX.briefs.get(cm.req["campaign_id"])
            if b and b["path"] != sid:
                res.add(WARN, "evidence", "citations.wrong_brief", f"cites {sid}, campaign brief is {b['path']}")
        if date is not None and date > cm.as_of:
            res.add(FAIL, "evidence", "citations.after_cutoff", f"{sid} dated {date} is after as_of {cm.as_of}")
        if kind == "ab" and date is not None and date <= cm.as_of:
            late = [x for x in IDX.ab_rows[sid] if x["reported_on"] > cm.as_of]
            if late:
                res.add(WARN, "evidence", "citations.partial_ab", f"{sid}: {len(late)} arm rows reported after cutoff")
        if kind == "outcome":
            o = IDX.outcomes[sid]
            snap = latest_visible(IDX.out_by_del_ev.get((o["delivery_id"], o["event"]), []), cm.as_of)
            if snap is not None and snap["report_id"] != sid and o["reported_on"] <= cm.as_of:
                res.add(WARN, "evidence", "citations.stale_snapshot", f"{sid} superseded by {snap['report_id']} at cutoff")
        if kind == "secondary":
            o = IDX.secondary[sid]
            snap = latest_visible(IDX.sec_by_del_metric.get((o["delivery_id"], o["metric"]), []), cm.as_of)
            if snap is not None and snap["report_id"] != sid and o["reported_on"] <= cm.as_of:
                res.add(WARN, "evidence", "citations.stale_snapshot", f"{sid} superseded by {snap['report_id']} at cutoff")
    cs = set(cited)
    for a in p["allocations_json"]:
        sid, ad = key_of(a)
        c = cm.cands.get((sid, ad))
        if not c:
            continue
        miss = [x for x in c["out_ids"] + c["sec_ids"] if x not in cs]
        if miss:
            res.add(FAIL, "evidence", "citations.funded_uncited", f"funded {ad}@{sid}: reports not cited: {', '.join(miss)}")
    hard_stops = sorted({c["limit"]["limit_id"] for (sid, ad), c in cm.cands.items()
                         if sid in cm.eligible and c["limit"] is not None and c["limit"]["max_spend_usd"] is not None
                         and float(c["limit"]["max_spend_usd"]) <= 0} - cs)
    if hard_stops:
        res.add(WARN, "evidence", "citations.zero_limit_uncited",
                f"effective $0 ad limits (hard stops) not cited: {', '.join(hard_stops[:4])}")
    b = IDX.briefs.get(cm.req["campaign_id"])
    if b and b["path"] not in cs:
        res.add(WARN, "evidence", "citations.brief_uncited", f"campaign brief {b['path']} not cited")
    sample = [x for x in cited if not x.startswith(("scope_", "case_", "campaign_"))][:6]
    res.note("evidence", f"{len(refs)} refs ({', '.join(f'{k} {v}' for k, v in kinds.most_common())}); e.g. {', '.join(sample)}")
    return cs


def case_comparisons(cm: CaseModel) -> dict[str, list[dict]]:
    """Completed comparisons on this case's deliveries reported by the cutoff."""
    out = {}
    for (sid, ad), dels in IDX.dels_by_scope_ad.items():
        if sid not in cm.scopes:
            continue
        for d in dels:
            for cid in IDX.ab_by_delivery.get(d["delivery_id"], ()):
                rows = [r for r in IDX.ab_rows[cid] if r["reported_on"] <= cm.as_of]
                if rows:
                    out[cid] = rows
    return out


DATE_RE = re.compile(r"\b(20\d\d-\d\d-\d\d|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{1,2})\b")


def check_comparisons(cm: CaseModel, p: dict, res: CaseResult):
    req = cm.req
    comps = p["comparisons_json"]
    analyzed = [c for c in comps if c.get("status") == "analyzed"]
    proposed = [c for c in comps if c.get("status") == "proposed"]
    for c in comps:
        if c.get("status") not in ("analyzed", "proposed"):
            res.add(FAIL, "reasoning", "comparisons.status", f"comparison status {c.get('status')!r}")
        for k in ("arms", "varied", "held_fixed"):
            v = c.get(k)
            if not isinstance(v, list) or not v or not all(isinstance(x, str) and x.strip() for x in v):
                res.add(FAIL, "reasoning", "comparisons.shape", f"{c.get('comparison_id') or 'proposed'}: {k} must be a non-empty list of strings")
    avail = case_comparisons(cm)
    for c in analyzed:
        cid = c.get("comparison_id")
        rows = IDX.ab_rows.get(cid)
        if not rows:
            res.add(FAIL, "reasoning", "comparisons.unknown_id", f"analyzed comparison {cid} does not exist")
            continue
        vis = [r for r in rows if r["reported_on"] <= cm.as_of]
        if not vis:
            res.add(FAIL, "reasoning", "comparisons.after_cutoff", f"{cid} is reported after as_of {cm.as_of}")
            continue
        arms = sorted({r["arm_id"] for r in vis})
        if sorted(c.get("arms") or []) != arms:
            res.add(FAIL, "reasoning", "comparisons.arm_ids", f"{cid}: arms {c.get('arms')} vs recorded {arms}")
        if not str(c.get("finding") or "").strip():
            res.add(FAIL, "reasoning", "comparisons.no_finding", f"{cid}: empty finding")
        for ar in c.get("arm_results") or []:
            arm = ar.get("arm_id")
            dids = [r["delivery_id"] for r in vis if r["arm_id"] == arm]
            if not dids:
                res.add(FAIL, "reasoning", "comparisons.arm_ids", f"{cid}: unknown arm {arm}")
                continue
            x = pool(req, dids)
            checks = [("spend_usd", round(x["spend"], 2)),
                      ("qualifying_outcomes", x["outcomes"]),
                      ("cost_per_outcome_usd", None if not x["outcomes"] else round(x["spend"] / x["outcomes"], 2)),
                      ("secondary_numerator", x["num"]), ("secondary_denominator", x["den"]),
                      ("secondary_value_pct", None if x["sec_value"] is None else round(x["sec_value"], 2)),
                      ("meets_limit", x["meets"])]
            for k, v in checks:
                if k not in ar:
                    continue
                if isinstance(v, bool) or v is None or isinstance(ar[k], bool):
                    good = ar[k] == v
                else:
                    good = close(ar[k], v)
                if not good:
                    res.add(FAIL, "reasoning", "comparisons.arm_numbers", f"{cid}/{arm}: {k}={ar[k]} vs recomputed {v}")
            if "deliveries" in ar and sorted(ar["deliveries"]) != sorted(x["deliveries"]):
                res.add(WARN, "reasoning", "comparisons.arm_deliveries", f"{cid}/{arm}: deliveries {ar['deliveries']} vs {x['deliveries']}")
    for cid in avail:
        if cid not in {c.get("comparison_id") for c in analyzed}:
            res.add(WARN, "reasoning", "comparisons.unreported", f"completed comparison {cid} (reported ≤ as_of) not analyzed")
    for c in proposed:
        if c.get("comparison_id") is not None:
            res.add(FAIL, "reasoning", "comparisons.proposed_id", "proposed test must have comparison_id null")
        if len(c.get("arms") or []) < 2:
            res.add(FAIL, "reasoning", "comparisons.shape", "proposed test needs at least two arms")
        rule = str(c.get("decision_rule") or "")
        if not rule.strip():
            res.add(FAIL, "reasoning", "comparisons.no_decision_rule", "proposed test has no decision_rule")
        elif f"{float(req['secondary_limit_pct']):g}" not in rule:
            res.add(WARN, "reasoning", "comparisons.rule_ignores_limit", "decision_rule does not state the secondary limit")
    # priced test
    rr = cm.rr
    if rr.test_per_arm_usd is not None:
        exp_cost = 2 * rr.test_per_arm_usd + (rr.test_setup_fee_usd or 0.0)
        priced = [c for c in proposed if "estimated_cost_usd" in c]
        if not priced:
            res.add(FAIL, "reasoning", "test.priced_missing", f"question prices a test (cost {money(exp_cost)}) but no proposed entry has estimated_cost_usd")
        for c in priced:
            if not close(c.get("estimated_cost_usd"), exp_cost):
                res.add(FAIL, "reasoning", "test.cost", f"estimated_cost_usd {c.get('estimated_cost_usd')} vs 2×{rr.test_per_arm_usd:g}+{rr.test_setup_fee_usd or 0:g}={exp_cost:g}")
            if not close(c.get("available_for_test_usd"), p["unallocated"]):
                res.add(FAIL, "reasoning", "test.available", f"available_for_test_usd {c.get('available_for_test_usd')} vs unallocated {p['unallocated']}")
            fits = (p["unallocated"] or 0) + 1e-9 >= exp_cost
            if c.get("fits_budget") is not fits:
                res.add(FAIL, "reasoning", "test.fits_budget", f"fits_budget {c.get('fits_budget')} vs {fits} ({money(p['unallocated'])} vs {money(exp_cost)})")
            if "fits_deadline" not in c and DATE_RE.search(re.sub(r"published and effective on \S+", "", req["question"])):
                res.add(WARN, "reasoning", "test.deadline_unassessed", "question states a date but fits_deadline is missing")
            res.note("reasoning", f"priced test {money(c.get('estimated_cost_usd'))} vs available {money(c.get('available_for_test_usd'))}, fits={c.get('fits_budget')}")
    # test prices/timing given in signed limit notes rather than the question text
    elif re.search(r"\b(test|experiment|trial|A/B)\b", re.sub(r"test[- ]drive", "", req["question"], flags=re.I), re.I):
        terms = sorted({l["limit_id"] for sid in cm.scopes for (s, a), ls in IDX.limits_by_scope_ad.items() if s == sid
                        for l in ls if l["reported_on"] <= cm.as_of and re.search(r"(per|each) arm", l["reason"])})
        if terms and not any("estimated_cost_usd" in c for c in proposed):
            res.add(WARN, "reasoning", "test.signed_terms_unpriced",
                    f"signed test terms in {', '.join(terms[:3])} (per-arm price/timing) but no priced proposed test"
                    + ("" if proposed else " (no test proposed at all)"))
    # zero-count condition
    if rr.zero_count_test_ad:
        ad = rr.zero_count_test_ad
        settled = [c for (sid, a), c in cm.cands.items() if a == ad and c["out_status"] == "confirmed"]
        want = bool(settled) and all(c["outcomes"] == 0 for c in settled)
        if want and not proposed:
            res.add(WARN, "reasoning", "test.zero_count", f"{ad} has a settled count of zero but no test is proposed")
        if not want and proposed:
            counts = [c["outcomes"] for c in settled]
            res.add(WARN, "reasoning", "test.zero_count", f"test proposed although {ad}'s settled counts are {counts or 'not settled'}")
    elif (rr.test_requested or rr.draft_test_question) and not proposed:
        res.add(WARN, "reasoning", "test.requested_missing", "question asks for a test but none is proposed")
    if comps:
        res.note("reasoning", f"comparisons: {', '.join(str(c.get('comparison_id')) for c in analyzed) or 'none analyzed'}; {len(proposed)} proposed")


CREATIVE_COND = re.compile(
    r"must (?:show|explicitly|fit)|\bshow (?:a|the|both)\b|\bonly (?:cleared|the|if|off|English)|caption-only|"
    r"caption alone|is excluded|are excluded|cannot (?:be used|substitute|fill|use)|requires (?:a|the)|needs the|"
    r"Keep (?:the|both|its)|is reserved|not the accepted|does not (?:qualify|satisfy)|outside (?:this|its)|"
    r"Check the media|must be (?:readable|visible|the)|be visible|is insufficient|is not in this booking|"
    r"Do not ship|Use the silent|Match the visible", re.I)


def check_creative(cm: CaseModel, p: dict, res: CaseResult, cited: set, trace: Optional[dict]):
    recs = p["creative_recommendations_json"]
    for r in recs:
        ad = r.get("ad_variant_id")
        if ad is not None and ad not in IDX.ads:
            res.add(FAIL, "reasoning", "creative.unknown_ad", f"creative rec for unknown {ad}")
        if not str(r.get("element") or "").strip() or not str(r.get("proposed_change") or "").strip():
            res.add(FAIL, "reasoning", "creative.shape", "creative rec lacks element or proposed_change")
        src = r.get("source_id")
        if src and src not in cited:
            res.add(WARN, "evidence", "creative.uncited_source", f"creative rec source {src} not in evidence_refs")
        if src and src.startswith("video-segment_") and src in IDX.segments and r.get("reference"):
            seg = IDX.segments[src]
            m = re.match(r"(\d+):(\d+(?:\.\d+)?)\s*[–-]\s*(\d+):(\d+(?:\.\d+)?)", str(r["reference"]))
            if m:
                a = (int(m.group(1)) * 60 + float(m.group(2))) * 1000
                b = (int(m.group(3)) * 60 + float(m.group(4))) * 1000
                if abs(a - seg["segment_start_ms"]) > 1000 or abs(b - seg["segment_end_ms"]) > 1000:
                    res.add(WARN, "reasoning", "creative.timestamp", f"{src}: reference {r['reference']} vs segment {seg['segment_start_ms']}–{seg['segment_end_ms']} ms")
    steps = (trace or {}).get("steps", [])
    insp = [st for st in steps if st.get("tool") in ("inspect_creative", "inspect_creative_local")]
    creative_checked = bool(insp)
    verdict: dict = {}
    for st in insp:
        a, r = st.get("args") or {}, st.get("result") or {}
        v = r.get("verdict") or r.get("satisfies")
        k = (a.get("scope_id"), a.get("ad_id"))
        # several conditions on one scope x ad: any "no" wins, then "uncertain"
        order = {"no": 0, "uncertain": 1, "yes": 2}
        if k not in verdict or order.get(v, 1) < order.get(verdict[k], 1):
            verdict[k] = v or "uncertain"
    comb = [st for st in steps if st.get("tool") == "combine_creative_verdicts"]
    if comb:  # hybrid run: the combined final verdict is what the planner used
        fv = {"True": "yes", "False": "no", "None": "uncertain"}
        for k, r in (comb[-1].get("result") or {}).items():
            sid, ad = k.split("/", 1)
            verdict[(sid, ad)] = fv.get(str(r.get("final")), "uncertain")
    if cm.rr.placement_requirement and not creative_checked:
        res.add(WARN, "reasoning", "creative.requirement_unverified",
                f"placement requires creative to use '{cm.rr.placement_requirement[:60]}' but no creative inspection in trace")
    funded_cond = []
    for a in p["allocations_json"]:
        sid, ad = key_of(a)
        c = cm.cands.get((sid, ad))
        lim = c and c["limit"]
        conditioned = bool(lim and CREATIVE_COND.search(lim["reason"])) or bool(cm.rr.placement_requirement)
        if not conditioned:
            continue
        v = verdict.get((sid, ad))
        if v == "no":
            res.add(FAIL, "decision", "creative.funded_failed_condition",
                    f"{ad}@{sid} funded although its creative inspection says it does not meet the condition")
        elif v == "uncertain":
            res.add(WARN, "reasoning", "creative.condition_uncertain",
                    f"{ad}@{sid} funded; creative inspection could not decide the condition")
        elif v == "yes":
            res.note("reasoning", f"{ad}@{sid}: creative condition met per inspection")
        elif lim and CREATIVE_COND.search(lim["reason"]):
            funded_cond.append(f"{ad}@{sid} ({lim['limit_id']})")
    if funded_cond and not creative_checked:
        res.add(WARN, "reasoning", "creative.limit_condition_unverified",
                f"funded under a creative-conditioned limit without inspection: {', '.join(funded_cond)}")
    if insp:
        res.note("reasoning", f"creative inspections ({insp[0]['tool']}): " +
                 ", ".join(f"{k[1]}={v}" for k, v in sorted(verdict.items())))
    if recs:
        res.note("reasoning", f"{len(recs)} creative rec(s): " + "; ".join(
            f"{r.get('ad_variant_id')} {r.get('element')} {r.get('reference') or ''}".strip() for r in recs[:2]))


def check_trace(cm: CaseModel, p: dict, res: CaseResult, trace: Optional[dict], row_raw: dict):
    if trace is None:
        res.add(FAIL, "evidence", "trace.missing", "no trace file for this case")
        return None
    steps = trace.get("steps") or []
    by_tool: dict[str, list[dict]] = {}
    for s in steps:
        by_tool.setdefault(s.get("tool"), []).append(s)
    req = cm.req
    for t in ("get_brief", "get_case_scopes", "query_performance", "get_ad_limits"):
        if t not in by_tool:
            res.add(FAIL, "evidence", "trace.missing_step", f"trace lacks {t}")
    gb = (by_tool.get("get_brief") or [None])[0]
    brief = IDX.briefs.get(req["campaign_id"])
    if gb:
        if (gb.get("args") or {}).get("campaign_id") != req["campaign_id"]:
            res.add(FAIL, "evidence", "trace.wrong_brief", f"get_brief args {gb.get('args')}")
        if brief and gb.get("result") != brief["path"]:
            res.add(FAIL, "evidence", "trace.wrong_brief", f"get_brief returned {gb.get('result')}, expected {brief['path']}")
    gs = (by_tool.get("get_case_scopes") or [None])[0]
    if gs:
        got = {x.get("scope_id") for x in (gs.get("result") or []) if isinstance(x, dict)}
        if got != set(cm.scopes):
            res.add(FAIL, "evidence", "trace.scopes", f"retrieved scopes {sorted(got)} vs case scopes {sorted(cm.scopes)}")
    qp = (by_tool.get("query_performance") or [None])[0]
    retrieved = set()
    if qp:
        a = qp.get("args") or {}
        if a.get("as_of") != req["as_of"] or a.get("event") not in (None, req["success_event"]) or \
                a.get("secondary") not in (None, req["secondary_metric"]):
            res.add(FAIL, "evidence", "trace.query_args", f"query_performance args {a} do not match the request")
        for x in qp.get("result") or []:
            if not isinstance(x, dict):
                continue
            retrieved.add((x.get("scope"), x.get("ad")))
            for did in x.get("deliveries") or []:
                d = IDX.deliveries.get(did)
                if d is None or d["delivery_date"] > req["as_of"]:
                    res.add(FAIL, "evidence", "trace.future_record", f"retrieved {did} dated after as_of")
            for rid in (x.get("outcome_reports") or []) + (x.get("sec_reports") or []):
                ex, dt, _ = source_date(rid)
                if not ex or (dt and dt > req["as_of"]):
                    res.add(FAIL, "evidence", "trace.future_record", f"retrieved {rid} reported after as_of or missing")
    gl = (by_tool.get("get_ad_limits") or [None])[0]
    if gl:
        a = gl.get("args") or {}
        if a.get("as_of") not in (None, req["as_of"]):
            res.add(FAIL, "evidence", "trace.limit_args", f"get_ad_limits as_of {a.get('as_of')}")
        for sid, lims in (gl.get("result") or {}).items():
            for ad, lid in (lims or {}).items():
                l = IDX.limits.get(lid)
                if l is None or l["effective_on"] > req["as_of"] or l["reported_on"] > req["as_of"]:
                    res.add(FAIL, "evidence", "trace.future_record", f"limit {lid} not effective at as_of")
                exp = effective_limit(sid, ad, req["as_of"])
                if exp is not None and exp["limit_id"] != lid:
                    res.add(WARN, "evidence", "trace.limit_choice", f"{ad}@{sid}: trace limit {lid} vs effective {exp['limit_id']}")
    for al in p["allocations_json"]:
        k = key_of(al)
        if k not in retrieved:
            res.add(FAIL, "evidence", "trace.funded_not_retrieved", f"funded {k[1]}@{k[0]} not in retrieved performance")
    # the row in the trace must be the row in the CSV
    trow = trace.get("row") or {}
    if trow:
        cs = sorted((a["ad_variant_id"], a["scope"]["scope_id"], float(a["allocation_usd"])) for a in trow.get("allocations_json", []))
        os_ = sorted((key_of(a)[1], key_of(a)[0], _fnum(a.get("allocation_usd"))) for a in p["allocations_json"])
        if cs != os_ or not close(trow.get("unallocated_budget_usd"), p["unallocated"]):
            res.add(WARN, "evidence", "trace.stale", "trace row differs from the CSV row (stale trace?)")
    res.note("evidence", f"trace steps: {' → '.join(s.get('tool', '?') for s in steps)}; brief {brief['path'] if brief else 'n/a'}; "
                         f"{len(cm.scopes)} scopes ({len(cm.eligible)} eligible); {len(retrieved)} ad×scope retrieved at {req['as_of']}")
    plans = by_tool.get("plan")
    return plans[0].get("result") if plans else None


NUM_RE = re.compile(r"\$\s?([0-9][0-9,]*(?:\.[0-9]+)?)|([0-9]+(?:\.[0-9]+)?)\s?%")


def collect_numbers(obj, out: set):
    if isinstance(obj, bool) or obj is None:
        return
    if isinstance(obj, (int, float)):
        out.add(round(float(obj), 2))
    elif isinstance(obj, dict):
        for v in obj.values():
            collect_numbers(v, out)
    elif isinstance(obj, list):
        for v in obj:
            collect_numbers(v, out)
    elif isinstance(obj, str):
        for m in NUM_RE.finditer(obj):
            out.add(round(float((m.group(1) or m.group(2)).replace(",", "")), 2))


def check_rationale(cm: CaseModel, p: dict, res: CaseResult):
    text = p["rationale"] or ""
    if not text.strip():
        res.add(FAIL, "reasoning", "rationale.empty", "rationale is empty")
        return
    for a in p["allocations_json"]:
        ad = key_of(a)[1]
        if ad and ad not in text:
            res.add(WARN, "reasoning", "rationale.funded_ad_missing", f"rationale does not name funded {ad}")
    known: set = {round(cm.budget, 2), round(float(cm.req["secondary_limit_pct"]), 2)}
    collect_numbers(cm.req["question"], known)
    for col in JSON_COLS:
        collect_numbers(p[col], known)
    known.add(round(p["unallocated"] or 0, 2))
    for (sid, ad), c in cm.cands.items():
        for v in (c["spend"], c["primary_cpo"], c["sec_value"], c["net"]):
            if v is not None:
                known.add(round(v, 2))
        if c["limit"] is not None:
            collect_numbers(c["limit"]["max_spend_usd"], known)
            collect_numbers(c["limit"]["reason"], known)
    for s in cm.scopes.values():
        if s["max_spend_usd"] is not None:
            known.add(round(float(s["max_spend_usd"]), 2))
    unmatched = []
    for m in NUM_RE.finditer(text):
        x = float((m.group(1) or m.group(2)).replace(",", ""))
        if not any(abs(x - k) <= TOL + 1e-9 or abs(x - round(k)) < 1e-9 or abs(round(x, 1) - round(k, 1)) < 1e-9 for k in known):
            unmatched.append(m.group(0))
    if unmatched:
        res.add(WARN, "reasoning", "rationale.unsupported_figure", f"figures not traceable to computed values: {', '.join(unmatched[:4])}")


# =====================================================================================
# Optional LLM judge
# =====================================================================================

JUDGE_SCHEMA = {
    "type": "object",
    "properties": {
        "verdict": {"type": "string", "enum": ["PASS", "WARN", "FAIL"]},
        "issues": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["verdict", "issues"],
    "additionalProperties": False,
}
JUDGE_SYSTEM = ("You audit a marketing budget plan. Given the request, the agent's tool trace and its output row, "
                "check only whether the rationale, creative recommendations and comparison findings are supported by the "
                "trace evidence and the request. Do not recompute arithmetic. Return FAIL only for a clear unsupported or "
                "contradicted claim, WARN for vague or weakly supported claims, else PASS.")


class Judge:
    def __init__(self, limit: int):
        self.enabled = True
        self.limit = limit
        self.used = 0
        try:
            from agent import llm  # noqa: F401
            self.llm = llm
        except Exception as e:  # noqa: BLE001
            print(f"[warn] judge disabled: cannot import agent.llm ({e})", file=sys.stderr)
            self.enabled = False

    def judge(self, req: dict, row: dict, trace: Optional[dict], res: CaseResult):
        if not self.enabled or (self.limit and self.used >= self.limit):
            return
        content = [{"type": "text", "text": json.dumps({
            "request": {k: req[k] for k in ("case_id", "question", "as_of", "objective", "secondary_metric",
                                            "secondary_operator", "secondary_limit_pct", "budget_usd")},
            "trace": [{"tool": s.get("tool"), "result": s.get("result")} for s in (trace or {}).get("steps", [])],
            "row": {k: row[k] for k in ("rationale", "creative_recommendations_json", "comparisons_json")},
        }, ensure_ascii=False)[:60000]}]
        try:
            out = self.llm.call_json(JUDGE_SYSTEM, content, JUDGE_SCHEMA, model=JUDGE_MODEL, max_tokens=800,
                                     effort="low", tag=f"judge:{req['case_id']}")
        except Exception as e:  # noqa: BLE001  (missing credentials, network, refusal)
            print(f"[warn] LLM judge unavailable ({type(e).__name__}: {str(e)[:120]}); skipping the judge layer",
                  file=sys.stderr)
            self.enabled = False
            return
        self.used += 1
        v = out.get("verdict")
        if v in (FAIL, WARN):
            res.add(WARN, "reasoning", "judge." + v.lower(), "; ".join(out.get("issues") or [])[:300] or "judge flagged")
        res.note("reasoning", f"LLM judge ({JUDGE_MODEL}): {v}")


# =====================================================================================
# Sample regression
# =====================================================================================

def sample_diff(gold_path: str, rows: dict) -> list[dict]:
    gold = {r["case_id"]: r for r in csv.DictReader(open(gold_path, encoding="utf-8"))}
    out = []
    for cid, g in gold.items():
        o = rows.get(cid)
        rec = {"case_id": cid}
        if o is None:
            rec.update(missing=True)
            out.append(rec)
            continue
        ga = json.loads(g["allocations_json"])
        try:
            oa = json.loads(o["allocations_json"])
        except Exception:  # noqa: BLE001
            oa = []
        gs = sorted((a["ad_variant_id"], a["scope"]["scope_id"], round(float(a["allocation_usd"]), 2)) for a in ga)
        os_ = sorted((a.get("ad_variant_id"), key_of(a)[0], round(float(a.get("allocation_usd") or 0), 2)) for a in oa)
        rec["alloc_match"] = gs == os_
        rec["gold_alloc"] = gs
        rec["our_alloc"] = os_
        gu, ou = _fnum(g["unallocated_budget_usd"]), _fnum(o["unallocated_budget_usd"])
        rec["unalloc_delta"] = None if gu is None or ou is None else round(ou - gu, 2)
        gm = {key_of(e): e for e in json.loads(g["decision_metrics_json"])}
        try:
            om = {key_of(e): e for e in json.loads(o["decision_metrics_json"])}
        except Exception:  # noqa: BLE001
            om = {}
        both = set(gm) & set(om)
        agree = 0
        for k in both:
            gp, op_ = gm[k].get("primary") or {}, om[k].get("primary") or {}
            gsx, osx = gm[k].get("secondary") or {}, om[k].get("secondary") or {}
            agree += close(gp.get("value"), op_.get("value")) and close(gsx.get("value"), osx.get("value")) and \
                gsx.get("meets_limit") == osx.get("meets_limit")
        rec["metric_overlap"] = len(both)
        rec["metric_agree"] = agree
        rec["metric_gold_only"] = len(set(gm) - set(om))
        gids = {e["source_id"] for e in json.loads(g["evidence_refs_json"])}
        try:
            oids = {e.get("source_id") for e in json.loads(o["evidence_refs_json"])}
        except Exception:  # noqa: BLE001
            oids = set()
        rec["gold_sources"] = len(gids)
        rec["recalled"] = len(gids & oids)
        rec["missed_sources"] = sorted(gids - oids)
        gc = json.loads(g["comparisons_json"])
        try:
            oc = json.loads(o["comparisons_json"])
        except Exception:  # noqa: BLE001
            oc = []
        rec["gold_comparisons"] = sorted(str(c.get("comparison_id") or c.get("status")) for c in gc)
        rec["our_comparisons"] = sorted(str(c.get("comparison_id") or c.get("status")) for c in oc)
        out.append(rec)
    return out


def sample_summary(diff: list[dict]) -> dict:
    present = [d for d in diff if not d.get("missing")]
    n = len(diff)
    overlap = sum(d["metric_overlap"] for d in present)
    gold_src = sum(d["gold_sources"] for d in present)
    return {
        "cases": n,
        "missing": n - len(present),
        "alloc_exact": sum(d["alloc_match"] for d in present),
        "unalloc_exact": sum(d["unalloc_delta"] == 0 for d in present),
        "mean_abs_unalloc_delta": round(sum(abs(d["unalloc_delta"] or 0) for d in present) / max(1, len(present)), 2),
        "metric_agree": sum(d["metric_agree"] for d in present),
        "metric_overlap": overlap,
        "metric_gold_only": sum(d["metric_gold_only"] for d in present),
        "source_recall": round(sum(d["recalled"] for d in present) / max(1, gold_src), 3),
        "comparison_set_match": sum(d["gold_comparisons"] == d["our_comparisons"] for d in present),
    }


# =====================================================================================
# Driver
# =====================================================================================

def evaluate(requests: list[dict], rows: dict, trace_dir: str, glob_issues: list[str], judge: Optional[Judge]):
    case_ids = {r["case_id"] for r in requests}
    results = []
    for req in requests:
        res = CaseResult(req["case_id"])
        for g in glob_issues:
            res.add(FAIL, "structure", "structure.file", g)
        row = rows.get(req["case_id"])
        if row is None:
            res.add(FAIL, "structure", "structure.missing_row", "no output row for this case_id")
            results.append(res)
            continue
        cm = CaseModel(req)
        p = parse_row(row, res)
        tpath = os.path.join(trace_dir, f"{req['case_id']}.json")
        trace = None
        if os.path.exists(tpath):
            try:
                trace = json.load(open(tpath, encoding="utf-8"))
            except Exception as e:  # noqa: BLE001
                res.add(FAIL, "evidence", "trace.unreadable", f"trace not valid JSON ({e})")
        trace_plan = check_trace(cm, p, res, trace, row)
        cited = check_citations(cm, p, res, case_ids)
        check_metrics(cm, p, res)
        check_comparisons(cm, p, res)
        check_creative(cm, p, res, cited, trace)
        check_rationale(cm, p, res)
        check_decision(cm, p, res, trace_plan)
        if judge is not None:
            judge.judge(req, row, trace, res)
        results.append(res)
    extra = sorted(set(rows) - case_ids)
    return results, extra


def write_md(path: str, title: str, results: list[CaseResult], extra: list[str], sample: Optional[dict],
             diff: Optional[list[dict]], src: dict):
    counts = Counter(r.verdict for r in results)
    cat_fail = Counter()
    cat_warn = Counter()
    examples: dict[str, list[str]] = {}
    for r in results:
        for c in {i["category"] for i in r.issues if i["severity"] == FAIL}:
            cat_fail[c] += 1
            examples.setdefault(c, []).append(r.case_id)
        for c in {i["category"] for i in r.issues if i["severity"] == WARN}:
            cat_warn[c] += 1
            examples.setdefault(c, []).append(r.case_id)
    L = [f"# {title}", "",
         f"Output: `{src['output']}` · traces: `{src['traces']}` · requests: `{src['requests']}`", "",
         "Checks recompute every number independently from the raw dataset tables (cutoff filtering, pooling, "
         "effective ad limits, the secondary limit, citation dates). FAIL = a hard check failed; WARN = soft issue "
         "only (objective nuance, rationale figures, unverified creative conditions); PASS = clean.", "",
         "## Summary", "",
         f"- Cases evaluated: **{len(results)}** · PASS **{counts.get('PASS', 0)}** · WARN **{counts.get('WARN', 0)}** · "
         f"FAIL **{counts.get('FAIL', 0)}**"]
    if extra:
        L.append(f"- Rows not in the request file: {', '.join(extra[:10])}")
    if cat_fail:
        L.append("- Top FAIL categories: " + "; ".join(
            f"`{c}` ×{n} (e.g. {', '.join(examples[c][:3])})" for c, n in cat_fail.most_common(8)))
    if cat_warn:
        L.append("- Top WARN categories: " + "; ".join(
            f"`{c}` ×{n} (e.g. {', '.join(examples[c][:3])})" for c, n in cat_warn.most_common(8)))
    if sample:
        L += ["", "## Sample regression vs `dataset/sample_output.csv`", "",
              f"- Allocation exact match: **{sample['alloc_exact']}/{sample['cases']}** · unallocated exact "
              f"{sample['unalloc_exact']}/{sample['cases']} (mean |Δ| {money(sample['mean_abs_unalloc_delta'])})",
              f"- Metric agreement on overlapping ad×scope: {sample['metric_agree']}/{sample['metric_overlap']} "
              f"(gold-only entries {sample['metric_gold_only']})",
              f"- Gold source_id recall: {sample['source_recall']:.1%} · comparison-set match "
              f"{sample['comparison_set_match']}/{sample['cases']}", "",
              "| case | alloc | Δ unalloc | metrics agree | source recall | comparisons (gold / ours) |",
              "|---|---|---|---|---|---|"]
        for d in diff:
            if d.get("missing"):
                L.append(f"| {d['case_id']} | missing | | | | |")
                continue
            L.append(f"| {d['case_id']} | {'✓' if d['alloc_match'] else '✗'} | {d['unalloc_delta']} | "
                     f"{d['metric_agree']}/{d['metric_overlap']} | {d['recalled']}/{d['gold_sources']} | "
                     f"{', '.join(d['gold_comparisons']) or '-'} / {', '.join(d['our_comparisons']) or '-'} |")
    L += ["", "## Verdicts", ""]
    for r in results:
        L.append(f"### {r.case_id} — {r.verdict}")
        L.append(r.reason())
        for area, label in (("evidence", "Evidence"), ("reasoning", "Reasoning"), ("decision", "Decision")):
            notes = r.notes[area][:]
            iss = [i for i in r.issues if i["area"] == area or (area == "evidence" and i["area"] == "structure")]
            line = "; ".join(notes) if notes else "—"
            if iss:
                line += " | issues: " + "; ".join(f"[{i['severity']}] {i['message']}" for i in iss[:4])
                if len(iss) > 4:
                    line += f"; +{len(iss) - 4} more"
            L.append(f"- {label}: {line}")
        L.append("")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L))
    return counts, cat_fail, cat_warn, examples


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--samples", action="store_true", help="evaluate the sample run and diff against the worked plans")
    ap.add_argument("--judge", action="store_true", help="add the LLM judge (claude-haiku-5-5); skipped without credentials")
    ap.add_argument("--judge-limit", type=int, default=0, help="max judged cases (0 = all)")
    ap.add_argument("--output", help="override the output CSV path")
    ap.add_argument("--traces", help="override the trace directory")
    args = ap.parse_args()

    global IDX
    IDX = Index()
    if args.samples:
        req_path = os.path.join(data.DATASET, "sample_marketing_requests.csv")
        out_path = args.output or os.path.join(CODE_DIR, "runs", "sample_output.csv")
        trace_dir = args.traces or os.path.join(CODE_DIR, "runs", "sample_traces")
        md_path = os.path.join(CODE_DIR, "runs", "sample_evaluation.md")
        title = "Evaluation — sample requests"
    else:
        req_path = os.path.join(data.DATASET, "marketing_requests.csv")
        out_path = args.output or os.path.join(data.REPO_ROOT, "output.csv")
        trace_dir = args.traces or os.path.join(CODE_DIR, "traces")
        md_path = os.path.join(HERE, "evaluation.md")
        title = "Evaluation — scored requests"
    requests = data.read_requests(req_path)
    glob_issues: list[str] = []
    rows = read_output(out_path, glob_issues)
    judge = Judge(args.judge_limit) if args.judge else None
    results, extra = evaluate(requests, rows, trace_dir, glob_issues, judge)

    diff = sample = None
    if args.samples:
        diff = sample_diff(os.path.join(data.DATASET, "sample_output.csv"), rows)
        sample = sample_summary(diff)

    rel = lambda x: os.path.relpath(x, data.REPO_ROOT)  # noqa: E731
    counts, cat_fail, cat_warn, examples = write_md(
        md_path, title, results, extra, sample, diff,
        {"output": rel(out_path), "traces": rel(trace_dir), "requests": rel(req_path)})
    summary = {
        "mode": "samples" if args.samples else "scored",
        "output": rel(out_path),
        "counts": {k: counts.get(k, 0) for k in ("PASS", "WARN", "FAIL")},
        "fail_categories": dict(cat_fail.most_common()),
        "warn_categories": dict(cat_warn.most_common()),
        "examples": {k: v[:10] for k, v in examples.items()},
        "extra_rows": extra,
        "sample_regression": sample,
        "sample_cases": diff,
        "cases": [{"case_id": r.case_id, "verdict": r.verdict, "reason": r.reason(), "issues": r.issues,
                   "notes": r.notes} for r in results],
    }
    sum_path = os.path.join(os.path.dirname(md_path),
                            "sample_evaluation_summary.json" if args.samples else "evaluation_summary.json")
    with open(sum_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(summary, f, ensure_ascii=False, indent=1)

    print(f"{title}: {len(results)} cases · PASS {counts.get('PASS', 0)} · WARN {counts.get('WARN', 0)} · FAIL {counts.get('FAIL', 0)}")
    for c, n in cat_fail.most_common(8):
        print(f"  FAIL {c:<40} {n:>4}  e.g. {', '.join(examples[c][:3])}")
    for c, n in cat_warn.most_common(8):
        print(f"  WARN {c:<40} {n:>4}  e.g. {', '.join(examples[c][:3])}")
    if sample:
        print(f"Samples: alloc exact {sample['alloc_exact']}/{sample['cases']}, unalloc exact {sample['unalloc_exact']}, "
              f"metric agree {sample['metric_agree']}/{sample['metric_overlap']}, source recall {sample['source_recall']:.1%}, "
              f"comparison sets {sample['comparison_set_match']}/{sample['cases']}")
        print(f"{'case':<9} {'alloc':<6} {'Δunal':>6} {'metrics':>8} {'recall':>7}")
        for d in diff:
            if d.get("missing"):
                print(f"{d['case_id']:<9} missing")
                continue
            print(f"{d['case_id']:<9} {'ok' if d['alloc_match'] else 'MISS':<6} {str(d['unalloc_delta']):>6} "
                  f"{d['metric_agree']:>3}/{d['metric_overlap']:<4} {d['recalled']:>3}/{d['gold_sources']:<3}")
    print(f"wrote {rel(md_path)} and {rel(sum_path)}")


if __name__ == "__main__":
    main()
