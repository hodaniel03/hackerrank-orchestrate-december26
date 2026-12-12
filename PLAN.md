# Battle Plan: "Are the Campaigns Working?" (HackerRank Orchestrate Dec 2026)

Owner: headmaster agent. Every worker agent reads this file before starting and follows its contracts.
Do not edit anything under `dataset/`. Do not hand-edit `output.csv`. Fix the code and rerun it.

---

## 1. What wins

Scoring checks, per case (500 cases):
1. **Eligible ads + placements**: right `ad_variant_id` × `scope_id`, eligible scope, within the scope cap, the ad limit and the budget.
2. **Budget reconciles**: `sum(allocations) + unallocated_budget_usd == budget_usd`.
3. **Objective + secondary limit**: the funded option is best on the primary metric among the options that **pass** the secondary limit with **settled** evidence at `as_of`.
4. Metrics, creative recs, comparisons, citations and rationale **follow from evidence available by `as_of`**.
5. Deliverables: evaluator verdict per case, usage report, traces, log.

**Core thesis:** this is mostly a deterministic data problem with a thin language layer.
- Python computes the numbers: metrics, the cutoff filter, caps, allocations and A/B pooling. These must be exactly right.
- An LLM is used only where language matters: reading question-specific instructions (overrides such as "use the room in each approved market", "price bookings independently", or test prices and deadlines), ad-limit reason text, creative inspection (images/videos) and writing rationale/recommendation text.
- Most of the score comes from getting the deterministic part exactly right, so build that first.
- Treat the 37 sample cases with worked answers (`sample_output.csv`) as a regression suite. Every change is measured against them.

---

## 1b. STATUS (headmaster, updated 2026-12-12)

**Done (headmaster):** `code/agent/data.py`, `engine.py`, `rules.py`, `planner.py`.
`python3 code/scripts/baseline_vs_samples.py` → **37/37 exact allocation + unallocated matches** with no LLM.
Confirmed: the cutoff rules, settles_on → pending, pooling of secondary rates, the greedy fill (rank by primary, cap = min(scope room, effective ad limit, shared cap, budget), so a second ad can take leftover scope room), and net value = outcomes×value − spend, ranked per dollar.

### Question families in the 500 scored requests (templated, synthetic)
| Family (trigger phrase) | n | Handled by | Status |
|---|---|---|---|
| default "fund where results support" | most | planner greedy | done |
| `Require at least N confirmed outcomes` | 40 | rules.min_outcomes | done (never binds on current data, kept as a guard) |
| `The shared cap covers ad_X and ad_Y together` + dated is/was amounts | 18 | rules.shared_caps → planner | done |
| `Book at most one complete block` (max_confirmed) → limit reason "Signed indivisible booking $N" ; projected = floor(price/hist_spend × hist_outcomes) | 10 | planner block mode | done |
| `full-budget alternatives` (net_value) → limit reason "Signed account finance terms … $N booking. Contribution is $C"; net = floor(price×out/spend)×(C − incentive) − price; at most one; none if ≤0 | 10 | planner alternatives mode | done |
| `signed contribution terms … $22 per unit for ad_X and $25 for ad_Y` | 6 | rules.per_ad_value | done |
| `The audited rate must be at least N%` | 10 | secondary metric already = audit share | done (verify) |
| **`Placement approval requires the shipped creative to use <X>`** | 20 | **creative.py (vision)** | **TODO A3**: decide which ad's copy+media matches X; exclude the others |
| **Ad-limit reasons with creative conditions** ("must show…", "caption-only", "only the top N% of the image", "Cross-check this unit…") | ~27 limit rows, plus "Decide what can go live today" (30) | **creative.py (vision)** | **TODO A3**: a verdict per (scope, ad) of (ok: bool, why, cited timestamp/detail) |
| `Report both completed arms` / `credits a single creative edit` (ab_tests) | ~60 | comparisons.py | TODO A3: pool arms, report primary + secondary per arm; "changed_element" text may say "use the ad catalog and playback window to verify" → inspect media |
| `Propose one follow-up A/B test` / `draft creative question` / `Say whether the proposed comparison should affect today's spend` | ~66 | comparisons.py | TODO: proposed test JSON with decision_rule; it never changes today's allocation |
| `A useful comparison requires at least $N per arm [+ $F setup fee]` | 14 | comparisons.py | TODO: estimated_cost = 2N+F, available_for_test = plan.balance_for_test, fits_budget; fits_deadline only if a date is given (dates may sit in limit reasons) |
| `settled count of zero` → test only if ad_X's settled outcome count == 0 | 20 | comparisons.py | TODO |
| `Use delivery_N as the reference extract` / `A past campaign report looks stronger` / peer ideas | 38 + 19 | compose | TODO: explain why the peer/past delivery is not a fair benchmark (different scope/eligibility/goal/window); cite the peer creative detail |
| `Explain which breakdown matters` | 44 | compose | TODO: say which dimension separates eligible from ineligible scopes |

