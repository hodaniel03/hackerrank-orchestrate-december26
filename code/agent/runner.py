"""Per-case agent loop: retrieve -> interpret -> inspect creative -> plan -> compose -> verify.

Every tool call is recorded in a trace so the evaluator can audit evidence retrieval.
"""
from __future__ import annotations

import json
import os
import time
from typing import Optional

from . import compose as C, data, engine, planner as P, rules as R, testplan


class Trace:
    def __init__(self, case_id: str):
        self.case_id = case_id
        self.steps: list[dict] = []

    def log(self, tool: str, args: dict, result_summary):
        self.steps.append({"t": round(time.time(), 3), "tool": tool, "args": args, "result": result_summary})

    def dump(self, path: str, extra: dict):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"case_id": self.case_id, "steps": self.steps, **extra}, f, ensure_ascii=False, indent=1)


def _compact(o) -> str:
    return json.dumps(o, ensure_ascii=False, separators=(",", ":"))


def run_case(req: dict, creative=None, polisher=None, trace_dir: Optional[str] = None) -> dict:
    tr = Trace(req["case_id"])
    # 1. retrieval
    ctx = engine.build_context(req)
    tr.log("get_brief", {"campaign_id": req["campaign_id"]}, ctx.brief["path"] if ctx.brief else None)
    tr.log("get_case_scopes", {"case_id": req["case_id"]},
           [{"scope_id": s["scope_id"], "eligible": s["eligible"], "cap": s["max_spend_usd"]} for s in ctx.scopes])
    tr.log("query_performance", {"case_id": req["case_id"], "as_of": req["as_of"],
                                 "event": req["success_event"], "secondary": req["secondary_metric"]},
           [{"ad": c.ad_id, "scope": c.scope_id, "deliveries": [d["delivery_id"] for d in c.deliveries],
             "spend": c.spend, "outcomes": c.outcomes, "outcome_status": c.outcome_status,
             "outcome_reports": c.outcome_report_ids, "sec": [c.sec.numerator, c.sec.denominator, c.sec.status],
             "sec_reports": c.sec_report_ids, "meets": c.meets_limit} for c in ctx.candidates])
    tr.log("get_ad_limits", {"case_id": req["case_id"], "as_of": req["as_of"]},
           {sid: {a: l["limit_id"] for a, l in lims.items()} for sid, lims in ctx.limits.items()})
    # 2. interpret request
    rr = R.parse(req["question"])
    tr.log("interpret_request", {"case_id": req["case_id"]}, {"families": rr.family})
    # 3. creative inspection
    creative_ok, creative_notes = {}, {}
    if creative is not None:
        creative_ok, creative_notes = creative.verdicts(ctx, rr, tr)
    # 4. plan
    plan = P.make_plan(ctx, rr, creative_ok)
    tr.log("plan", {"mode": plan.mode},
           {"allocations": [(a.ad_id, a.scope_id, a.amount, a.cap_reason) for a in plan.allocations],
            "unallocated": plan.unallocated, "excluded": plan.excluded})
    # 5. compose
    metrics = C.decision_metrics(ctx, plan)
    refs = C.evidence_refs(ctx, plan)
    comps, crecs = [], []
    abt = C.case_ab_tests(ctx)
    for cid, rows in abt.items():
        entry, r = C.analyzed_comparison(ctx, cid, rows)
        comps.append(entry)
        refs += r
    tr.log("get_ab_tests", {"case_id": req["case_id"], "as_of": req["as_of"]}, list(abt))
    seg_recs, seg_refs = C.segment_recommendation(ctx, plan)
    if seg_recs:
        tr.log("get_video_segments", {"case_id": req["case_id"]}, [r["source_id"] for r in seg_refs])
    crecs += seg_recs
    refs += seg_refs
    for k, note in creative_notes.items():
        crecs += note.get("recommendations", [])
        refs += note.get("refs", [])
    slot_opts, slot_src = testplan.case_slot_options(ctx)
    want_test = bool(rr.test_requested or rr.draft_test_question or rr.test_per_arm_usd is not None or slot_opts)
    if rr.zero_count_test_ad:
        zc = [c for c in ctx.candidates if c.ad_id == rr.zero_count_test_ad and c.outcome_status == "confirmed"]
        want_test = bool(zc) and all(c.outcomes == 0 for c in zc)
    if want_test:
        base = plan.allocations[0].ad_id if plan.allocations else (plan.ranking[0].ad_id if plan.ranking else None)
        element = (seg_recs[0]["proposed_change"] if seg_recs else
                   (f"the change asked in the draft question ({rr.draft_test_question})" if rr.draft_test_question
                    else "a single creative edit"))
        t = C.proposed_test(ctx, rr, plan, element, base, rr.test_scope_hint)
        deadline = testplan.question_deadline(req["question"], req["as_of"])
        if slot_opts:
            testplan.evaluate_options(slot_opts, plan.balance_for_test, deadline)
            pick = testplan.choose(slot_opts)
            shown = pick or min(slot_opts, key=lambda o: o["estimated_cost_usd"])
            t["estimated_cost_usd"] = engine.num(shown["estimated_cost_usd"])
            t["available_for_test_usd"] = engine.num(plan.balance_for_test)
            t["fits_budget"] = shown["fits_budget"]
            if deadline:
                t["fits_deadline"] = shown["fits_deadline"]
            t["feasibility"] = {
                "selected_slot": pick["slot"] if pick else None,
                "options": [{k: (engine.num(v) if isinstance(v, float) else v) for k, v in o.items()
                             if k not in ("scope_id",)} for o in slot_opts],
                "rule": "result date = start date (day zero) + ceil(required per arm / per-arm daily delivery) "
                        "delivery days + review days",
            }
            if not pick:
                why = []
                if not shown["fits_budget"]:
                    why.append(f"it needs {C.money(shown['estimated_cost_usd'])} but only "
                               f"{C.money(plan.balance_for_test)} remains after the rollout")
                if not shown["inventory_ok"]:
                    why.append(f"only {shown['available_per_arm']} eligible recipients per arm are available "
                               f"against {shown['required_per_arm']} required")
                if deadline and not shown.get("fits_deadline", True):
                    why.append(f"results would land {C.pretty_date(shown['result_date'])}, after "
                               f"{C.pretty_date(deadline)}")
                t["decision_rule"] += " Do not book the test today: " + "; ".join(why or ["no slot is feasible"]) + "."
            src = shown["source_id"]
            lim = next(l for s in ctx.scopes for l in data.limits_by_scope().get(s["scope_id"], [])
                       if l["limit_id"] == src)
            refs.append({"source_id": src, "detail": f"Signed test terms: {lim['reason']}"})
        elif deadline and "estimated_cost_usd" in t:
            t["deadline"] = deadline
        comps.append(t)
    rationale = C.rationale(ctx, plan)
    row = {
        "case_id": req["case_id"],
        "allocations_json": [{"ad_variant_id": a.ad_id, "scope": {"scope_id": a.scope_id},
                              "allocation_usd": engine.num(a.amount)} for a in plan.allocations],
        "unallocated_budget_usd": engine.num(plan.unallocated),
        "decision_metrics_json": metrics,
        "creative_recommendations_json": crecs,
        "comparisons_json": comps,
        "evidence_refs_json": _dedupe(refs),
        "rationale": rationale,
    }
    if polisher is not None:
        row = polisher.polish(req, ctx, plan, rr, row, tr)
    if trace_dir:
        tr.dump(os.path.join(trace_dir, f"{req['case_id']}.json"), {"row": row})
    return row


def _dedupe(refs: list[dict]) -> list[dict]:
    seen, out = set(), []
    for r in refs:
        k = (r["source_id"], r["detail"])
        if k not in seen:
            seen.add(k)
            out.append(r)
    return out
