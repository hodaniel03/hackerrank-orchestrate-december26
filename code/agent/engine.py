"""Deterministic evidence engine: as_of filtering, metrics, eligibility, allocation.

Nothing here calls a model. Every number in the final output comes from this module.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

from . import data


def _f(x):
    return None if x in (None, "") else float(x)


def r2(x):
    return None if x is None else round(x + 1e-12, 2)


def num(x):
    """Render a float as an int when it is integral (matches sample style)."""
    if x is None:
        return None
    x = round(x, 2)
    return int(x) if abs(x - round(x)) < 1e-9 else x


# ---------------------------------------------------------------- snapshots

def latest_snapshot(reports: list[dict], as_of: str) -> Optional[dict]:
    """Latest report published on or before the cutoff (inclusive)."""
    vis = [r for r in reports if r["reported_on"] <= as_of]
    if not vis:
        return None
    return max(vis, key=lambda r: (r["reported_on"], r.get("report_id", "")))


def future_reports(reports: list[dict], as_of: str) -> list[dict]:
    return sorted([r for r in reports if r["reported_on"] > as_of], key=lambda r: r["reported_on"])


@dataclass
class Outcome:
    status: str  # confirmed | pending | unavailable
    count: Optional[int]
    report_id: Optional[str]
    settles_on: Optional[str] = None
    next_report_on: Optional[str] = None  # first report after the cutoff, if any


@dataclass
class Secondary:
    status: str
    numerator: Optional[int]
    denominator: Optional[int]
    value: Optional[float]  # percent
    report_id: Optional[str]
    window_days: Optional[int] = None
    settles_on: Optional[str] = None
    next_report_on: Optional[str] = None
    next_value: Optional[float] = None  # value published after the cutoff (never used for decisions)


def outcome_for(delivery_id: str, event: str, as_of: str) -> Outcome:
    reps = [r for r in data.outcomes_by_delivery().get(delivery_id, []) if r["event"] == event]
    snap = latest_snapshot(reps, as_of)
    fut = future_reports(reps, as_of)
    nxt = fut[0]["reported_on"] if fut else None
    if snap is None:
        return Outcome("pending" if fut else "unavailable", None, None, None, nxt)
    if snap["count"] is None:
        return Outcome("pending", None, snap["report_id"], snap["settles_on"], nxt)
    return Outcome("confirmed", int(snap["count"]), snap["report_id"])


def funnel_for(delivery_id: str, as_of: str) -> dict[str, dict]:
    out = {}
    reps = [r for r in data.outcomes_by_delivery().get(delivery_id, []) if r["stage"] == "funnel"]
    for ev in sorted({r["event"] for r in reps}):
        s = latest_snapshot([r for r in reps if r["event"] == ev], as_of)
        if s is not None:
            out[ev] = {"count": s["count"], "report_id": s["report_id"], "settles_on": s["settles_on"]}
    return out


def secondary_for(delivery_id: str, metric: str, as_of: str) -> Secondary:
    reps = [r for r in data.secondary_by_delivery().get(delivery_id, []) if r["metric"] == metric]
    snap = latest_snapshot(reps, as_of)
    fut = future_reports(reps, as_of)
    nxt = fut[0] if fut else None
    nxt_val = None
    if nxt and nxt["numerator"] is not None and nxt["denominator"]:
        nxt_val = 100.0 * nxt["numerator"] / nxt["denominator"]
    nxt_on = nxt["reported_on"] if nxt else None
    if snap is None:
        return Secondary("pending" if fut else "unavailable", None, None, None, None, None, None, nxt_on, nxt_val)
    if snap["numerator"] is None:
        return Secondary("pending", None, snap["denominator"], None, snap["report_id"], snap["window_days"],
                         snap["settles_on"], nxt_on, nxt_val)
    if not snap["denominator"]:
        return Secondary("unavailable", snap["numerator"], snap["denominator"], None, snap["report_id"],
                         snap["window_days"])
    v = 100.0 * snap["numerator"] / snap["denominator"]
    return Secondary("confirmed", snap["numerator"], snap["denominator"], v, snap["report_id"], snap["window_days"])


def passes(value: Optional[float], op: str, limit: float) -> Optional[bool]:
    if value is None:
        return None
    v = round(value, 6)
    if op == "<=":
        return v <= limit
    if op == ">=":
        return v >= limit
    if op == "<":
        return v < limit
    if op == ">":
        return v > limit
    raise ValueError(op)


# ---------------------------------------------------------------- per ad x scope

@dataclass
class Candidate:
    ad_id: str
    scope_id: str
    deliveries: list[dict]
    spend: float
    outcomes: Optional[int]
    outcome_status: str
    outcome_report_ids: list[str]
    sec: Secondary  # pooled
    sec_report_ids: list[str]
    meets_limit: Optional[bool]
    primary_value: Optional[float]
    primary_name: str
    primary_unit: str
    rank_key: Optional[float]  # lower is better
    net_value: Optional[float] = None
    net_per_dollar: Optional[float] = None
    funnel: dict = field(default_factory=dict)
    notes: list[str] = field(default_factory=list)

    @property
    def fundable(self) -> bool:
        return self.outcome_status == "confirmed" and self.meets_limit is True and self.rank_key is not None


def build_candidate(req: dict, scope_id: str, ad_id: str, dels: list[dict]) -> Candidate:
    as_of = req["as_of"]
    ev = req["success_event"]
    metric = req["secondary_metric"]
    op = req["secondary_operator"]
    lim = float(req["secondary_limit_pct"])
    # Only deliveries that ran on or before the cutoff count.
    dels = [d for d in dels if d["delivery_date"] <= as_of]
    spend = sum(float(d["spend_usd"]) for d in dels)
    outs = [outcome_for(d["delivery_id"], ev, as_of) for d in dels]
    secs = [secondary_for(d["delivery_id"], metric, as_of) for d in dels]
    funnel: dict = {}
    for d in dels:
        for k, v in funnel_for(d["delivery_id"], as_of).items():
            if v["count"] is not None:
                funnel.setdefault(k, {"count": 0, "report_ids": []})
                funnel[k]["count"] += v["count"]
                funnel[k]["report_ids"].append(v["report_id"])

    if dels and all(o.status == "confirmed" for o in outs):
        ostat = "confirmed"
        ocount = sum(o.count for o in outs)
    elif any(o.status == "pending" for o in outs):
        ostat, ocount = "pending", None
    else:
        ostat, ocount = "unavailable", None

    if dels and all(s.status == "confirmed" for s in secs):
        n = sum(s.numerator for s in secs)
        dd = sum(s.denominator for s in secs)
        pooled = Secondary("confirmed", n, dd, 100.0 * n / dd if dd else None,
                           secs[0].report_id if len(secs) == 1 else None, secs[0].window_days)
    elif any(s.status == "pending" for s in secs):
        p = next(s for s in secs if s.status == "pending")
        pooled = Secondary("pending", None, p.denominator, None, p.report_id, p.window_days, p.settles_on,
                           p.next_report_on, p.next_value)
    else:
        pooled = Secondary("unavailable", None, None, None, secs[0].report_id if secs else None)
    meets = passes(pooled.value, op, lim) if pooled.status == "confirmed" else None

    objective = req["objective"]
    value_per = _f(req.get("outcome_value_usd"))
    incentive = _f(req.get("incentive_cost_usd")) or 0.0
    primary_value = rank = None
    net = npd = None
    # Name the metric by objective regardless of status. net_value without a stated unit value is ranked
    # on historical cost per outcome until per-ad terms (question text or signed limits) override it.
    if objective == "max_confirmed_outcomes":
        pname, punit = "confirmed_outcomes", "count"
    elif objective == "net_value" and value_per is not None:
        pname, punit = "net_value", "USD"
    else:
        pname, punit = "cost_per_outcome", "USD"
    if ostat == "confirmed":
        if objective == "cost_per_outcome":
            primary_value = spend / ocount if ocount else None
            rank = primary_value
        elif objective == "max_confirmed_outcomes":
            primary_value = float(ocount)
            rank = -float(ocount)
        elif objective == "net_value":
            if value_per is not None:
                net = ocount * (value_per - incentive) - spend
                npd = net / spend if spend else None
                primary_value = net
                rank = -npd if npd is not None else None
            else:
                # Per-ad values come from the question text; fall back to cost per outcome ranking.
                primary_value = spend / ocount if ocount else None
                rank = primary_value
    return Candidate(
        ad_id=ad_id, scope_id=scope_id, deliveries=dels, spend=spend, outcomes=ocount, outcome_status=ostat,
        outcome_report_ids=[o.report_id for o in outs if o.report_id],
        sec=pooled, sec_report_ids=[s.report_id for s in secs if s.report_id], meets_limit=meets,
        primary_value=primary_value, primary_name=pname, primary_unit=punit, rank_key=rank,
        net_value=net, net_per_dollar=npd, funnel=funnel,
    )


# ---------------------------------------------------------------- limits

def effective_limits(scope_id: str, as_of: str) -> dict[str, dict]:
    """ad_id -> the latest ad limit effective and reported by the cutoff."""
    out: dict[str, dict] = {}
    for l in data.limits_by_scope().get(scope_id, []):
        if l["reported_on"] > as_of or l["effective_on"] > as_of:
            continue
        cur = out.get(l["ad_id"])
        if cur is None or (l["effective_on"], l["reported_on"], l["limit_id"]) > (
            cur["effective_on"], cur["reported_on"], cur["limit_id"]
        ):
            out[l["ad_id"]] = l
    return out


def future_limits(scope_id: str, as_of: str) -> list[dict]:
    return [l for l in data.limits_by_scope().get(scope_id, [])
            if l["reported_on"] > as_of or l["effective_on"] > as_of]


# ---------------------------------------------------------------- case context

@dataclass
class CaseContext:
    req: dict
    scopes: list[dict]
    eligible_scopes: list[dict]
    candidates: list[Candidate]
    limits: dict[str, dict[str, dict]]  # scope -> ad -> limit
    pending_limits: dict[str, list[dict]]
    brief: Optional[dict]


def build_context(req: dict) -> CaseContext:
    as_of = req["as_of"]
    scopes = sorted(data.scopes_by_case().get(req["case_id"], []), key=lambda s: s["scope_id"])
    cands: list[Candidate] = []
    limits = {}
    pend = {}
    for s in scopes:
        dels = data.deliveries_by_scope().get(s["scope_id"], [])
        by_ad: dict[str, list[dict]] = {}
        for d in dels:
            by_ad.setdefault(d["ad_id"], []).append(d)
        for ad_id, ds in sorted(by_ad.items()):
            cands.append(build_candidate(req, s["scope_id"], ad_id, ds))
        limits[s["scope_id"]] = effective_limits(s["scope_id"], as_of)
        pend[s["scope_id"]] = future_limits(s["scope_id"], as_of)
    elig = [s for s in scopes if s["eligible"] == 1]
    return CaseContext(req, scopes, elig, cands, limits, pend, data.brief_by_campaign().get(req["campaign_id"]))


# ---------------------------------------------------------------- allocation

@dataclass
class Allocation:
    ad_id: str
    scope_id: str
    amount: float
    cap_reason: str
    limit_id: Optional[str] = None


def ad_cap(ctx: CaseContext, scope_id: str, ad_id: str) -> tuple[Optional[float], Optional[dict]]:
    lim = ctx.limits.get(scope_id, {}).get(ad_id)
    if lim is None:
        return None, None
    return _f(lim["max_spend_usd"]), lim


def allocate(ctx: CaseContext, budget: Optional[float] = None, allowed_scopes: Optional[set] = None,
             excluded_ads: Optional[set] = None) -> tuple[list[Allocation], float]:
    budget = float(ctx.req["budget_usd"]) if budget is None else budget
    remaining = budget
    elig = {s["scope_id"]: s for s in ctx.eligible_scopes}
    if allowed_scopes is not None:
        elig = {k: v for k, v in elig.items() if k in allowed_scopes}
    scope_room = {sid: (_f(s["max_spend_usd"]) if s["max_spend_usd"] is not None else float("inf"))
                  for sid, s in elig.items()}
    pool = [c for c in ctx.candidates if c.scope_id in elig and c.fundable
            and not (excluded_ads and c.ad_id in excluded_ads)]
    pool.sort(key=lambda c: (c.rank_key, c.scope_id, c.ad_id))
    allocs: list[Allocation] = []
    for c in pool:
        if remaining <= 1e-9:
            break
        cap, lim = ad_cap(ctx, c.scope_id, c.ad_id)
        room = scope_room[c.scope_id]
        amt = min(room, remaining, cap if cap is not None else float("inf"))
        if amt == float("inf") or amt <= 1e-9:
            continue
        reason = "budget" if amt == remaining else ("ad_limit" if cap is not None and amt == cap else "scope_cap")
        allocs.append(Allocation(c.ad_id, c.scope_id, amt, reason, lim["limit_id"] if lim else None))
        scope_room[c.scope_id] -= amt
        remaining -= amt
    return allocs, round(remaining, 2)
