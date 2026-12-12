"""Test creative inspection against the hand-labelled gold checks (code/evaluation/creative_gold.json).

    python3 code/scripts/test_creative.py            # offline checks; model accuracy too if credentials work
    python3 code/scripts/test_creative.py --offline  # never call the model

Offline it verifies, for every gold check, that the check is enumerated with the expected condition source,
media resolution (text-only / image / gallery / video), the playback window from video_segment_metrics and frame
extraction. With working credentials it also runs CreativeInspector on each gold check and reports accuracy.
"""
from __future__ import annotations

import argparse
import json
import os
import sys

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, CODE)

from agent import creative as CR, data, engine, rules as R  # noqa: E402

GOLD = os.path.join(CODE, "evaluation", "creative_gold.json")

# Structural expectations that follow from the dataset (not from the model).
EXPECT_WINDOWS = {("case_71", "ad_200"): (400, 4400), ("case_71", "ad_201"): (31700, 35800),
                  ("case_249", "ad_192"): (0, 3900), ("case_249", "ad_193"): (0, 10005)}


def find_check(gold: dict):
    reqs = {r["case_id"]: r for r in data.read_requests(os.path.join(data.DATASET, "marketing_requests.csv"))}
    req = reqs[gold["case_id"]]
    ctx = engine.build_context(req)
    rr = R.parse(req["question"])
    for chk in CR.enumerate_checks(ctx, rr):
        if chk.scope_id == gold["scope_id"] and chk.ad_id == gold["ad_id"] and chk.source_id == gold["source_id"]:
            return ctx, rr, chk
    return ctx, rr, None


def offline(gold: dict, chk) -> list[str]:
    errs = []
    if chk is None:
        return ["check not enumerated"]
    t = gold["type"]
    vids = [p for p in chk.media if CR.is_video(p)]
    if t == "text-only" and chk.media:
        errs.append(f"expected no media, got {chk.media}")
    if t == "gallery" and len(chk.media) < 2:
        errs.append("expected a multi-image gallery")
    if t in ("image", "image-crop") and (len(chk.media) != 1 or vids):
        errs.append(f"expected one image, got {chk.media}")
    if t == "image-crop" and CR.crop_top_pct(chk.condition) is None:
        errs.append("crop percentage not parsed")
    if t == "video-window":
        if not vids:
            errs.append("expected a video")
        elif not chk.window:
            errs.append("expected a playback window from video_segment_metrics")
    exp = EXPECT_WINDOWS.get((gold["case_id"], gold["ad_id"]))
    if exp and (not chk.window or (chk.window["start_ms"], chk.window["end_ms"]) != exp):
        errs.append(f"window {chk.window and (chk.window['start_ms'], chk.window['end_ms'])} != {exp}")
    for p in chk.media:
        if not os.path.exists(os.path.join(data.DATASET, p)):
            errs.append(f"missing media file {p}")
    items = CR.media_plan(chk)
    if chk.media and not items:
        errs.append("no frames/images planned")
    missing = [lab for lab, p in items if p is None]
    if missing:
        errs.append(f"frame extraction failed for {missing}")
    if chk.window:
        times = CR.frame_times(chk.window["start_ms"], chk.window["end_ms"])
        if times[0] != chk.window["start_ms"] or times[-1] > chk.window["end_ms"] or len(times) > CR.MAX_FRAMES:
            errs.append(f"bad frame times {times}")
    if t == "image-crop" and len(items) != 2:
        errs.append("expected full image + cleared crop")
    return errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true")
    args = ap.parse_args()
    golds = json.load(open(GOLD, encoding="utf-8"))["checks"]
    ok_struct = 0
    pairs = []
    for g in golds:
        ctx, rr, chk = find_check(g)
        errs = offline(g, chk)
        status = "ok " if not errs else "ERR"
        ok_struct += not errs
        n_frames = len(CR.media_plan(chk)) if chk else 0
        win = f"{CR.ts(chk.window['start_ms'])}-{CR.ts(chk.window['end_ms'])}" if chk and chk.window else "-"
        print(f"[{status}] {g['case_id']:9s} {g['ad_id']:7s} {g['source_id']:13s} {g['type']:13s} "
              f"window={win:15s} frames={n_frames:2d} gold={g['label']}" + (f"  {errs}" if errs else ""))
        pairs.append((g, ctx, rr, chk))
    print(f"\nstructural: {ok_struct}/{len(golds)} gold checks resolve correctly")
    if args.offline:
        return 0 if ok_struct == len(golds) else 1

    insp = CR.CreativeInspector()
    correct = n = unsure = 0
    for g, ctx, rr, chk in pairs:
        if chk is None:
            continue
        try:
            res = insp.judge(chk)
        except Exception as e:
            if CR._is_credential_error(e):
                print(f"\nmodel accuracy: skipped (no usable credentials: {type(e).__name__})")
                return 0 if ok_struct == len(golds) else 1
            print(f"  {g['case_id']} {g['ad_id']}: call failed {type(e).__name__}: {e}")
            continue
        pred = {"yes": True, "no": False}.get(res.get("satisfies"))
        n += 1
        unsure += pred is None
        correct += pred == g["label"]
        mark = "ok " if pred == g["label"] else "MISS"
        print(f"[{mark}] {g['case_id']} {g['ad_id']} gold={g['label']} pred={res.get('satisfies')} "
              f"ref={res.get('reference')!r} :: {res.get('evidence')}")
    if n:
        print(f"\nmodel accuracy: {correct}/{n} ({100.0 * correct / n:.1f}%), uncertain {unsure}")
    from agent import llm
    for model, m in llm.LEDGER.by_model.items():
        print(f"tokens {model}: in {m['input']:,} out {m['output']:,} cost ${llm.LEDGER.cost(model, m):.4f}")
    return 0 if ok_struct == len(golds) else 1


if __name__ == "__main__":
    sys.exit(main())
