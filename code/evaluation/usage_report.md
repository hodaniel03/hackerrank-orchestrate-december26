# Token usage and cost report

Run: full scored dataset, 500 requests (the run that generated the submitted output.csv).

Model providers and models used: none (no model calls in this run).

| Model | Calls | Input tokens | Output tokens | Total tokens | Est. cost (USD) |
|---|---|---|---|---|---|
| **Total** | 0 | 0 | 0 | 0 | 0.0000 |

- Model calls: **0**. Tokens: **0**. Cost: **$0.00** (average $0 per request).
- Creative checker used: `local`. The local checker runs Apple's on-device Vision framework (`code/tools/vision_probe.swift`: OCR, scene labels, face pose, hands) plus deterministic rules. It makes no network calls and has no token cost.
- Everything else (retrieval, cutoff filtering, metric math, allocation, feasibility, composition) is deterministic Python.
- The optional Claude vision path (`--creative api`, needs `ANTHROPIC_API_KEY`) was not used for this run. A dry run (`code/scripts/creative_dryrun.py`) sizes it at 128 checks, about $1.5–4.3 on claude-opus-5-5. When it is used, this report lists per-model calls, tokens and cost from the API `usage` fields.
