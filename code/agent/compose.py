"""Builds the output row (6 JSON columns + rationale) from deterministic facts.

Text here is templated so every row is complete, grounded, and reproducible
without a model. llm_polish.py may rewrite the prose fields afterwards, but it can
never change numbers, IDs, or allocations (the verifier enforces that).
"""
from __future__ import annotations

import datetime as dt
import re
from typing import Optional

from . import data, engine, planner as P, rules as R
from .engine import CaseContext, num, r2


def pretty_date(d: Optional[str]) -> str:
    if not d:
        return "an unknown date"
    x = dt.date.fromisoformat(d)
    return x.strftime("%b ") + str(x.day)


def metric_label(m: str) -> str:
    return m.replace("_", " ")


def scope_label(s: dict) -> str:
    return s.get("region") or s.get("country") or s["scope_id"]


def money(x: Optional[float]) -> str:
    if x is None:
        return "n/a"
    x = round(x, 2)
    return f"${int(x):,}" if abs(x - round(x)) < 1e-9 else f"${x:,.2f}"


def pct(x: Optional[float]) -> str:
    if x is None:
        return "n/a"
    return f"{r2(x):g}%"


# ------------------------------------------------------------------ decision metrics

def metric_entry(ctx: CaseContext, c: engine.Candidate, plan: P.Plan) -> dict:
    req = ctx.req
    op, lim = req["secondary_operator"], float(req["secondary_limit_pct"])
    if c.outcome_status == "confirmed":
        pstat = "confirmed"
    elif c.outcome_status == "pending":
        pstat = "pending"
    else:
        pstat = "unavailable"
    pval = num(c.primary_value) if pstat == "confirmed" else None
    if pstat == "confirmed" and pval is None:
        pstat = "unavailable"  # e.g. zero settled outcomes: cost per outcome has no denominator
    e = {
        "ad_variant_id": c.ad_id,
        "scope": {"scope_id": c.scope_id},
        "spend_usd": num(c.spend),
        "qualifying_outcomes": c.outcomes if c.outcome_status == "confirmed" else None,
        "primary": {"name": c.primary_name, "value": pval, "unit": c.primary_unit, "status": pstat},
        "secondary": {
            "name": req["secondary_metric"],
            "value": num(c.sec.value) if c.sec.status == "confirmed" else None,
            "unit": "percent",
            "numerator": c.sec.numerator if c.sec.status == "confirmed" else None,
            "denominator": c.sec.denominator,
            "status": c.sec.status,
            "operator": op,
            "limit": num(lim),
            "meets_limit": c.meets_limit,
        },
    }
    if c.net_per_dollar is not None:
        e["primary"]["net_per_ad_dollar"] = r2(c.net_per_dollar)
    if c.sec.status == "pending" and c.sec.settles_on:
        e["secondary"]["expected_on"] = c.sec.settles_on
    for pr in plan.projections:
        if pr.ad_id == c.ad_id and pr.scope_id == c.scope_id:
            e["projection"] = {"block_price_usd": num(pr.price), "projected_outcomes": pr.projected_outcomes,
                               "method": "floor(block price / historical spend x historical outcomes)",
                               "source_id": pr.limit_id}
            if pr.net_value is not None:
                e["projection"]["contribution_per_outcome_usd"] = num(pr.contribution_per_outcome)
                e["projection"]["incentive_per_outcome_usd"] = num(float(req["incentive_cost_usd"] or 0))
                e["projection"]["projected_net_value_usd"] = num(pr.net_value)
                e["historical_cost_per_outcome_usd"] = num(c.spend / c.outcomes) if c.outcomes else None
                e["primary"] = {"name": "net_value", "value": num(pr.net_value), "unit": "USD", "status": "projected"}
            else:
                e["primary"] = {"name": "confirmed_outcomes", "value": pr.projected_outcomes, "unit": "count",
                                "status": "projected"}
    return e


def decision_metrics(ctx: CaseContext, plan: P.Plan) -> list[dict]:
    elig = {s["scope_id"] for s in ctx.eligible_scopes}
    funded = {(a.scope_id, a.ad_id) for a in plan.allocations}
    rows = [c for c in ctx.candidates if c.scope_id in elig]
    rows.sort(key=lambda c: ((c.scope_id, c.ad_id) not in funded, c.scope_id,
                             c.rank_key if c.rank_key is not None else 1e18))
    return [metric_entry(ctx, c, plan) for c in rows]


