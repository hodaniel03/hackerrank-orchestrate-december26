# Campaign budget agent: "Are the Campaigns Working?"

For each of the 500 requests in `dataset/marketing_requests.csv`, this agent decides which ads to fund, in which audience scope and for how much. It explains each decision with metrics, A/B evidence, creative checks and source citations. A separate evaluator then recomputes every decision from the raw tables and gives a verdict for each case.

The agent is built evidence-first. Retrieval and every number come from deterministic code that respects the request's `as_of` cutoff. Request text is parsed into explicit rules, so a misleading deck, a stronger-looking report from an ineligible audience or a claim made only in copy cannot change the money. Judging whether the creative meets a condition is the one step that needs perception, and it is isolated behind one interface with two interchangeable implementations: an on-device checker (default) and Claude vision (optional).

## Setup

Requirements: Python 3.9+, `ffmpeg`/`ffprobe` on PATH (video frames), and macOS with Xcode command-line tools (`swiftc`) for the on-device Vision probe.

```bash
cd code
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt          # Pillow; anthropic only for the optional API path
```

The dataset is expected at `../dataset/` (the repository layout). The Swift probe compiles itself into `code/cache/bin/` on first use.

## Reproduce `output.csv` (one command)

From the repository root:

```bash
python3 code/main.py
```

This writes `output.csv` at the repository root, one trace per case in `code/traces/`, and `code/evaluation/usage_report.md`. A full run takes under a minute on a laptop (about 2–3 minutes the first time, while frames and Vision results are cached). It needs no network and no API key.

Other commands:

```bash
python3 code/evaluation/main.py              # evaluator on output.csv + traces -> code/evaluation/evaluation.md
python3 code/main.py --samples               # run the 37 sample requests -> code/runs/sample_output.csv
python3 code/evaluation/main.py --samples    # score the sample run against dataset/sample_output.csv
python3 code/scripts/baseline_vs_samples.py  # allocation-only regression against the worked samples
python3 code/scripts/test_creative_local.py  # creative checker vs the held-out hand labels
python3 code/main.py --creative api          # optional: Claude vision for creative checks (needs ANTHROPIC_API_KEY)
python3 code/main.py --only case_71 case_433 # selected cases
```

## Architecture

```
main.py ─► runner.run_case(request)                         one trace per case (code/traces/<case>.json)
            ├─ data.py        read-only loaders over the SQLite tables / briefs / media paths
            ├─ engine.py      tools: get_brief, get_case_scopes, query_performance, get_ad_limits
            │                 (cutoff: latest snapshot with reported_on ≤ as_of; deliveries dated ≤ as_of;
            │                  settles_on with null count → pending; zero denominator → unavailable)
            ├─ rules.py       interpret_request: question text → explicit RequestRules
            │                 (shared caps, signed blocks, full-budget alternatives, per-ad values, minimum
            │                  outcomes, placement requirements, creative conditions, test requests and prices)
            ├─ creative_local.py / creative.py   inspect_creative → {(scope, ad): (ok | None, why, source)}
            ├─ planner.py     plan: rank fundable candidates by the objective's primary metric and fill
            │                 min(scope room, effective ad limit, shared cap, remaining budget)
            ├─ testplan.py    test feasibility from signed test-slot notes (cost, inventory, result date)
            └─ compose.py     decision metrics, A/B findings, proposed tests, creative recs, evidence refs,
                              rationale
evaluation/main.py ─► independent recomputation from raw tables → evaluation.md (one verdict per case)
```

**Decision logic.**
- A candidate is an (eligible scope, ad) pair with confirmed outcomes whose secondary metric is confirmed and passes the client's limit.
- Candidates are ranked by the objective: cost per outcome, net value (outcomes × value − spend), or confirmed outcomes. Ties are broken deterministically.
- The effective ad limit is the latest row visible at the cutoff. When two rows share a date, the signed row beats the provisional one, and superseded or "not approved" revisions are ignored.
- Signed-block requests buy the block with the highest projected outcomes, `floor(price × outcomes / spend)`. Full-budget alternatives pick at most one, the one with the highest positive `projected × (contribution − incentive) − price`. In both modes the primary metric is reported with status `projected`.
- Creative verdicts can only remove a candidate (`ok is False`). An undecided verdict (`None`) never removes one.

**How comparison results are used.**
- `compose.case_ab_tests` collects completed comparisons, reported by the cutoff, that touch the case's deliveries.
- `analyzed_comparison` pools each arm's deliveries and recomputes cost per outcome and the secondary metric from the outcome and secondary reports. It does not trust any summary.
- It then states which arm wins and whether the winner passes the limit. It credits the result to the varied element only when that element is the single thing that changed.
- When the request asks for a test (detected in `rules.py`), `proposed_test` writes the arms, the single varied element, what is held fixed and a decision rule tied to the client's objective and secondary limit.
- Where a signed note prices test slots, `testplan.py` adds cost, inventory and the result date, decides `fits_budget`/`fits_deadline`, and picks the largest feasible option, or explains why none fits.

