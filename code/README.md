# Campaign budget agent: "Are the Campaigns Working?"

For each of the 500 requests in `dataset/marketing_requests.csv`, this agent decides which ads to fund, in which audience scope and for how much. It explains each decision with metrics, A/B evidence, creative checks and source citations. A separate evaluator then recomputes every decision from the raw tables and gives a verdict for each case.

The agent is built evidence-first. Retrieval and every number come from deterministic code that respects the request's `as_of` cutoff. Request text is parsed into explicit rules, so a misleading deck, a stronger-looking report from an ineligible audience or a claim made only in copy cannot change the money. Judging whether the creative meets a condition is the one step that needs perception. It runs as a hybrid behind one interface: an on-device checker decides first, and a vision model (Meta `muse-spark-1.3`, or Claude) decides only the checks the local checker leaves undecided.

## Setup

Requirements: Python 3.9+, `ffmpeg`/`ffprobe` on PATH (video frames), and macOS with Xcode command-line tools (`swiftc`) for the on-device Vision probe.

```bash
cd code
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt          # Pillow; anthropic only if you use a Claude model
```

The dataset is expected at `../dataset/` (the repository layout). The Swift probe compiles itself into `code/cache/bin/` on first use.

## Reproduce `output.csv` (one command)

From the repository root:

```bash
python3 code/main.py
```

This writes `output.csv` at the repository root, one trace per case in `code/traces/`, and `code/evaluation/usage_report.md`. It needs **no API key**: the 128 model answers behind the submitted run are shipped in `code/recorded_responses/` (one JSON per request, keyed by a hash of the full request) and are replayed. A full replay takes about a minute (2–3 minutes the first time, while frames and Vision results are cached).

To query the model live, set `MODEL_API_KEY` (Meta Model API, `https://api.meta.ai/v1`) or `ANTHROPIC_API_KEY`, and delete `code/recorded_responses/` or point `CAMPAIGN_LLM_CACHE` elsewhere. If the key is missing or the API keeps failing, the local verdicts stand on their own.

Other commands:

