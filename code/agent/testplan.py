"""Deterministic test-feasibility math from signed test-slot notes in ad limits.

Two phrasings occur in the dataset:
  A) one slot: "...test slot is January 28 / ...begins 2026-12-10. ... $22 for each arm / $23 per arm ...
     setup is $6 once / no setup charge. Each arm must book 15 ... with 34 available per arm ... 18 ... per day.
     Allow two days after delivery ..."
  B) alternative slots: "Start February 22 and allow two more days after delivery ... Standard costs $28 total,
     needs 24 assigned users per arm, has 30 available per arm in total, and delivers 12 per arm per day.
     Accelerated costs $22 total, needs 16 per arm, can deliver 16 per arm per day, and has 17 ... per arm ..."
Result date = start (day zero) + full delivery days + full review days.
"""
from __future__ import annotations

import datetime as dt
import math
import re
from typing import Optional

from . import data

MONTHS = {m: i for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july", "august",
                                      "september", "october", "november", "december"], 1)}
WORDNUM = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7}
M = r"\$([0-9]+(?:\.[0-9]+)?)"


def _date(text: str, ref: str) -> Optional[str]:
    m = re.search(r"(\d{4}-\d{2}-\d{2})", text)
    if m:
        return m.group(1)
    m = re.search(r"\b(" + "|".join(MONTHS) + r")\s+(\d{1,2})\b", text, re.I)
    if not m:
        return None
    y = int(ref[:4])
    d = dt.date(y, MONTHS[m.group(1).lower()], int(m.group(2)))
    if d < dt.date.fromisoformat(ref) - dt.timedelta(days=180):
        d = d.replace(year=y + 1)
    return d.isoformat()


def _n(s: str) -> int:
    return WORDNUM.get(s.lower(), None) or int(s)


def question_deadline(question: str, as_of: str) -> Optional[str]:
    m = re.search(r"(?:by|before)\s+((?:" + "|".join(MONTHS) + r")\s+\d{1,2})|((?:" + "|".join(MONTHS) +
                  r")\s+\d{1,2})\s+(?:result deadline|readout|deadline)", question, re.I)
    if not m:
        return None
    return _date(m.group(1) or m.group(2), as_of)


def _result_date(start: str, n_needed: int, per_day: int, review_days: int) -> tuple[int, str]:
    days = math.ceil(n_needed / per_day)
    return days, (dt.date.fromisoformat(start) + dt.timedelta(days=days + review_days)).isoformat()


def slot_options(reason: str, as_of: str) -> list[dict]:
    opts = []
    rv = re.search(r"[Aa]llow (\w+) (?:more )?days? after delivery", reason)
    review = _n(rv.group(1)) if rv else None
    # phrasing A
    m_start = re.search(r"test slot is ([A-Z][a-z]+ \d{1,2})|begins (\d{4}-\d{2}-\d{2})", reason)
    m_media = re.search(M + r" (?:for each arm|per arm)", reason)
    if m_start and m_media and review is not None:
        setup = re.search(r"setup is " + M + r" once", reason)
        need = re.search(r"(?:must book|takes) (\d+) (?:distinct |unique )?eligible (?:recipients|people) per arm|"
                         r"must book (\d+)", reason)
        avail = re.search(r"(\d+) available per arm", reason)
        perday = re.search(r"(\d+) (?:assigned )?per arm (?:per|each) day|assign (\d+) per arm each day", reason)
        if need and avail and perday:
            n = int(need.group(1) or need.group(2))
            d = int(perday.group(1) or perday.group(2))
            start = _date(m_start.group(1) or m_start.group(2), as_of)
            media = float(m_media.group(1))
            fee = float(setup.group(1)) if setup else 0.0
            days, res = _result_date(start, n, d, review)
            opts.append({"slot": "signed test slot", "start_date": start, "cost_basis": "per_arm",
                         "media_per_arm_usd": media, "setup_fee_usd": fee, "estimated_cost_usd": 2 * media + fee,
                         "required_per_arm": n, "available_per_arm": int(avail.group(1)), "per_arm_per_day": d,
                         "delivery_days": days, "review_days": review, "result_date": res})
    # phrasing B
    m_s = re.search(r"Start ([A-Z][a-z]+ \d{1,2})", reason)
    if m_s and review is not None:
        start = _date(m_s.group(1), as_of)
        for name in ("Standard", "Accelerated"):
            seg = re.search(name + r" costs " + M + r" total(.*?)(?=(?:Standard|Accelerated) costs|The slots|$)", reason)
            if not seg:
                continue
            body = seg.group(2)
            need = re.search(r"needs (\d+)", body)
            avail = re.search(r"(?:has )?(\d+) (?:approved unique users |available )per arm", body)
            perday = re.search(r"(?:delivers|deliver) (\d+) per arm per day", body)
            if need and avail and perday:
                n, d = int(need.group(1)), int(perday.group(1))
                days, res = _result_date(start, n, d, review)
                cost = float(seg.group(1))
                opts.append({"slot": name.lower(), "start_date": start, "cost_basis": "slot_total",
                             "estimated_cost_usd": cost, "setup_fee_usd": 0.0, "required_per_arm": n,
                             "available_per_arm": int(avail.group(1)), "per_arm_per_day": d,
                             "delivery_days": days, "review_days": review, "result_date": res})
    return opts


def case_slot_options(ctx) -> tuple[list[dict], Optional[str]]:
    """All signed test-slot options visible at the cutoff (provisional/too-late quotes skipped)."""
    as_of = ctx.req["as_of"]
    out, src = [], None
    for s in ctx.scopes:
        rows = [l for l in data.limits_by_scope().get(s["scope_id"], [])
                if l["reported_on"] <= as_of and l["effective_on"] <= as_of]
        for l in sorted(rows, key=lambda l: (l["effective_on"], l["limit_id"])):
            if re.match(r"Provisional|Next roster|Next ", l["reason"]):
                continue
            opts = slot_options(l["reason"], as_of)
            if opts:
                out = [dict(o, source_id=l["limit_id"], scope_id=s["scope_id"]) for o in opts]
                src = l["limit_id"]
    return out, src


def evaluate_options(opts: list[dict], balance: float, deadline: Optional[str]) -> list[dict]:
    for o in opts:
        o["available_for_test_usd"] = round(balance, 2)
        o["fits_budget"] = balance + 1e-9 >= o["estimated_cost_usd"]
        o["inventory_ok"] = o["available_per_arm"] >= o["required_per_arm"]
        if deadline:
            o["deadline"] = deadline
            o["fits_deadline"] = o["result_date"] <= deadline
        o["feasible"] = o["fits_budget"] and o["inventory_ok"] and o.get("fits_deadline", True)
    return opts


def choose(opts: list[dict]) -> Optional[dict]:
    ok = [o for o in opts if o["feasible"]]
    if not ok:
        return None
    return max(ok, key=lambda o: (o["required_per_arm"], -o["estimated_cost_usd"]))
