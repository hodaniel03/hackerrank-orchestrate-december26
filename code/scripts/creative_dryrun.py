"""Enumerate every creative check across the scored (or sample) requests, extract frames, estimate cost.

    python3 code/scripts/creative_dryrun.py            # 500 scored cases
    python3 code/scripts/creative_dryrun.py --samples  # 37 sample cases
    python3 code/scripts/creative_dryrun.py --no-frames

Writes code/runs/creative_checks.json. Makes no model calls.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from collections import Counter

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, CODE)

from agent import creative as CR, data, engine, planner as P, rules as R  # noqa: E402

# opus-5-5 list price per million tokens
PRICE_IN, PRICE_OUT = 4.0, 20.0
TEXT_TOKENS = 700      # system prompt + condition + copy + labels
OUT_TOKENS = 250


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--samples", action="store_true")
    ap.add_argument("--no-frames", action="store_true", help="skip ffmpeg extraction")
    ap.add_argument("--out", default=os.path.join(CODE, "runs", "creative_checks.json"))
    args = ap.parse_args()
    src = "sample_marketing_requests.csv" if args.samples else "marketing_requests.csv"
    reqs = data.read_requests(os.path.join(data.DATASET, src))

    checks, by_kind, by_media, cases = [], Counter(), Counter(), set()
    img_tokens_actual = 0
    n_images = 0
    uniq_payloads = set()
    for req in reqs:
        ctx = engine.build_context(req)
        rr = R.parse(req["question"])
        plan = P.make_plan(ctx, rr)
        funded = {(a.scope_id, a.ad_id) for a in plan.allocations}
        for chk in CR.enumerate_checks(ctx, rr):
            cases.add(chk.case_id)
            by_kind[chk.kind + ("" if chk.limit_signed in (None, True) else "_superseded")] += 1
            kind = ("text-only" if not chk.media else
                    "video-window" if chk.window else
                    "video-full" if any(CR.is_video(p) for p in chk.media) else
                    "gallery" if len(chk.media) > 1 else "image")
            by_media[kind] += 1
            j = chk.to_json()
            j["media_kind"] = kind
            j["funded_by_engine"] = chk.key() in funded
            plan_items = CR.media_plan(chk) if not args.no_frames else []
            j["frames"] = [{"label": lab, "path": os.path.relpath(p, CODE) if p else None} for lab, p in plan_items]
            toks = sum(CR.image_tokens(p) for _, p in plan_items if p)
            j["est_image_tokens"] = toks
            key = (chk.condition, chk.ad_id, json.dumps(chk.window, sort_keys=True))
            if key not in uniq_payloads:
                uniq_payloads.add(key)
                img_tokens_actual += toks
                n_images += sum(1 for _, p in plan_items if p)
            checks.append(j)

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(checks, f, ensure_ascii=False, indent=1)

    n_calls = len(uniq_payloads)  # identical payloads hit the llm disk cache
    in_tok = img_tokens_actual + TEXT_TOKENS * n_calls
    out_tok = OUT_TOKENS * n_calls
    cost = (in_tok * PRICE_IN + out_tok * PRICE_OUT) / 1e6
    hi_in = n_images * 1600 + TEXT_TOKENS * n_calls
    lo_in = n_images * 1000 + TEXT_TOKENS * n_calls
    print(f"requests: {len(reqs)}  cases with checks: {len(cases)}  checks: {len(checks)}")
    print("by condition source:", dict(by_kind))
    print("by media kind:", dict(by_media))
    print(f"funded by current engine plan: {sum(c['funded_by_engine'] for c in checks)}")
    print(f"unique model calls (after cache dedupe): {n_calls}; images sent: {n_images}")
    print(f"estimated tokens (w*h/750 per image): input {in_tok:,}, output {out_tok:,} -> ${cost:.2f} on opus-5-5")
    print(f"conservative band (1,000-1,600 tokens/image): input {lo_in:,}-{hi_in:,} -> "
          f"${(lo_in * PRICE_IN + out_tok * PRICE_OUT) / 1e6:.2f}-${(hi_in * PRICE_IN + out_tok * PRICE_OUT) / 1e6:.2f}")
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