```bash
python3 code/evaluation/main.py              # evaluator on output.csv + traces -> code/evaluation/evaluation.md
python3 code/main.py --samples               # run the 37 sample requests -> code/runs/sample_output.csv
python3 code/evaluation/main.py --samples    # score the sample run against dataset/sample_output.csv
python3 code/scripts/baseline_vs_samples.py  # allocation-only regression against the worked samples
python3 code/scripts/test_creative_local.py  # local creative checker vs the hand labels
python3 code/scripts/test_creative.py        # vision model vs the hand labels (needs a key)
python3 code/main.py --creative local        # local checker only (no model at all)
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
            ├─ creative_local.py + creative.py   inspect_creative (local first, model fills gaps)
            │                 → {(scope, ad): (ok | None, why, source)}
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

**Creative inspection (hybrid).** Each check is one (written placement condition, creative) pair; there are 128 in the scored set. The local checker (`creative_local.py`) judges the creative as it was served:
- Media: only the playback window from `video_segment_metrics` for video, the cleared crop when one is signed, and galleries in served order.
- `tools/vision_probe.swift` runs Apple's Vision framework on each frame: OCR, scene labels, face yaw (forward vs side profile), people and hands. The results are cached.
- Exact rules cover the structural conditions: caption-only, exactly one image, full gallery, maximum N-second slot, body-copy language, CTA, video vs still.
- Other conditions are split into required and excluded phrases. The competing creatives for the same placement are scored against them, and evidence seen in the played frames counts more than file names or copy. The creative with the clearly higher score passes, the other fails, and an unclear margin returns "uncertain".
- The vision model (`creative.py`, through `llm.call_json`) gets one structured-output call per check: the condition, copy, CTA and the frames that actually played, each labelled with its timestamp (or only the cleared crop). It returns `satisfies` (yes/no/uncertain), evidence, a timestamp or image reference and a proposed change. For a request-level placement requirement, the prompt asks whether this ad *is* the named creative, not whether it is complete. `muse-*` models go to Meta's OpenAI-compatible API through the standard library; `claude-*` models go through the Anthropic SDK.
- `HybridInspector` keeps the local verdict when it is decided and uses the model's verdict otherwise. Both raw verdicts and the final one are logged in each trace (`combine_creative_verdicts`). Why hybrid: on 27 hand labels, the local checker had 0 wrong verdicts but abstained on about a fifth of all checks, while the model decided everything but made 3 false "no" calls. Combined, all 128 checks are decided.

**Safety against adversarial inputs.**
- Request text never moves money directly. It is parsed into a small set of typed rules, and every number comes from the tables.
- Evidence after `as_of`, ineligible scopes, peer or competitor deliveries and preliminary limit rows are excluded. Where they look stronger, they are cited as excluded so the rationale explains why.
- Copy claims do not satisfy visual conditions.
- No input text is executed. Only creative checks reach the model. Condition and ad text are passed as labelled data in the user content, the model must answer in a fixed JSON schema, and its verdict can only remove a candidate. It can never add money or change a number.

## Evaluator

`evaluation/main.py` is written separately from the agent. It does not import the engine, planner or composer. It shares only the table loaders (`data.py`) and the question parser (`rules.py`), so a parsing error would affect both sides. It re-derives everything from the SQLite tables:
- **Evidence:** the right brief, scopes and cutoff; trace steps present; every cited ID exists and was visible at `as_of`; key records cited.
- **Reasoning:** each metric value and status recomputed, including projections; comparison arms pooled and recomputed; proposed tests checked for a single varied element and for cost and deadline when the request specifies them; creative verdicts read from the trace.
- **Decision:** eligibility, budget, scope caps, effective ad limits, shared caps and the secondary limit; greedy optimality for the objective; single-pick modes; and no funded ad whose creative inspection failed.

It writes one verdict per case: PASS, WARN (soft issue) or FAIL (a hard check broke), with the reason and the relevant trace steps.

Current results:
- **Scored run:** 500 cases, **494 PASS, 6 WARN, 0 FAIL**. The 6 WARNs are cases where budget is left idle because no fundable candidate remains. Example: in case_513 the only ad showing the required matcha pair fails the 8% cancellation limit, so the $135 is held.
- **Samples (vs `dataset/sample_output.csv`):** allocations match exactly in 37/37, metric values 270/270, source recall 99.1%, comparison sets 37/37.

We tested the evaluator by planting errors (overspend, cap breach, ineligible scope, tampered metric, bad citation). It flagged each one.

## Known limitations

- **Creative judgement is the weakest link.**
  - Hand labels: `evaluation/creative_gold.json` holds 27 checks. They are used only by the test scripts, never at runtime, and were written by our own agent, so they are not ground truth.
  - Scores on those labels: local checker 26/27 (0 wrong, 1 undecided); model alone 24/27; hybrid 27/27.
  - We looked at the labels while tuning, and the two prompt fixes (judge only the cleared crop; treat a named requirement as "is this the named creative?") came from the model's misses on them. These figures are therefore optimistic.
  - A more independent signal is the mirrored case pairs: a "dark device" slot and a "silver device" slot over the same two ads should fund opposite ads. They do in 30 of 32 pairs (local only: 27).
  - Where both decided, the local checker and the model disagreed on 16 of 104 checks. In those cases the local verdict was used.
- **Request parsing is template-driven.** `rules.py` covers the question families in this dataset. An unseen phrasing falls back to the base greedy plan, which still respects every hard constraint.
- **Platform dependence.** The Vision probe needs macOS. Elsewhere the local checker uses copy, CTA and media structure only, so its verdicts can differ, and more checks would go to the model.

## Cost and reproducibility

- The submitted run made **128 calls to `muse-spark-1.3`** (Meta Model API): about 409K tokens, **$1.02** in total, about $0.002 per request. See `evaluation/usage_report.md`. A replay from `recorded_responses/` costs nothing and produces the identical report.
- The output is deterministic. The Vision probe pins every request's model revision and runs on the CPU only, because unpinned defaults gave different person counts in two separately compiled binaries. Output text never quotes raw OCR strings or scores (both stay in the traces). Different macOS or `ffmpeg` versions could still shift OCR slightly; that can only affect the creative checks.
- Live model calls use `temperature: 0`, but provider models are not guaranteed deterministic. That is why the run's responses are recorded and replayed. Check: a fresh extract of `code.zip` with no key reproduces `output.csv` and `usage_report.md` byte for byte.
- No secrets are read from files. Keys come only from the environment (`MODEL_API_KEY`, `ANTHROPIC_API_KEY`).