### Open worker tasks (pick one, log it in log.txt)
- **A3-vision (highest value left):** `code/agent/creative.py`. For each media file: images → send the image; videos → ffmpeg frames at 1 fps (with timestamps) plus the ffprobe duration. Cache under `code/cache/creative/<ad_id>.json`. API: `creative_verdicts(ctx, rules) -> {(scope_id, ad_id): (ok|None, why, source_id)}` covering the placement_requirement + creative-condition ad limits. The planner already accepts this dict (`make_plan(ctx, rr, creative_ok)`).
- **A4-evaluator:** `code/evaluation/main.py`. Deterministic checks + the sample diff + one verdict per case → evaluation.md.
- **A2-compose:** headmaster is writing `compose.py` (deterministic JSON + templated rationale). An optional LLM polish layer comes after.

---

## 1c. Interface contract (frozen; only the headmaster changes it)

Pipeline: `code/main.py` → `agent/runner.run_case(req, creative, polisher, trace_dir)` for each request.

- `agent/data.py`: in-memory table loaders. `DATASET`, `REPO_ROOT`, `table(name)`, `scopes_by_case()`, `deliveries_by_scope()`, `delivery_by_id()`, `outcomes_by_delivery()`, `secondary_by_delivery()`, `limits_by_scope()`, `ab_by_delivery()`, `ab_by_comparison()`, `segments_by_delivery()`, `ad_by_id()`, `brief_by_campaign()`, `read_requests(path)`.
- `agent/engine.py`: `build_context(req) -> CaseContext(req, scopes, eligible_scopes, candidates, limits, pending_limits, brief)`. `Candidate` holds ad_id, scope_id, deliveries (delivery_date ≤ as_of only), spend, outcomes, outcome_status, outcome_report_ids, sec (a pooled `Secondary`: status/numerator/denominator/value/settles_on), sec_report_ids, meets_limit, primary_value/name/unit, rank_key (lower is better), net_value, net_per_dollar, funnel. Helpers: `outcome_for`, `secondary_for`, `passes(value, op, limit)`, `latest_snapshot`, `num`, `r2`.
- `agent/rules.py`: `parse(question) -> RequestRules`. Fields: min_outcomes, shared_caps, block_mode, alternatives_mode, per_ad_value, reference_delivery, **placement_requirement**, zero_count_test_ad, test_per_arm_usd, test_setup_fee_usd, draft_test_question, wants_timestamp, wants_peer_idea, wants_completed_arms and family (a list of tags). Also `has_creative_condition(reason)`, `parse_block_price`, `parse_finance_terms` and `is_superseded`.
- `agent/planner.py`: `make_plan(ctx, rr, creative_ok=None) -> Plan(allocations, unallocated, mode, excluded, projections, ranking, balance_for_test, ...)`. `_limit_for(ctx, scope_id, ad_id)` gives the effective ad limit (signed beats provisional on the same date).
  - **`creative_ok` contract:** `{(scope_id, ad_id): (ok: bool|None, why: str, source_id: str)}`. `ok is False` → the planner excludes that ad×scope and records `why`/`source_id`. `True`/`None` → no exclusion.