# ------------------------------------------------------------------ comparisons

def _split_list(text: str) -> list[str]:
    text = re.sub(r"\s+", " ", text.strip().rstrip("."))
    parts = re.split(r",\s*(?:and\s+)?|\s+and\s+", text)
    return [p.strip() for p in parts if p.strip()]


def held_fixed_list(text: str) -> list[str]:
    m = re.search(r"(?:Both arms shared|Same) (.*?)\.", text)
    out = _split_list(m.group(1)) if m else []
    m2 = re.search(r"([A-Z][^.]*held fixed)\.", text)
    if m2:
        out += _split_list(m2.group(1).replace("held fixed", ""))
    return out or [text.strip()]


def varied_list(texts: list[str]) -> list[str]:
    t = texts[0] if texts else ""
    m = re.search(r"Arm B contains the change\. (.*)$", t)
    if m:
        return [m.group(1).strip().rstrip(".")]
    m = re.search(r"(The attachment changed[^.]*|Added [^.]*|Changed [^.]*|Swapped [^.]*|Replaced [^.]*)\.", t)
    if m:
        return [m.group(1)]
    m = re.search(r"The planned comparison changed the ([^.]*)\.", t)
    if m:
        return [m.group(1)]
    return [t.split(".")[0]] if t else []


def arm_result(ctx: CaseContext, delivery_ids: list[str]) -> dict:
    req = ctx.req
    as_of = req["as_of"]
    dels = [data.delivery_by_id()[d] for d in delivery_ids if d in data.delivery_by_id()]
    spend = sum(float(d["spend_usd"]) for d in dels)
    outs = [engine.outcome_for(d["delivery_id"], req["success_event"], as_of) for d in dels]
    secs = [engine.secondary_for(d["delivery_id"], req["secondary_metric"], as_of) for d in dels]
    ok_out = dels and all(o.status == "confirmed" for o in outs)
    n_out = sum(o.count for o in outs) if ok_out else None
    ok_sec = dels and all(s.status == "confirmed" for s in secs)
    num_, den = (sum(s.numerator for s in secs), sum(s.denominator for s in secs)) if ok_sec else (None, None)
    rate = 100.0 * num_ / den if ok_sec and den else None
    cpo = spend / n_out if n_out else None
    return {
        "ad_ids": sorted({d["ad_id"] for d in dels}),
        "deliveries": [d["delivery_id"] for d in dels],
        "scopes": sorted({d["scope_id"] for d in dels}),
        "spend_usd": num(spend),
        "qualifying_outcomes": n_out,
        "outcome_status": "confirmed" if ok_out else ("pending" if any(o.status == "pending" for o in outs) else "unavailable"),
        "cost_per_outcome_usd": num(cpo),
        "secondary_value_pct": num(rate),
        "secondary_numerator": num_,
        "secondary_denominator": den,
        "secondary_status": "confirmed" if ok_sec else ("pending" if any(s.status == "pending" for s in secs) else "unavailable"),
        "meets_limit": engine.passes(rate, req["secondary_operator"], float(req["secondary_limit_pct"])) if rate is not None else None,
        "report_ids": [o.report_id for o in outs if o.report_id] + [s.report_id for s in secs if s.report_id],
    }


def case_ab_tests(ctx: CaseContext) -> dict[str, list[dict]]:
    """Completed comparisons (reported by the cutoff) that touch this case's deliveries."""
    dels = {d["delivery_id"] for c in ctx.candidates for d in c.deliveries}
    for s in ctx.scopes:
        dels |= {d["delivery_id"] for d in data.deliveries_by_scope().get(s["scope_id"], [])}
    comps = {}
    for d in dels:
        for row in data.ab_by_delivery().get(d, []):
            comps.setdefault(row["comparison_id"], None)
    out = {}
    for cid in sorted(comps):
        rows = [r for r in data.ab_by_comparison()[cid] if r["reported_on"] <= ctx.req["as_of"]]
        if rows:
            out[cid] = rows
    return out


