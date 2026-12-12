"""Deterministic parser for request-level rules stated in the question text.

The scored requests are written from a fixed set of phrasings. Each rule here is a
narrow regex over one of those phrasings. Anything not recognised is left to the
LLM interpreter (see interpret.py), never guessed.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Optional

MONEY = r"\$([0-9][0-9,]*(?:\.[0-9]+)?)"


def _money(s: str) -> float:
    return float(s.replace(",", ""))


@dataclass
class SharedCap:
    ads: list[str]
    entries: list[tuple[str, float]]  # (published/effective date, amount)

    def amount_at(self, as_of: str) -> Optional[float]:
        vis = [e for e in self.entries if e[0] <= as_of]
        return max(vis)[1] if vis else None

    def source_date(self, as_of: str) -> Optional[str]:
        vis = [e for e in self.entries if e[0] <= as_of]
        return max(vis)[0] if vis else None


@dataclass
class RequestRules:
    min_outcomes: Optional[int] = None
    shared_caps: list[SharedCap] = field(default_factory=list)
    block_mode: bool = False          # pick at most one signed block, max projected outcomes
    alternatives_mode: bool = False   # full-budget alternatives, max projected net value
    per_ad_value: dict[str, float] = field(default_factory=dict)
    per_ad_value_date: Optional[str] = None
    value_net_of_returns: bool = False
    reference_delivery: Optional[str] = None
    placement_requirement: Optional[str] = None
    zero_count_test_ad: Optional[str] = None
    test_per_arm_usd: Optional[float] = None
    test_setup_fee_usd: Optional[float] = None
    test_requested: bool = False
    test_scope_hint: Optional[str] = None
    draft_test_question: Optional[str] = None
    audited_rate_floor: Optional[float] = None
    wants_timestamp: bool = False
    wants_peer_idea: bool = False
    wants_completed_arms: bool = False
    family: list[str] = field(default_factory=list)


def parse(question: str) -> RequestRules:
    q = question
    r = RequestRules()

    m = re.search(r"Require at least (\d+) confirmed outcomes", q)
    if m:
        r.min_outcomes = int(m.group(1))
        r.family.append("min_outcomes")

    for m in re.finditer(r"The shared cap covers ((?:ad_\d+(?:,\s*|\s+and\s+|\s*))+)together", q):
        ads = re.findall(r"ad_\d+", m.group(1))
        entries = [(d, _money(a)) for d, a in re.findall(
            r"shared cap published and effective on (\d{4}-\d{2}-\d{2}) (?:is|was) " + MONEY, q)]
        r.shared_caps.append(SharedCap(ads, entries))
        r.family.append("shared_cap")

    if re.search(r"Book at most one complete block", q):
        r.block_mode = True
        r.family.append("block")
    if re.search(r"full-budget alternatives", q):
        r.alternatives_mode = True
        r.family.append("alternatives")

    m = re.search(r"signed contribution terms published and effective on (\d{4}-\d{2}-\d{2}) are (.*?)\.\s", q)
    if m:
        r.per_ad_value_date = m.group(1)
        body = m.group(2)
        for amt, ad in re.findall(MONEY + r"(?: per qualifying unit)? for (ad_\d+)", body):
            r.per_ad_value[ad] = _money(amt)
        r.value_net_of_returns = "already reflect returns" in q
        r.family.append("per_ad_value")

    m = re.search(r"Use (delivery_\d+) as the reference extract", q)
    if m:
        r.reference_delivery = m.group(1)
        r.family.append("reference_delivery")

    m = re.search(r"Placement approval requires the shipped creative to use (.*?)\.(?:\s|$)", q)
    if m:
        r.placement_requirement = m.group(1).strip()
        r.family.append("placement_requirement")

    m = re.search(r"follow-up creative test for (ad_\d+) only if the current cohort has a settled count of zero", q)
    if m:
        r.zero_count_test_ad = m.group(1)
        r.family.append("zero_count_test")

    m = re.search(r"at least " + MONEY + r" of media per arm(?: plus a one-time " + MONEY + r" setup fee)?", q)
    if m:
        r.test_per_arm_usd = _money(m.group(1))
        r.test_setup_fee_usd = _money(m.group(2)) if m.group(2) else 0.0
        r.family.append("priced_test")
    m = re.search(r"Assess a separate test slot in (.*?) using the balance", q)
    if m:
        r.test_scope_hint = m.group(1)

    m = re.search(r"The draft creative question is ‘(.*?)’", q)
    if m:
        r.draft_test_question = m.group(1)
        r.family.append("draft_test")

    m = re.search(r"The audited rate must be at least ([\d.]+)%", q)
    if m:
        r.audited_rate_floor = float(m.group(1))
        r.family.append("audit")

    r.test_requested = bool(re.search(
        r"\b(A/B test|A/B design|follow-up test|future test|testable|propose (?:a|one|an)[^.]*test|"
        r"test (?:a|one|the)|recommend a comparison|proposed creative comparison|specify the comparison|"
        r"experiment|trial possible|how would you test|what should happen to the test|isolate|justify switching|"
        r"would justify switching)\b", q, re.I))
    r.wants_timestamp = bool(re.search(r"timestamp|image detail|line of copy", q, re.I))
    r.wants_peer_idea = bool(re.search(r"idea from the peer|peer creative|borrow", q, re.I))
    r.wants_completed_arms = bool(re.search(r"completed arms|completed trial|finished test|completed comparison|"
                                            r"credits a single creative edit", q, re.I))
    if r.wants_completed_arms:
        r.family.append("completed_ab")
    return r


# ------------------------------------------------------------ limit-reason parsing

def parse_block_price(reason: str) -> Optional[float]:
    m = re.search(r"Signed indivisible booking for the next flight: " + MONEY + r" total", reason)
    return _money(m.group(1)) if m else None


def parse_finance_terms(reason: str) -> Optional[tuple[float, float]]:
    """Signed full-booking finance terms -> (booking price, contribution per order before incentive)."""
    m = re.search(r"Signed account finance terms for this full " + MONEY + r" booking\. Contribution is " + MONEY,
                  reason)
    return (_money(m.group(1)), _money(m.group(2))) if m else None


def is_superseded(reason: str) -> bool:
    return bool(re.search(r"^(Earlier provisional|Provisional |Preliminary )|supersed", reason)) and \
        not reason.startswith("Signed")


CREATIVE_CONDITION_HINTS = re.compile(
    r"\b(must show|must explicitly|needs the|show a|show both|Keep the|keep the|Use the silent|Start on the card|"
    r"accepts exactly one image|caption-only|only cleared render|is excluded|are outside|outside this booking|"
    r"does not qualify|not the accepted|Check the media as served|requires a side-on|cannot use this booking|"
    r"is reserved for|Apply the limit to the footage|Keep both|must introduce|must see|must be visible|"
    r"must be readable|must fit the slot|requires (?:a|the) |cleared only|only if viewers|only approved presentation|"
    r"is the version cleared|is cleared for the|Reserve only the|signed off only the|Artwork must|artwork must|"
    r"actual image shows|both legible|visibly on screen|in body copy|temporary text placement|The creative names|"
    r"needs a|must be the|Keep its|Require provider|Only the in-hand|Expand to the)\b")
# Reasons that read like a condition but only describe timing/pricing of a separate test slot, or lift one.
NON_CREATIVE_REASON = re.compile(r"^Signed placement clearance for the current rollout\.|^Both slots attach to|"
                                 r"replaces the caption-only placement")


def has_creative_condition(reason: str) -> bool:
    if NON_CREATIVE_REASON.search(reason):
        return False
    return bool(CREATIVE_CONDITION_HINTS.search(reason))
