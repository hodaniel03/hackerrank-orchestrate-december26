"""Data access layer. All dataset reads go through here.

Every record returned carries its source id so downstream code can cite it.
"""
from __future__ import annotations

import csv
import os
import sqlite3
from functools import lru_cache

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DATASET = os.environ.get("CAMPAIGN_DATASET_DIR", os.path.join(REPO_ROOT, "dataset"))

_DBS = {
    "ab_tests": "ab_tests.sqlite",
    "ad_limits": "ad_limits.sqlite",
    "ads": "ads.sqlite",
    "case_scopes": "case_scopes.sqlite",
    "delivery_report": "delivery_report.sqlite",
    "outcome_reports": "outcome_reports.sqlite",
    "secondary_reports": "secondary_reports.sqlite",
    "video_segment_metrics": "video_segment_metrics.sqlite",
}


@lru_cache(maxsize=None)
def table(name: str) -> list[dict]:
    """Load a whole table into memory (the dataset is small)."""
    con = sqlite3.connect(os.path.join(DATASET, _DBS[name]))
    con.row_factory = sqlite3.Row
    rows = [dict(r) for r in con.execute(f"SELECT * FROM {name}")]
    con.close()
    return rows


def _index(name: str, key: str) -> dict[str, list[dict]]:
    out: dict[str, list[dict]] = {}
    for r in table(name):
        out.setdefault(r[key], []).append(r)
    return out


@lru_cache(maxsize=None)
def scopes_by_case() -> dict[str, list[dict]]:
    return _index("case_scopes", "case_id")


@lru_cache(maxsize=None)
def scope_by_id() -> dict[str, dict]:
    return {r["scope_id"]: r for r in table("case_scopes")}


@lru_cache(maxsize=None)
def deliveries_by_scope() -> dict[str, list[dict]]:
    return _index("delivery_report", "scope_id")


@lru_cache(maxsize=None)
def delivery_by_id() -> dict[str, dict]:
    return {r["delivery_id"]: r for r in table("delivery_report")}


@lru_cache(maxsize=None)
def outcomes_by_delivery() -> dict[str, list[dict]]:
    return _index("outcome_reports", "delivery_id")


@lru_cache(maxsize=None)
def secondary_by_delivery() -> dict[str, list[dict]]:
    return _index("secondary_reports", "delivery_id")


@lru_cache(maxsize=None)
def limits_by_scope() -> dict[str, list[dict]]:
    return _index("ad_limits", "scope_id")


@lru_cache(maxsize=None)
def ab_by_delivery() -> dict[str, list[dict]]:
    return _index("ab_tests", "delivery_id")


@lru_cache(maxsize=None)
def ab_by_comparison() -> dict[str, list[dict]]:
    return _index("ab_tests", "comparison_id")


@lru_cache(maxsize=None)
def segments_by_delivery() -> dict[str, list[dict]]:
    return _index("video_segment_metrics", "delivery_id")


@lru_cache(maxsize=None)
def ad_by_id() -> dict[str, dict]:
    return {r["ad_id"]: r for r in table("ads")}


@lru_cache(maxsize=None)
def ads_by_campaign() -> dict[str, list[dict]]:
    return _index("ads", "campaign_id")


def read_requests(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


@lru_cache(maxsize=None)
def brief_by_campaign() -> dict[str, dict]:
    """Map campaign_id -> {'path', 'slug', 'text'} from campaign_briefs/*.md."""
    out = {}
    d = os.path.join(DATASET, "campaign_briefs")
    for fn in sorted(os.listdir(d)):
        if not fn.endswith(".md"):
            continue
        text = open(os.path.join(d, fn), encoding="utf-8").read()
        import re

        m = re.search(r"campaign_\d+", text)
        if m:
            out[m.group(0)] = {"path": f"campaign_briefs/{fn}", "slug": fn[:-3], "text": text}
    return out