def analyzed_comparison(ctx: CaseContext, cid: str, rows: list[dict]) -> tuple[dict, list[dict]]:
    arms: dict[str, list[dict]] = {}
    for r in rows:
        arms.setdefault(r["arm_id"], []).append(r)
    res = {a: arm_result(ctx, [r["delivery_id"] for r in rs]) for a, rs in sorted(arms.items())}
    req = ctx.req
    lim = float(req["secondary_limit_pct"])
    sec_name = metric_label(req["secondary_metric"])
    parts = []
    for a, x in res.items():
        ad = "/".join(x["ad_ids"])
        pool_note = f" pooled over {len(x['deliveries'])} deliveries" if len(x["deliveries"]) > 1 else ""
        if x["outcome_status"] == "confirmed":
            core = (f"{a} ({ad}{pool_note}) spent {money(x['spend_usd'])} for {x['qualifying_outcomes']} qualifying "
                    f"outcomes ({money(x['cost_per_outcome_usd'])} each)")
        else:
            core = f"{a} ({ad}{pool_note}) qualifying outcomes are {x['outcome_status']} at the cutoff"
        if x["secondary_status"] == "confirmed":
            core += (f"; {sec_name} {x['secondary_numerator']}/{x['secondary_denominator']} = "
                     f"{pct(x['secondary_value_pct'])}, which {'meets' if x['meets_limit'] else 'misses'} the "
                     f"{req['secondary_operator']} {lim:g}% limit")
        else:
            core += f"; {sec_name} is {x['secondary_status']} at the cutoff"
        parts.append(core + ".")
    passing = [a for a, x in res.items() if x["meets_limit"]]
    cheaper = sorted([a for a, x in res.items() if x["cost_per_outcome_usd"] is not None],
                     key=lambda a: res[a]["cost_per_outcome_usd"])
    verdict = ""
    if cheaper:
        best = cheaper[0]
        if best in passing:
            verdict = f" {best} wins on cost per outcome and passes the limit."
        elif passing:
            verdict = (f" {best} is cheaper but misses the limit, so only {', '.join(passing)} can be credited "
                       f"for a fundable result.")
        else:
            verdict = " Neither arm clears the secondary limit."
    held = held_fixed_list(rows[0]["held_fixed"])
    varied = varied_list([r["changed_element"] for r in rows])
    isolates = len(varied) == 1 and "several" not in " ".join(varied).lower()
    credit = (" Because the arms differ only in this element, the difference can be credited to it."
              if isolates else " The arms differ in more than one element, so no single element gets the credit.")
    entry = {
        "status": "analyzed",
        "comparison_id": cid,
        "arms": sorted(arms),
        "varied": varied,
        "held_fixed": held,
        "finding": " ".join(parts) + verdict + credit,
        "arm_results": [{"arm_id": a, **{k: v for k, v in x.items() if k != "report_ids"}} for a, x in res.items()],
        "arms_meeting_limit": passing,
        "pending_results": [a for a, x in res.items()
                            if x["outcome_status"] == "pending" or x["secondary_status"] == "pending"],
    }
    refs = [{"source_id": cid, "detail": f"Completed comparison reported {pretty_date(rows[0]['reported_on'])}: "
                                         f"varied {', '.join(varied)}; held fixed {', '.join(held)}."}]
    return entry, refs


def proposed_test(ctx: CaseContext, rr: R.RequestRules, plan: P.Plan, element: str, base_ad: Optional[str],
                  scope_hint: Optional[str]) -> dict:
    req = ctx.req
    lim = float(req["secondary_limit_pct"])
    op_word = "at or below" if req["secondary_operator"] in ("<=", "<") else "at or above"
    primary_word = {"cost_per_outcome": "cost per qualifying outcome falls",
                    "net_value": "net value per ad dollar rises",
                    "max_confirmed_outcomes": "confirmed qualifying outcomes rise"}[req["objective"]]
    arms = [f"Current {base_ad}" if base_ad else "Current creative", f"{base_ad or 'Creative'} with {element}"]
    held = ["audience", "placement", "offer", "CTA", "destination", "delivery dates", "spend per arm"]
    if scope_hint:
        held[0] = f"{scope_hint} audience"
    t = {
        "status": "proposed",
        "comparison_id": None,
        "arms": arms,
        "varied": [element],
        "held_fixed": held,
        "decision_rule": (f"Switch only if, after both arms settle, the change shows that {primary_word} and "
                          f"{metric_label(req['secondary_metric'])} stays {op_word} {lim:g}%; otherwise keep the "
                          f"current version."),
    }
    if rr.test_per_arm_usd is not None:
        cost = 2 * rr.test_per_arm_usd + (rr.test_setup_fee_usd or 0)
        t["estimated_cost_usd"] = num(cost)
        t["cost_breakdown"] = {"media_per_arm_usd": num(rr.test_per_arm_usd), "arms": 2,
                               "setup_fee_usd": num(rr.test_setup_fee_usd or 0)}
        t["available_for_test_usd"] = num(plan.balance_for_test)
        t["fits_budget"] = plan.balance_for_test + 1e-9 >= cost
        if not t["fits_budget"]:
            t["shortfall_usd"] = num(cost - plan.balance_for_test)
    return t


