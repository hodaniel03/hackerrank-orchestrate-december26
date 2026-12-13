# Token usage and cost report

Run: full scored dataset, 500 requests. Providers: Meta (Model API).
Token counts are those reported by the API (`usage`) for the call that produced each response. Calls served from the local response cache on a rerun are counted with the tokens of the original call so the report describes the run that generated the submitted output.csv.

| Model | Calls | Input tokens | Output tokens | Cache read | Cache write | Total tokens | Est. cost (USD) |
|---|---|---|---|---|---|---|---|
| muse-spark-1.3 | 128 | 165,514 | 188,784 | 54,670 | 0 | 408,968 | 1.0174 |
| **Total** | 128 | 165,514 | 188,784 | 54,670 | 0 | 408,968 | 1.0174 |

- Average tokens per request: 817.9
- Estimated total cost: $1.0174
- Estimated cost per request: $0.002035

Prices used (USD per million tokens: input / output / cache read / cache write): claude-opus-5-5 4.0/20.0/0.2/5.0; claude-sonnet-5-5 2.0/10.0/0.1/2.5; claude-haiku-5-5 0.1/0.5/0.01/0.125; muse-spark-1.3 1.25/4.25/0.15/0.0; muse-spark-1.2 1.25/4.25/0.15/0.0; muse-wonder-1.0 4.0/20.0/0.2/0.0; muse-ember-1.1 0.07/0.35/0.002/0.0.

Deterministic steps (retrieval, metric math, allocation, verification) make no model calls. Model calls are used only for creative inspection (vision): one structured-output call per (placement condition, creative) pair.

Creative checker mode: hybrid (local checker first, vision model for undecided checks). The on-device checker (Apple Vision OCR, labels, face pose, hands, plus rules) runs first at no token cost; the model's verdict is used where the local checker is undecided. Calls served from the on-disk response cache are counted with the tokens of the original call.