- `agent/runner.py`: calls `creative.verdicts(ctx, rr, trace) -> (creative_ok, creative_notes)`. `creative_notes`: `{(scope_id, ad_id): {"recommendations": [creative_recommendations_json entries], "refs": [evidence_refs_json entries]}}`. `trace.log(tool, args, result_summary)` records tool calls.
- `agent/llm.py`: `call_json(system, content, schema, model=DEFAULT_MODEL, max_tokens, effort, tag) -> dict`. It handles structured output, the disk cache under `code/cache/llm/` and the token `LEDGER` (written to `evaluation/usage_report.md` by main.py). **All model calls go through it.** Model default `claude-opus-5-5` (env `CAMPAIGN_MODEL`).
- Output: `./output.csv` (header in main.HEADER, compact JSON cells). Traces: `code/traces/<case_id>.json` = `{"case_id", "steps": [{t, tool, args, result}], "row": {...the output row as dicts...}}`. Sample run: `python3 code/main.py --samples` → `code/runs/sample_output.csv` + `code/runs/sample_traces/`.
- Commands: `python3 code/main.py --no-llm` (deterministic, no key needed) and `python3 code/scripts/baseline_vs_samples.py` (must stay at 37/37).
- **No API credentials are configured yet.** Code that calls the model must degrade cleanly: catch a missing credential, warn, and return empty verdicts. Never crash the run.

---

## 2. Data model (verified)

| Table | Key | Notes / traps |
|---|---|---|
| `marketing_requests.csv` | case_id | 500 rows. objective ∈ {cost_per_outcome 418, net_value 52, max_confirmed_outcomes 30}. operator `<=` 490, `>=` 10. `outcome_value_usd` (36 rows) and `incentive_cost_usd` (10 rows) are sometimes set. The question text carries extra rules. |
| `case_scopes` | scope_id → case_id | `eligible` 0/1 and `max_spend_usd` cap. Rows with a null case_id are **peer** scopes. |
| `ads` | ad_id | `ad_source` campaign/peer, copy, CTA, `media_path` (relative to `dataset/`). |
| `delivery_report` | delivery_id | scope_id + ad_id + date + impressions/clicks/spend. |
| `outcome_reports` | report_id | Per delivery+event, **multiple snapshots by `reported_on`** (167 delivery/event pairs revised). `settles_on` set ⇒ count NULL ⇒ **pending**. `stage` is funnel or outcome. Pick the event that matches the request's `success_event`. |
| `secondary_reports` | report_id | numerator/denominator/window_days. Same snapshot and pending logic. |
| `ad_limits` | limit_id | Per scope × ad: `max_spend_usd` and/or `remaining_capacity`. **`effective_on` may be after as_of** (68 rows). Some limits are superseded. The `reason` text can impose creative conditions ("only if viewers can see a Fold8 screen labeled Quick Share", "white SKU cannot be used"). |
| `ab_tests` | comparison_id, arm_id, delivery_id | Arms can span several deliveries. Use `reported_on` ≤ as_of. Free-text changed_element/held_fixed. |
| `video_segment_metrics` | segment_report_id | Per delivery, ms ranges, playbacks, cta_clicks. |
| `campaign_briefs/*.md` | campaign_id | Primary metric definition, qualifying outcome, budget, testing allowance, deadline. |

### Cutoff rules (as_of). Make these one tested function.
- Use only records with `reported_on <= as_of` (and for limits, `effective_on <= as_of`, unless the question asks about a future window).
- For each (delivery, event) use the **latest** snapshot on or before as_of.
- If that snapshot has `settles_on` and a null count, the status is `pending` and the value is `null`. A report that only arrives after as_of is also `pending`/`unavailable` (see sample case_01: the Seattle text uninstall report "arrives Jun 8, a day late" ⇒ pending ⇒ not fundable).
- A zero denominator is `unavailable`. A measured 0 is `0`, never null.