# ------------------------------------------------------------------ creative (deterministic fallback)

def segment_recommendation(ctx: CaseContext, plan: P.Plan) -> tuple[list[dict], list[dict]]:
    """Use video segment engagement: suggest opening with the segment that draws most CTA clicks per playback."""
    as_of = ctx.req["as_of"]
    funded = [a.ad_id for a in plan.allocations] or [c.ad_id for c in plan.ranking[:1]]
    best = None
    refs = []
    for c in ctx.candidates:
        for d in c.deliveries:
            segs = [s for s in data.segments_by_delivery().get(d["delivery_id"], []) if s["reported_on"] <= as_of]
            for s in segs:
                if s["cta_clicks"] is None or not s["playbacks_at_start"]:
                    continue
                rate = 100.0 * s["cta_clicks"] / s["playbacks_at_start"]
                key = (c.ad_id in funded, rate)
                if best is None or key > best[0]:
                    best = (key, c, d, s, segs)
    if best is None:
        return [], []
    _, c, d, s, segs = best
    first = min(segs, key=lambda x: x["segment_start_ms"])
    if s["segment_start_ms"] == first["segment_start_ms"]:
        return [], []
    ts = f"{_ts(s['segment_start_ms'])}–{_ts(s['segment_end_ms'])}"
    rate = 100.0 * s["cta_clicks"] / s["playbacks_at_start"]
    frate = 100.0 * (first["cta_clicks"] or 0) / first["playbacks_at_start"] if first["playbacks_at_start"] else 0
    rec = {
        "ad_variant_id": c.ad_id,
        "element": "video opening",
        "reference": ts,
        "proposed_change": f"Test a cut that opens with the {ts} scene instead of the current opening.",
        "reason": (f"That scene drew {s['cta_clicks']} CTA clicks from {s['playbacks_at_start']} playbacks "
                   f"({r2(rate)} per 100) versus {r2(frate)} per 100 in the opening; judge the cut on qualifying "
                   f"outcomes, not clicks."),
        "source_id": s["segment_report_id"],
    }
    refs = [
        {"source_id": s["segment_report_id"],
         "detail": f"{ts} in {d['delivery_id']}: {s['playbacks_at_start']} playbacks at start, "
                   f"{s['playbacks_at_end']} at end, {s['cta_clicks']} CTA clicks."},
        {"source_id": first["segment_report_id"],
         "detail": f"Opening {_ts(first['segment_start_ms'])}–{_ts(first['segment_end_ms'])} in {d['delivery_id']}: "
                   f"{first['playbacks_at_start']} playbacks, {first['cta_clicks']} CTA clicks."},
    ]
    return [rec], refs