**Creative inspection (no API key).** `creative_local.py` judges the creative as it was served:
- Media: only the playback window from `video_segment_metrics` for video, the cleared crop when one is signed, and galleries in served order.
- `tools/vision_probe.swift` runs Apple's Vision framework on each frame: OCR, scene labels, face yaw (forward vs side profile), people and hands. The results are cached.
- Exact rules cover the structural conditions: caption-only, exactly one image, full gallery, maximum N-second slot, body-copy language, CTA, video vs still.
- Other conditions are split into required and excluded phrases. The competing creatives for the same placement are scored against them, and evidence seen in the played frames counts more than file names or copy. The creative with the clearly higher score passes, the other fails, and an unclear margin returns "uncertain".
- `creative.py` is the same interface backed by Claude vision (structured JSON output, frames labelled with timestamps). It runs when `ANTHROPIC_API_KEY` is set, or with `--creative api`.

**Safety against adversarial inputs.**
- Request text never moves money directly. It is parsed into a small set of typed rules, and every number comes from the tables.
- Evidence after `as_of`, ineligible scopes, peer or competitor deliveries and preliminary limit rows are excluded. Where they look stronger, they are cited as excluded so the rationale explains why.
- Copy claims do not satisfy visual conditions.
- No input text is executed or sent to a model in the default run. In the API path, request and creative text are passed as data inside the user content, and the model may only return a fixed schema.

## Evaluator

`evaluation/main.py` is written separately from the agent. It does not import the engine, planner or composer. It shares only the table loaders (`data.py`) and the question parser (`rules.py`), so a parsing error would affect both sides. It re-derives everything from the SQLite tables:
- **Evidence:** the right brief, scopes and cutoff; trace steps present; every cited ID exists and was visible at `as_of`; key records cited.
- **Reasoning:** each metric value and status recomputed, including projections; comparison arms pooled and recomputed; proposed tests checked for a single varied element and for cost and deadline when the request specifies them; creative verdicts read from the trace.
- **Decision:** eligibility, budget, scope caps, effective ad limits, shared caps and the secondary limit; greedy optimality for the objective; single-pick modes; and no funded ad whose creative inspection failed.

It writes one verdict per case: PASS, WARN (soft issue) or FAIL (a hard check broke), with the reason and the relevant trace steps.

Current results:
- **Scored run:** 500 cases, 483 PASS, 17 WARN, 0 FAIL. The WARNs are 12 creative conditions the local checker could not decide and 5 cases where budget is left idle because no other fundable candidate exists.
- **Samples (vs `dataset/sample_output.csv`):** allocations match exactly in 37/37, metric values 270/270, source recall 99.1%, comparison sets 37/37.

We tested the evaluator by planting errors (overspend, cap breach, ineligible scope, tampered metric, bad citation). It flagged each one.

## Known limitations

- **Creative judgement is the weakest link.**
  - Against 27 hand-labelled checks (`evaluation/creative_gold.json`, used only by the test script, never at runtime), the local checker gets 26 correct, 0 wrong and 1 undecided.
  - Two tuning steps were made after seeing those labels, so this figure is optimistic.
  - Of the 128 checks in the scored set, 24 come back undecided. Those keep the default ranking.
  - Mirrored case pairs (for example a "dark device" slot and a "silver device" slot over the same two ads) fund opposite ads in 27 of 32 pairs.
  - Claude vision (`--creative api`) is the intended upgrade, estimated at $1.5–4.3 for the 128 checks.
- **Request parsing is template-driven.** `rules.py` covers the question families in this dataset. An unseen phrasing falls back to the base greedy plan, which still respects every hard constraint.
- **Platform dependence.** The Vision probe needs macOS. Elsewhere the local checker uses copy, CTA and media structure only, so creative verdicts can differ.

## Cost and reproducibility

- The default run makes **0 model calls** ($0). See `evaluation/usage_report.md`.
- The output is deterministic. The Vision probe pins every request's model revision and runs on the CPU only, because unpinned defaults gave different person counts in two separately compiled binaries. Output text never quotes raw OCR strings or scores (both stay in the traces). Check: a fresh extract of `code.zip` with empty caches reproduces `output.csv` byte for byte. Different macOS or `ffmpeg` versions could still shift OCR slightly; that can only affect the creative checks.
- In API mode, responses are cached on disk (`code/cache/llm/`) so reruns are free and repeatable. The usage report then lists calls, tokens and cost per model.
- No secrets are read from files. The API path uses only `ANTHROPIC_API_KEY` from the environment.
