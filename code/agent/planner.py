"""Turns a CaseContext + parsed rules (+ optional creative verdicts) into a rollout plan.

All decisions are deterministic given the inputs. Creative verdicts come from
creative.py (vision/LLM) and are cached, so reruns are reproducible.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Optional

from . import engine, rules as R
from .engine import Allocation, Candidate, CaseContext


@dataclass
class Projection:
    ad_id: str
    scope_id: str
    price: float
    projected_outcomes: int
    contribution_per_outcome: Optional[float] = None
    net_value: Optional[float] = None
    limit_id: Optional[str] = None
    eligible: bool = True
    reason: str = ""


@dataclass
class Plan:
    allocations: list[Allocation]
    unallocated: float
    mode: str
    excluded: list[dict] = field(default_factory=list)  # {ad_id, scope_id, why, source_id}
    projections: list[Projection] = field(default_factory=list)
    shared_cap_notes: list[dict] = field(default_factory=list)
    ranking: list[Candidate] = field(default_factory=list)
    scope_room_after: dict = field(default_factory=dict)
    ad_room_after: dict = field(default_factory=dict)
    balance_for_test: float = 0.0


def _limit_for(ctx: CaseContext, scope_id: str, ad_id: str) -> Optional[dict]:
    """Effective ad limit, preferring signed/updated limits over provisional ones on the same date."""
    from . import data

    as_of = ctx.req["as_of"]
    rows = [l for l in data.limits_by_scope().get(scope_id, [])
            if l["ad_id"] == ad_id and l["reported_on"] <= as_of and l["effective_on"] <= as_of]
    if not rows:
        return None
    rows.sort(key=lambda l: (l["effective_on"], l["reported_on"], 0 if R.is_superseded(l["reason"]) else 1,
                             l["limit_id"]))
    return rows[-1]


def _signed_terms(ctx: CaseContext, scope_id: str, ad_id: str, block: bool):
    """Latest visible limit row carrying usable signed block/finance terms for the current booking."""
    from . import data

    as_of = ctx.req["as_of"]
    rows = [l for l in data.limits_by_scope().get(scope_id, [])
            if l["ad_id"] == ad_id and l["reported_on"] <= as_of and l["effective_on"] <= as_of
            and "Not approved for the current booking" not in l["reason"] and not R.is_superseded(l["reason"])]
    for l in sorted(rows, key=lambda l: (l["effective_on"], l["reported_on"], l["limit_id"]), reverse=True):
        if block:
            p = R.parse_block_price(l["reason"])
            if p is not None:
                return l, p, None
        else:
            ft = R.parse_finance_terms(l["reason"])
            if ft:
                return l, ft[0], ft[1]
    return None, None, None


def apply_value_overrides(ctx: CaseContext, rr: R.RequestRules) -> None:
    """Per-ad signed contribution from the request text (net_value cases without a value column)."""
    if not rr.per_ad_value:
        return
    if rr.per_ad_value_date and rr.per_ad_value_date > ctx.req["as_of"]:
        return
    for c in ctx.candidates:
        v = rr.per_ad_value.get(c.ad_id)
        if v is None or c.outcome_status != "confirmed":
            continue
        c.net_value = c.outcomes * v - c.spend
        c.net_per_dollar = c.net_value / c.spend if c.spend else None
        c.primary_name, c.primary_unit = "net_value", "USD"
        c.primary_value = c.net_value
        c.rank_key = -c.net_per_dollar if c.net_per_dollar is not None else None


def make_plan(ctx: CaseContext, rr: R.RequestRules, creative_ok: Optional[dict] = None) -> Plan:
    """creative_ok: {(scope_id, ad_id): (bool|None, why, source_id)} creative-condition verdicts."""
    creative_ok = creative_ok or {}
    req = ctx.req
    budget = float(req["budget_usd"])
    apply_value_overrides(ctx, rr)

    elig = {s["scope_id"]: s for s in ctx.eligible_scopes}
    excluded: list[dict] = []
    pool: list[Candidate] = []
    for c in ctx.candidates:
        if c.scope_id not in elig:
            continue
        lim = _limit_for(ctx, c.scope_id, c.ad_id)
        if c.outcome_status != "confirmed":
            excluded.append({"ad_id": c.ad_id, "scope_id": c.scope_id, "why": f"outcome {c.outcome_status}",
                             "source_id": (c.outcome_report_ids or [None])[0]})
            continue
        if c.meets_limit is not True:
            why = ("secondary pending at cutoff" if c.sec.status == "pending" else
                   "secondary unavailable" if c.sec.status == "unavailable" else "fails secondary limit")
            excluded.append({"ad_id": c.ad_id, "scope_id": c.scope_id, "why": why,
                             "source_id": (c.sec_report_ids or [None])[0]})
            continue
        if rr.min_outcomes and c.outcomes < rr.min_outcomes:
            excluded.append({"ad_id": c.ad_id, "scope_id": c.scope_id,
                             "why": f"only {c.outcomes} confirmed outcomes, below the {rr.min_outcomes} minimum",
                             "source_id": (c.outcome_report_ids or [None])[0]})
            continue
        if lim is not None and lim["max_spend_usd"] is not None and float(lim["max_spend_usd"]) <= 0:
            excluded.append({"ad_id": c.ad_id, "scope_id": c.scope_id, "why": "zero ad limit: " + lim["reason"],
                             "source_id": lim["limit_id"]})
            continue
        v = creative_ok.get((c.scope_id, c.ad_id))
        if v is not None and v[0] is False:
            excluded.append({"ad_id": c.ad_id, "scope_id": c.scope_id, "why": v[1], "source_id": v[2]})
            continue
        if c.rank_key is None:
            continue
        pool.append(c)
    pool.sort(key=lambda c: (c.rank_key, c.scope_id, c.ad_id))

    # ------------------------------------------------ single-pick modes
    if rr.block_mode or rr.alternatives_mode:
        projs: list[Projection] = []
        for c in pool:
            lim, price, contrib = _signed_terms(ctx, c.scope_id, c.ad_id, rr.block_mode)
            if lim is None:
                continue
            if price is None or not c.spend:
                continue
            proj = math.floor(price * c.outcomes / c.spend + 1e-9)
            p = Projection(c.ad_id, c.scope_id, price, proj, contrib, limit_id=lim["limit_id"])
            if contrib is not None:
                inc = float(req["incentive_cost_usd"] or 0)
                p.net_value = round(proj * (contrib - inc) - price, 2)
            room = engine._f(elig[c.scope_id]["max_spend_usd"])
            if price > budget + 1e-9 or (room is not None and price > room + 1e-9):
                p.eligible, p.reason = False, "block price exceeds budget or scope cap"
            projs.append(p)
        ok = [p for p in projs if p.eligible]
        if rr.alternatives_mode:
            ok = [p for p in ok if p.net_value is not None and p.net_value > 0]
            ok.sort(key=lambda p: (-p.net_value, p.price, p.ad_id))
        else:
            ok.sort(key=lambda p: (-p.projected_outcomes, p.price, p.ad_id))
        allocs = []
        if ok:
            b = ok[0]
            allocs = [Allocation(b.ad_id, b.scope_id, b.price, "signed_block", b.limit_id)]
        spent = sum(a.amount for a in allocs)
        return Plan(allocs, round(budget - spent, 2), "alternatives" if rr.alternatives_mode else "block",
                    excluded, projs, ranking=pool, balance_for_test=round(budget - spent, 2))

    # ------------------------------------------------ greedy fill
    remaining = budget
    scope_room = {sid: (engine._f(s["max_spend_usd"]) if s["max_spend_usd"] is not None else math.inf)
                  for sid, s in elig.items()}
    shared = []
    for sc in rr.shared_caps:
        amt = sc.amount_at(req["as_of"])
        if amt is not None:
            shared.append({"ads": set(sc.ads), "room": amt, "cap": amt, "date": sc.source_date(req["as_of"])})
    allocs: list[Allocation] = []
    ad_room: dict = {}
    for c in pool:
        lim = _limit_for(ctx, c.scope_id, c.ad_id)
        cap = engine._f(lim["max_spend_usd"]) if lim else None
        key = (c.scope_id, c.ad_id)
        ad_room[key] = cap if cap is not None else math.inf
        if remaining <= 1e-9:
            continue
        amt = min(scope_room[c.scope_id], remaining, ad_room[key])
        groups = [g for g in shared if c.ad_id in g["ads"]]
        for g in groups:
            amt = min(amt, g["room"])
        if amt == math.inf or amt <= 1e-9:
            continue
        if amt == remaining:
            reason = "budget"
        elif groups and amt == min(g["room"] for g in groups):
            reason = "shared_cap"
        elif cap is not None and amt == cap:
            reason = "ad_limit"
        else:
            reason = "scope_cap"
        allocs.append(Allocation(c.ad_id, c.scope_id, round(amt, 2), reason, lim["limit_id"] if lim else None))
        scope_room[c.scope_id] -= amt
        ad_room[key] -= amt
        remaining -= amt
        for g in groups:
            g["room"] -= amt
    remaining = round(remaining, 2)
    return Plan(allocs, remaining, "greedy", excluded, ranking=pool,
                shared_cap_notes=[{"ads": sorted(g["ads"]), "cap": g["cap"], "date": g["date"],
                                   "room_after": round(g["room"], 2)} for g in shared],
                scope_room_after={k: (None if v == math.inf else round(v, 2)) for k, v in scope_room.items()},
                ad_room_after={f"{k[0]}|{k[1]}": (None if v == math.inf else round(v, 2)) for k, v in ad_room.items()},
                balance_for_test=remaining)
