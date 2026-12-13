"""Entry point: generate one campaign plan per scored request.

    python3 code/main.py                       # scored run -> ./output.csv
    python3 code/main.py --samples             # sample run -> code/runs/sample_output.csv
    python3 code/main.py --no-llm              # deterministic only (no API key needed)
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agent import data, runner  # noqa: E402

HEADER = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
          "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale"]
CODE_DIR = os.path.dirname(os.path.abspath(__file__))


def compact(o) -> str:
    return json.dumps(o, ensure_ascii=False, separators=(",", ":"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--samples", action="store_true", help="run on the 37 sample requests")
    ap.add_argument("--no-llm", action="store_true", help="never call a model (creative checks run locally)")
    ap.add_argument("--creative", choices=["auto", "local", "api", "off"], default="auto",
                    help="creative checker: api = Claude vision, local = on-device Apple Vision + rules, "
                         "auto = hybrid when a key is set or recorded responses exist, else local")
    ap.add_argument("--only", nargs="*", help="case ids to run")
    ap.add_argument("--out", help="output CSV path")
    args = ap.parse_args()

    if args.samples:
        src = os.path.join(data.DATASET, "sample_marketing_requests.csv")
        out = args.out or os.path.join(CODE_DIR, "runs", "sample_output.csv")
        trace_dir = os.path.join(CODE_DIR, "runs", "sample_traces")
    else:
        src = os.path.join(data.DATASET, "marketing_requests.csv")
        out = args.out or os.path.join(data.REPO_ROOT, "output.csv")
        trace_dir = os.path.join(CODE_DIR, "traces")
    reqs = data.read_requests(src)
    if args.only:
        reqs = [r for r in reqs if r["case_id"] in set(args.only)]

    creative = polisher = None
    mode = args.creative
    if mode == "auto":
        from agent import llm as _llm
        has_key = os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("MODEL_API_KEY")
        recorded = os.path.isdir(_llm.CACHE_DIR) and any(f.endswith(".json") for _, _, fs in os.walk(_llm.CACHE_DIR)
                                                         for f in fs)
        # recorded responses replay without a key; a cache miss without a key falls back to the local checker
        mode = "api" if ((has_key or recorded) and not args.no_llm) else "local"
    if mode == "api" and args.no_llm:
        mode = "local"
    if mode == "api":
        try:
            from agent import creative as creative_mod, creative_local, llm
            creative = creative_local.HybridInspector(creative_mod.CreativeInspector())
            print(f"creative model: {llm.DEFAULT_MODEL} ({llm.provider_of(llm.DEFAULT_MODEL)})", file=sys.stderr)
        except Exception as e:
            print(f"[warn] API creative inspector unavailable ({e}); using local checker", file=sys.stderr)
            mode = "local"
    if mode == "local":
        from agent import creative_local
        creative = creative_local.LocalCreativeInspector()
    print(f"creative checker: {mode}", file=sys.stderr)

    rows = []
    for i, req in enumerate(reqs, 1):
        row = runner.run_case(req, creative=creative, polisher=polisher, trace_dir=trace_dir)
        rows.append(row)
        if i % 50 == 0:
            print(f"{i}/{len(reqs)}", file=sys.stderr)

    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(HEADER)
        for r in rows:
            w.writerow([r["case_id"], compact(r["allocations_json"]), r["unallocated_budget_usd"],
                        compact(r["decision_metrics_json"]), compact(r["creative_recommendations_json"]),
                        compact(r["comparisons_json"]), compact(r["evidence_refs_json"]), r["rationale"]])
    if getattr(creative, "model", None) is not None:
        mode = "hybrid (local checker first, vision model for undecided checks)"
        if creative.model.disabled:
            print("[warn] model path became unavailable; local verdicts used where it was missing", file=sys.stderr)
            mode += "; model unavailable for part of the run"
        print(f"model filled {creative.filled} undecided creative verdict(s)", file=sys.stderr)
    if not args.samples and not args.only:
        from agent import llm
        if llm.USED_KEYS and os.path.isdir(llm.CACHE_DIR):  # keep only responses this full run used
            for dp, _, fs in os.walk(llm.CACHE_DIR):
                for f in fs:
                    if f.endswith(".json") and f[:-5] not in llm.USED_KEYS:
                        os.remove(os.path.join(dp, f))
        llm.LEDGER.write_report(os.path.join(CODE_DIR, "evaluation", "usage_report.md"), n_requests=len(reqs),
                                creative_mode=mode)
    print(f"wrote {len(rows)} rows to {out}", file=sys.stderr)


if __name__ == "__main__":
    main()
