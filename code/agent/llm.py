"""Single Claude client wrapper: disk cache, token ledger, structured JSON output.

Every model call in the solution goes through `call_json`. Responses are cached on
disk keyed by a hash of the full request, so a rerun reproduces the same output at
zero cost, and the ledger records tokens for usage_report.md.
"""
from __future__ import annotations

import hashlib
import json
import os
import threading
from collections import defaultdict

CODE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE_DIR = os.environ.get("CAMPAIGN_LLM_CACHE", os.path.join(CODE_DIR, "cache", "llm"))
DEFAULT_MODEL = os.environ.get("CAMPAIGN_MODEL", "claude-opus-5-5")

# USD per million tokens (input, output, cache_read, cache_write_5m) - Anthropic first-party list prices.
PRICES = {
    "claude-opus-5-5": (4.00, 20.00, 0.20, 5.00),
    "claude-sonnet-5-5": (2.00, 10.00, 0.10, 2.50),
    "claude-haiku-5-5": (0.10, 0.50, 0.01, 0.125),
}


class Ledger:
    def __init__(self):
        self.lock = threading.Lock()
        self.by_model = defaultdict(lambda: {"calls": 0, "cached_calls": 0, "input": 0, "output": 0,
                                             "cache_read": 0, "cache_write": 0})

    def add(self, model: str, usage: dict, cached: bool):
        with self.lock:
            m = self.by_model[model]
            m["calls"] += 1
            m["cached_calls"] += int(cached)
            m["input"] += usage.get("input_tokens", 0)
            m["output"] += usage.get("output_tokens", 0)
            m["cache_read"] += usage.get("cache_read_input_tokens", 0) or 0
            m["cache_write"] += usage.get("cache_creation_input_tokens", 0) or 0

    def cost(self, model: str, m: dict) -> float:
        p = PRICES.get(model, PRICES[DEFAULT_MODEL])
        return (m["input"] * p[0] + m["output"] * p[1] + m["cache_read"] * p[2] + m["cache_write"] * p[3]) / 1e6

    def write_report(self, path: str, n_requests: int, creative_mode: str = "api"):
        if not self.by_model:
            lines = ["# Token usage and cost report", "",
                     f"Run: full scored dataset, {n_requests} requests (the run that generated the submitted output.csv).", "", "Model providers and models used: none (no model calls in this run).",
                     "", "| Model | Calls | Input tokens | Output tokens | Total tokens | Est. cost (USD) |",
                     "|---|---|---|---|---|---|", "| **Total** | 0 | 0 | 0 | 0 | 0.0000 |", "",
                     "- Model calls: **0**. Tokens: **0**. Cost: **$0.00** (average $0 per request).",
                     f"- Creative checker used: `{creative_mode}`. The local checker runs Apple's on-device Vision "
                     "framework (`code/tools/vision_probe.swift`: OCR, scene labels, face pose, hands) plus "
                     "deterministic rules. It makes no network calls and has no token cost.",
                     "- Everything else (retrieval, cutoff filtering, metric math, allocation, feasibility, "
                     "composition) is deterministic Python.",
                     "- The optional Claude vision path (`--creative api`, needs `ANTHROPIC_API_KEY`) was not used for "
                     "this run. A dry run (`code/scripts/creative_dryrun.py`) sizes it at 128 checks, about "
                     "$1.5–4.3 on claude-opus-5-5. When it is used, this report lists per-model calls, tokens and cost "
                     "from the API `usage` fields."]
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write("\n".join(lines) + "\n")
            return
        lines = ["# Token usage and cost report", "",
                 f"Run: full scored dataset, {n_requests} requests. Provider: Anthropic (Claude API).",
                 "Token counts are those reported by the API (`usage`) for the call that produced each response. "
                 "Calls served from the local response cache on a rerun are counted with the tokens of the original call "
                 "so the report describes the run that generated the submitted output.csv.", "",
                 "| Model | Calls | Input tokens | Output tokens | Cache read | Cache write | Total tokens | Est. cost (USD) |",
                 "|---|---|---|---|---|---|---|---|"]
        tot = {"calls": 0, "input": 0, "output": 0, "cache_read": 0, "cache_write": 0}
        tcost = 0.0
        for model, m in sorted(self.by_model.items()):
            c = self.cost(model, m)
            tcost += c
            for k in tot:
                tot[k] += m[k]
            t = m["input"] + m["output"] + m["cache_read"] + m["cache_write"]
            lines.append(f"| {model} | {m['calls']} | {m['input']:,} | {m['output']:,} | {m['cache_read']:,} | "
                         f"{m['cache_write']:,} | {t:,} | {c:.4f} |")
        T = tot["input"] + tot["output"] + tot["cache_read"] + tot["cache_write"]
        lines.append(f"| **Total** | {tot['calls']} | {tot['input']:,} | {tot['output']:,} | {tot['cache_read']:,} | "
                     f"{tot['cache_write']:,} | {T:,} | {tcost:.4f} |")
        n = max(n_requests, 1)
        lines += ["", f"- Average tokens per request: {T / n:,.1f}",
                  f"- Estimated total cost: ${tcost:.4f}",
                  f"- Estimated cost per request: ${tcost / n:.6f}", "",
                  "Prices used (USD per million tokens: input / output / cache read / cache write): " +
                  "; ".join(f"{k} {v[0]}/{v[1]}/{v[2]}/{v[3]}" for k, v in PRICES.items()) + ".",
                  "", "Deterministic steps (retrieval, metric math, allocation, verification) make no model calls. "
                  "Model calls are used only for creative inspection (vision) and request interpretation of creative "
                  "requirements."]
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")


LEDGER = Ledger()
_client = None


def client():
    global _client
    if _client is None:
        import anthropic  # resolves ANTHROPIC_API_KEY / ant auth profile from the environment

        _client = anthropic.Anthropic(max_retries=4)
    return _client


def _key(payload: dict) -> str:
    return hashlib.sha256(json.dumps(payload, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def call_json(system: str, content: list, schema: dict, model: str = DEFAULT_MODEL, max_tokens: int = 4000,
              effort: str = "medium", tag: str = "") -> dict:
    """One structured-output call. Returns the parsed JSON object (cached on disk)."""
    payload = {"model": model, "system": system, "content": content, "schema": schema, "effort": effort,
               "max_tokens": max_tokens}
    k = _key(payload)
    path = os.path.join(CACHE_DIR, k[:2], k + ".json")
    if os.path.exists(path):
        rec = json.load(open(path, encoding="utf-8"))
        LEDGER.add(model, rec["usage"], cached=True)
        return rec["result"]
    resp = client().messages.create(
        model=model,
        max_tokens=max_tokens,
        system=system,
        messages=[{"role": "user", "content": content}],
        output_config={"effort": effort, "format": {"type": "json_schema", "schema": schema}},
    )
    if resp.stop_reason == "refusal":
        raise RuntimeError(f"model refused ({tag})")
    text = next(b.text for b in resp.content if b.type == "text")
    result = json.loads(text)
    usage = {"input_tokens": resp.usage.input_tokens, "output_tokens": resp.usage.output_tokens,
             "cache_read_input_tokens": getattr(resp.usage, "cache_read_input_tokens", 0) or 0,
             "cache_creation_input_tokens": getattr(resp.usage, "cache_creation_input_tokens", 0) or 0}
    LEDGER.add(model, usage, cached=False)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"tag": tag, "model": model, "usage": usage, "result": result}, f, ensure_ascii=False)
    return result
