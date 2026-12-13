"""Single model-call wrapper: disk cache, token ledger, structured JSON output.

Two providers behind one function. `claude-*` models go through the Anthropic SDK (key: ANTHROPIC_API_KEY).
`muse-*` models go through Meta's Model API (OpenAI-compatible chat completions at https://api.meta.ai/v1,
key: MODEL_API_KEY) using only the standard library.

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
# Recorded model responses, keyed by a hash of the full request. Shipped with the code so output.csv can be
# reproduced exactly without an API key; delete the folder (or point CAMPAIGN_LLM_CACHE elsewhere) to re-query.
CACHE_DIR = os.environ.get("CAMPAIGN_LLM_CACHE", os.path.join(CODE_DIR, "recorded_responses"))
USED_KEYS: set = set()
META_BASE_URL = os.environ.get("META_MODEL_BASE_URL", "https://api.meta.ai/v1")
META_MIN_COMPLETION_TOKENS = int(os.environ.get("META_MIN_COMPLETION_TOKENS", "16000"))


def _default_model() -> str:
    if os.environ.get("CAMPAIGN_MODEL"):
        return os.environ["CAMPAIGN_MODEL"]
    if os.environ.get("ANTHROPIC_API_KEY") and not os.environ.get("MODEL_API_KEY"):
        return "claude-opus-5-5"
    return "muse-spark-1.3"  # the model behind the recorded responses


DEFAULT_MODEL = _default_model()


def provider_of(model: str) -> str:
    return "Meta (Model API)" if model.startswith("muse-") else "Anthropic (Claude API)"

# USD per million tokens (input, output, cache_read, cache_write_5m) - Anthropic first-party list prices.
PRICES = {
    "claude-opus-5-5": (4.00, 20.00, 0.20, 5.00),
    "claude-sonnet-5-5": (2.00, 10.00, 0.10, 2.50),
    "claude-haiku-5-5": (0.10, 0.50, 0.01, 0.125),
    # Meta Model API standard-mode list prices (input, output, cached input, -)
    "muse-spark-1.3": (1.25, 4.25, 0.15, 0.0),
    "muse-spark-1.2": (1.25, 4.25, 0.15, 0.0),
    "muse-wonder-1.0": (4.00, 20.00, 0.20, 0.0),
    "muse-ember-1.1": (0.07, 0.35, 0.002, 0.0),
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
                 f"Run: full scored dataset, {n_requests} requests. Providers: "
                 + ", ".join(sorted({provider_of(m) for m in self.by_model})) + ".",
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
                  "Model calls are used only for creative inspection (vision): one structured-output call per "
                  "(placement condition, creative) pair.", "",
                  f"Creative checker mode: {creative_mode}. The on-device checker (Apple Vision OCR, labels, face "
                  "pose, hands, plus rules) runs first at no token cost; the model's verdict is used where the local "
                  "checker is undecided. Calls served from the on-disk response cache are counted with the tokens "
                  "of the original call."]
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
    USED_KEYS.add(k)
    path = os.path.join(CACHE_DIR, k[:2], k + ".json")
    if os.path.exists(path):
        rec = json.load(open(path, encoding="utf-8"))
        LEDGER.add(model, rec["usage"], cached=True)
        return rec["result"]
    if model.startswith("muse-"):
        result, usage = _call_meta(system, content, schema, model, max_tokens, tag, effort)
        LEDGER.add(model, usage, cached=False)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"tag": tag, "model": model, "usage": usage, "result": result}, f, ensure_ascii=False)
        return result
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


def _to_openai_parts(content: list) -> list:
    parts = []
    for b in content:
        if b.get("type") == "image":
            src = b["source"]
            parts.append({"type": "image_url",
                          "image_url": {"url": f"data:{src['media_type']};base64,{src['data']}"}})
        else:
            parts.append({"type": "text", "text": b["text"]})
    return parts


def _call_meta(system: str, content: list, schema: dict, model: str, max_tokens: int, tag: str,
               effort: str = "medium"):
    """Meta Model API chat completions with a JSON-schema response format (stdlib HTTP, retries on 429/5xx)."""
    import random
    import time
    import urllib.error
    import urllib.request

    key = os.environ.get("MODEL_API_KEY")
    if not key:
        raise PermissionError("MODEL_API_KEY is not set (api_key missing)")
    body = {
        "model": model,
        "messages": [{"role": "developer", "content": system},
                     {"role": "user", "content": _to_openai_parts(content)}],
        # muse models reason before answering and the reasoning shares this budget
        "max_completion_tokens": max(max_tokens, META_MIN_COMPLETION_TOKENS),
        "reasoning_effort": effort,
        "temperature": 0,
        "response_format": {"type": "json_schema",
                            "json_schema": {"name": "creative_verdict", "schema": schema, "strict": True}},
    }
    data = json.dumps(body).encode()
    delay = 0.5
    for attempt in range(6):
        req = urllib.request.Request(f"{META_BASE_URL}/chat/completions", data=data, method="POST",
                                     headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                out = json.loads(r.read().decode())
            break
        except urllib.error.HTTPError as e:
            detail = e.read().decode(errors="replace")[:300]
            if e.code in (401, 403):
                raise PermissionError(f"Meta Model API auth failed ({e.code}): {detail}")
            if e.code in (429, 500, 502, 503, 504) and attempt < 5:
                ra = e.headers.get("Retry-After")
                time.sleep(max(float(ra) if ra and ra.replace(".", "").isdigit() else 0, delay)
                           + random.uniform(0, delay))
                delay *= 2
                continue
            raise RuntimeError(f"Meta Model API error {e.code} ({tag}): {detail}")
    choice = out["choices"][0]
    text = choice["message"].get("content") or ""
    if isinstance(text, list):
        text = "".join(p.get("text", "") for p in text if isinstance(p, dict))
    try:
        result = json.loads(text)
    except json.JSONDecodeError:
        raise RuntimeError(f"non-JSON reply ({tag}, finish_reason={choice.get('finish_reason')}): {text[:200]}")
    u = out.get("usage") or {}
    cached = ((u.get("prompt_tokens_details") or {}).get("cached_tokens") or 0)
    usage = {"input_tokens": (u.get("prompt_tokens") or 0) - cached, "output_tokens": u.get("completion_tokens") or 0,
             "cache_read_input_tokens": cached, "cache_creation_input_tokens": 0}
    return result, usage