### Metric formulas
- `cost_per_outcome` = spend / qualifying outcomes (sum both across the deliveries of the same ad × scope when that's justified).
- `net_value` = outcomes × outcome_value_usd − incentive costs (read the question: "signed contribution per unit" may differ per ad). Per-dollar ratios when asked.
- `max_confirmed_outcomes` = maximize confirmed outcomes.
- Secondary = numerator / denominator × 100, compared against `secondary_limit_pct` using the operator. Round to 2 dp (the samples use 3.33, 7.14, 9.09).

### Allocation rule (matches sample case_01 / case_02)
For each eligible scope, choose the ad that is best on the primary metric **among the ads that pass the secondary limit with confirmed data**. Allocate `min(scope.max_spend_usd, ad_limit.max_spend_usd (effective), remaining budget)`. Fill scopes in order of primary-metric rank. Leave the rest as `unallocated_budget_usd`. Never fund a failed or pending secondary, an ineligible scope or an ad with a zero limit. The question can override this. Examples: "one slot only", "book Chicago, the Twin Cities buy has ended" and "price independently". An LLM "request interpreter" emits structured overrides (see A2).

---

## 3. Architecture (`code/`)

```
code/
  main.py                    # entry: python3 code/main.py → ./output.csv (repo root)
  agent/
    data.py                  # loaders, all SQLite access, as_of filtering (A1)
    metrics.py               # primary/secondary calc, status, pooling (A1)
    allocate.py              # caps, ranking, budget fill (A1)
    interpret.py             # LLM: question → structured RequestSpec JSON (A2)
    creative.py              # media inspection + cache (A3)
    comparisons.py           # analyzed A/B + proposed tests, cost/deadline feasibility (A3)
    compose.py               # build the 6 JSON columns + rationale (A2)
    tools.py                 # tool functions exposed to the LLM (get_brief, query_performance, inspect_creative, ...)
    llm.py                   # single client wrapper: caching, token accounting, retries
    schema.py                # dataclasses / pydantic for output rows
  evaluation/
    main.py                  # evaluator (A4)
    evaluation.md            # generated: one verdict per scored case_id
    usage_report.md          # generated from llm.py token ledger
  traces/                    # per-case JSON trace (tools called, records used, outputs)
  cache/                     # media descriptions, LLM response cache (keyed by prompt hash)
  prompts/                   # all prompt templates
  requirements.txt
  README.md
```

The `tools.py` layer matters because the statement explicitly asks for "tools to retrieve the brief, query performance, inspect creative". Expose them as real tool functions and log every call into `traces/<case_id>.json`. The evaluator uses these traces to judge evidence retrieval.

---

## 4. Workstreams (parallel agents)

### A1. Deterministic engine (the most important workstream, start immediately)
- `data.py`, `metrics.py`, `allocate.py`.
- Function `build_case_context(case_id) -> dict` returns the brief, scopes (eligible + caps), ads, deliveries per scope, settled/pending metrics per ad × scope, effective ad limits, A/B tests and video segments. Everything is filtered to as_of, and each value carries its source IDs.
- Function `baseline_plan(ctx) -> allocations, unallocated, decision_metrics`.
- **Done when** the baseline allocations match `sample_output.csv` on the largest possible share of the 37 sample cases. Report the exact-match rate and list every mismatch with its reason.

### A2. Request interpreter + composer (LLM)
- `interpret.py`: one LLM call per case → `RequestSpec` JSON. Fields: target scopes/markets named, single-slot vs fill, per-ad value overrides, test prices/fees/deadline, whether a test proposal is requested, whether a new creative brief is requested, whether peer benchmarking is involved, whether a timestamp or creative detail must be cited, and extra calculations requested (e.g. "max late orders tolerable", "impact of one reversed order", "net per dollar").
- Pass the brief + question + compact context (not raw DB dumps) → keep tokens low.
- `compose.py`: produces `creative_recommendations_json`, `comparisons_json`, `evidence_refs_json` and `rationale`. **Numbers come from A1 only.** The LLM formats them and never computes them. Validate every number in the LLM text against the context.
- Rationale style: 2–3 plain sentences like the samples. Name the chosen ad, its metric and the reason the alternatives lost.

### A3. Creative + comparisons
- `creative.py`: precompute a description of **every media file once** (≈100 files) and cache it in `cache/media/*.json`. Images: a vision model describes them. Videos: extract frames with ffmpeg every 1s plus the timestamps, then describe them with timestamps. This covers ad-limit conditions ("Quick Share label visible", "all-black shoe") and timestamp citations (30 requests mention timestamps, 35 mention image, 37 mention copy).
- Join `video_segment_metrics` to find the drop-off and CTA-click peaks → propose "open with X" edits citing `MM:SS–MM:SS` and the `video-segment_NN` ID.
- `comparisons.py`: for each ab_test available by as_of, pool arm deliveries and compute primary + secondary per arm with spend and outcome counts. Write the finding. Credit an element only when held_fixed isolates it. Proposed tests: arms, varied, held_fixed and decision_rule. When prices are given: `estimated_cost_usd` (both arms + fees), `available_for_test_usd` = budget − rollout allocations, `fits_budget`, and `fits_deadline` (delivery + reporting days vs the deadline) only if a deadline is given.
- Peer ads: benchmark only when the goal, audience and window are comparable. Otherwise explain why they aren't (sample case_33).

### A4. Evaluator + harness
- `evaluation/main.py` has two layers:
  1. **Deterministic checks** (run on all 500): header/columns, 500 unique case_ids, valid compact JSON arrays, budget reconciliation, every allocation scope belongs to the case and is eligible, scope caps and effective ad limits respected, no funded ad × scope with a failed or pending secondary, every cited source_id exists and was reported ≤ as_of, decision_metrics numbers recomputed and matching, no `null` where a measured 0 is required.
  2. **Sample regression** (37 cases): diff against `sample_output.csv` field by field. Scores: allocation exact-match, unallocated delta, metric value match and cited-source recall.
  3. Optional **LLM judge** (cheap model) on reasoning/creative claims vs the trace, in batches.
- Writes `evaluation/evaluation.md` with one verdict per case_id (PASS / WARN / FAIL + reason + key steps).
- Runs after every engine change. This is the team scoreboard.

### A5. Ops / packaging / compliance (lightweight, can be the headmaster)
- `log.txt` (append-only, the format in AGENTS.md) **every turn, every agent**, with the worktree/parent agent identified.
- `llm.py` token ledger → `usage_report.md` (provider, model, calls, input/output tokens, totals, avg per request, cost).
- README: setup, the single run command, how comparisons are used, how the evaluator works, and nondeterminism (temperature 0, cache).
- Final: run the full pipeline, run the evaluator, package `code.zip` from a clean `submission-stage/`, build `output.csv` and `chat_transcript.zip` (log.txt + agent-trace.zip). Keep the dataset, .env and caches of secrets out.

---

## 5. Sequencing

| Phase | Who | Output | Gate |
|---|---|---|---|
| 0 | Headmaster | PLAN.md, log.txt, skeleton dirs, `requirements.txt`, API key via env var | done |
| 1 | A1 ‖ A3 media precompute ‖ A4 deterministic checks + sample diff | baseline engine, media cache, scoreboard | baseline runs on all 537 cases with no crash |
| 2 | A2 interpreter + composer, A3 comparisons | full rows | evaluator passes structural checks on 500 |
| 3 | All | iterate on sample mismatches, one failure category at a time | sample allocation match ≥ 90% |
| 4 | A4 + A5 | final run, evaluation.md, usage_report.md, zips | SUBMISSION.md checklist green |

**Iteration loop:** run on samples → evaluator diff → group mismatches by cause (cutoff, cap, pooling, interpretation) → fix the engine → rerun. Never tune to a single case with hard-coded IDs. Graders will notice, and it breaks generalization to the 500.

---

## 6. Rules for all worker agents
1. Read PLAN.md, problem_statement.md and dataset/output_json.md first.
2. Stay inside your module. Shared interfaces (`build_case_context` output shape, `RequestSpec`) are changed only by the headmaster.
3. Append your turn to `log.txt` (AGENTS.md format, with `Parent Agent: headmaster` and your worktree).
4. No secrets in code or logs. The API key comes from the `ANTHROPIC_API_KEY` env var only.
5. LLM calls go through `llm.py` only (for the cache and token ledger). Use temperature 0.
6. Commit to a branch per workstream. The headmaster merges.

## 7. Model / cost choice
- Interpreter + composer: a mid-tier model (`claude-sonnet-5-5`) with a compact context. Expect about 2 calls per case.
- Media descriptions: one-time vision pass, cached.
- Optional LLM judge: `claude-haiku-5-5`, batched.
- Cache on the prompt hash so reruns are free and reproducible.