def _ts(ms: int) -> str:
    s = ms / 1000.0
    m = int(s // 60)
    sec = s - 60 * m
    return f"{m:02d}:{int(sec):02d}" + (f".{int(round((sec - int(sec)) * 10))}" if abs(sec - round(sec)) > 1e-6 else "")


# ------------------------------------------------------------------ evidence refs

def evidence_refs(ctx: CaseContext, plan: P.Plan) -> list[dict]:
    req = ctx.req
    refs = [{"source_id": req["case_id"],
             "detail": f"Objective {req['objective']} on {metric_label(req['success_event'])}; budget "
                       f"{money(float(req['budget_usd']))}; {metric_label(req['secondary_metric'])} must be "
                       f"{req['secondary_operator']} {float(req['secondary_limit_pct']):g}%; evidence cutoff "
                       f"{pretty_date(req['as_of'])}."}]
    if ctx.brief:
        refs.append({"source_id": ctx.brief["path"], "detail": "Campaign brief: primary metric definition and qualifying outcome."})
    for s in ctx.scopes:
        if s["eligible"] == 1:
            cap = f"Spend cap {money(engine._f(s['max_spend_usd']))}." if s["max_spend_usd"] is not None else "No scope cap."
            refs.append({"source_id": s["scope_id"], "detail": f"Eligible placement in {scope_label(s)} ({s['audience']}, "
                                                                f"{s['platform']} {s['os'] or ''}, age {s['age_band']}). {cap}"})
        else:
            refs.append({"source_id": s["scope_id"], "detail": f"{scope_label(s)} scope ({s['audience']}, age "
                                                                f"{s['age_band']}, {s['language'] or 'n/a'}) is not eligible for this booking."})
    elig = {s["scope_id"] for s in ctx.eligible_scopes}
    sl = {s["scope_id"]: scope_label(s) for s in ctx.scopes}
    for c in ctx.candidates:
        if c.scope_id not in elig:
            continue
        for d in c.deliveries:
            refs.append({"source_id": d["delivery_id"],
                         "detail": f"{c.ad_id} ran in {sl[c.scope_id]} on {pretty_date(d['delivery_date'])}: "
                                   f"{money(float(d['spend_usd']))} spent, {d['impressions']:,} impressions, {d['clicks']:,} clicks."})
        for rid in c.outcome_report_ids:
            refs.append({"source_id": rid, "detail": f"{sl[c.scope_id]} qualifying outcomes for {c.ad_id}: "
                                                     f"{c.outcomes if c.outcome_status == 'confirmed' else c.outcome_status}."})
        if c.sec.status == "confirmed":
            for rid in c.sec_report_ids:
                refs.append({"source_id": rid, "detail": f"{metric_label(req['secondary_metric']).capitalize()} for "
                                                         f"{c.ad_id} in {sl[c.scope_id]}: {c.sec.numerator} of "
                                                         f"{c.sec.denominator} ({pct(c.sec.value)})."})
        else:
            for rid in c.sec_report_ids:
                exp = f" Expected {pretty_date(c.sec.settles_on)}." if c.sec.settles_on else ""
                refs.append({"source_id": rid, "detail": f"{metric_label(req['secondary_metric']).capitalize()} for "
                                                         f"{c.ad_id} in {sl[c.scope_id]} is {c.sec.status} at the cutoff.{exp}"})
    # Records behind ineligible scopes: the stronger-looking numbers that cannot be booked.
    for c in ctx.candidates:
        if c.scope_id in elig or c.outcome_status != "confirmed":
            continue
        for d in c.deliveries:
            refs.append({"source_id": d["delivery_id"],
                         "detail": f"{c.ad_id} ran in the ineligible {sl[c.scope_id]} scope ({c.scope_id}) on "
                                   f"{pretty_date(d['delivery_date'])}; its results cannot back this booking."})
        for rid in c.outcome_report_ids:
            refs.append({"source_id": rid, "detail": f"{c.outcomes} qualifying outcomes for {c.ad_id} came from the "
                                                     f"ineligible {sl[c.scope_id]} scope ({c.scope_id})."})
    # Every effective ad limit in eligible scopes (caps used, zero-dollar hard stops, signed terms).
    for sid in sorted(elig):
        for ad_id in sorted(ctx.limits.get(sid, {})):
            lim = P._limit_for(ctx, sid, ad_id)
            if lim is None:
                continue
            refs.append({"source_id": lim["limit_id"], "detail": f"Ad limit for {ad_id} in {sl[sid]}: "
                                                                 f"{money(engine._f(lim['max_spend_usd']))}. {lim['reason']}"})
    for pr in plan.projections:
        if pr.limit_id:
            lim = next(l for l in data.limits_by_scope()[pr.scope_id] if l["limit_id"] == pr.limit_id)
            refs.append({"source_id": pr.limit_id, "detail": f"Signed terms for {pr.ad_id} in {sl[pr.scope_id]}: "
                                                             f"{lim['reason']}"})
    # Creative actually funded.
    for a in plan.allocations:
        ad = data.ad_by_id().get(a.ad_id)
        if ad:
            copy = (ad["ad_copy"] or "").strip().replace("\n", " ")
            media = "text only" if not ad["media_path"] else ad["media_path"].split("\n")[0]
            refs.append({"source_id": a.ad_id, "detail": f"Funded creative copy: “{copy[:160]}” CTA "
                                                         f"“{ad['cta']}”; media: {media}."})
    for x in plan.excluded:
        if x.get("source_id") and x["source_id"].startswith("ad-limit"):
            refs.append({"source_id": x["source_id"], "detail": f"{x['ad_id']} in {sl.get(x['scope_id'], x['scope_id'])}: {x['why']}"})
    # de-duplicate, keep order
    seen, out = set(), []
    for r in refs:
        k = (r["source_id"], r["detail"])
        if k not in seen:
            seen.add(k)
            out.append(r)
    return out


# ------------------------------------------------------------------ rationale

def rationale(ctx: CaseContext, plan: P.Plan) -> str:
    req = ctx.req
    sl = {s["scope_id"]: scope_label(s) for s in ctx.scopes}
    cand = {(c.scope_id, c.ad_id): c for c in ctx.candidates}
    lim = float(req["secondary_limit_pct"])
    sec = metric_label(req["secondary_metric"])
    bits = []
    if not plan.allocations:
        bits.append(f"Hold the {money(float(req['budget_usd']))}: no eligible ad has a settled result that clears "
                    f"the {sec} limit with spend room at the cutoff.")
    for a in plan.allocations:
        c = cand[(a.scope_id, a.ad_id)]
        if plan.mode == "block":
            pr = next(p for p in plan.projections if p.ad_id == a.ad_id and p.scope_id == a.scope_id)
            bits.append(f"Book {a.ad_id}'s signed {money(a.amount)} block in {sl[a.scope_id]}: it projects "
                        f"{pr.projected_outcomes} qualifying outcomes and its {sec} is {pct(c.sec.value)}.")
        elif plan.mode == "alternatives":
            pr = next(p for p in plan.projections if p.ad_id == a.ad_id and p.scope_id == a.scope_id)
            bits.append(f"Book {a.ad_id} in {sl[a.scope_id]} for {money(a.amount)}: {pr.projected_outcomes} projected "
                        f"outcomes give {money(pr.net_value)} net after incentives and the booking price.")
        else:
            if c.primary_name == "net_value":
                metric = f"{money(c.net_value)} net ({r2(c.net_per_dollar)} per ad dollar)"
            elif c.primary_name == "confirmed_outcomes":
                metric = f"{c.outcomes} confirmed outcomes"
            else:
                metric = f"{money(c.primary_value)} per qualifying outcome"
            capw = {"ad_limit": "its ad limit", "scope_cap": "the scope cap", "budget": "the remaining budget",
                    "shared_cap": "the shared cap"}.get(a.cap_reason, a.cap_reason)
            bits.append(f"Fund {a.ad_id} in {sl[a.scope_id]} with {money(a.amount)} ({metric}, {sec} "
                        f"{pct(c.sec.value)}), up to {capw}.")
    fails = [x for x in plan.excluded if x["why"] == "fails secondary limit"]
    pend = [x for x in plan.excluded if "pending" in x["why"]]
    if fails:
        x = fails[0]
        c = cand[(x["scope_id"], x["ad_id"])]
        bits.append(f"{x['ad_id']} in {sl[x['scope_id']]} is excluded at {pct(c.sec.value)} against the "
                    f"{req['secondary_operator']} {lim:g}% limit.")
    if pend:
        x = pend[0]
        c = cand[(x["scope_id"], x["ad_id"])]
        when = f" (due {pretty_date(c.sec.settles_on or c.sec.next_report_on)})" if (c.sec.settles_on or c.sec.next_report_on) else ""
        bits.append(f"{x['ad_id']} in {sl[x['scope_id']]} cannot be funded yet because its {sec} is pending{when}.")
    if plan.unallocated > 0 and plan.allocations:
        bits.append(f"Leave {money(plan.unallocated)} unallocated because no further eligible room is supported.")
    return " ".join(bits)
