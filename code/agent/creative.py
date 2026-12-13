"""Creative inspection: does the creative that actually ran satisfy a placement's creative condition?

Two kinds of condition are checked, for every ad with confirmed outcomes in an eligible scope:

1. ``placement_requirement`` from the request text ("Placement approval requires the shipped creative to use X").
2. The effective ad limit for that scope x ad (``planner._limit_for``) when its reason text carries a creative
   condition (``rules.has_creative_condition``), e.g. "must show the exact E-Tech Electric trim in the artwork",
   "caption-only placement ... send no attached image or video", "Apply the limit to the footage that actually
   played in this placement".

Media resolution
- ``ads.media_path`` may be empty (text-only unit), one file, or several newline-separated files (a gallery, in
  served order).
- Videos: when ``video_segment_metrics`` has rows (reported by ``as_of``) for the ad's deliveries in that scope, only
  the played window [min segment_start_ms, max segment_end_ms] is judged. Otherwise the whole video is sampled.
  Frames are extracted with ffmpeg (about 1 per second, capped) and labelled with their timestamps.
- Images are downscaled; a "top N% of its height" condition also gets the cleared crop.

Every model call goes through ``llm.call_json`` (disk cache + token ledger). Without credentials the inspector warns
once and returns no verdicts, so the deterministic plan is unchanged and the run never crashes.

The gold labels in ``code/evaluation/creative_gold.json`` are for testing only and are never read here.
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from functools import lru_cache
from typing import Optional

from . import data, rules as R

CODE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRAME_DIR = os.environ.get("CAMPAIGN_FRAME_CACHE", os.path.join(CODE_DIR, "cache", "frames"))
FRAMES_PER_SEC = float(os.environ.get("CAMPAIGN_FRAMES_PER_SEC", "1"))
MAX_FRAMES = int(os.environ.get("CAMPAIGN_MAX_FRAMES", "12"))
IMAGE_WIDTH = int(os.environ.get("CAMPAIGN_IMAGE_WIDTH", "512"))
MAX_GALLERY_IMAGES = int(os.environ.get("CAMPAIGN_MAX_GALLERY_IMAGES", "8"))
CREATIVE_MODEL = os.environ.get("CAMPAIGN_CREATIVE_MODEL", "") or None  # None -> llm.DEFAULT_MODEL


def _bin(name: str) -> str:
    for d in ("/opt/homebrew/bin", "/usr/local/bin", "/usr/bin"):
        p = os.path.join(d, name)
        if os.path.exists(p):
            return p
    return name


FFMPEG = _bin("ffmpeg")
FFPROBE = _bin("ffprobe")
VIDEO_EXT = (".mp4", ".mov", ".m4v", ".webm")
CROSS_CHECK = "Cross-check this unit against the same placement sign-off."


# ------------------------------------------------------------------ media helpers

def media_paths(ad: Optional[dict]) -> list[str]:
    """Media files of an ad, relative to dataset/, in served order. [] for a text-only unit."""
    if not ad:
        return []
    return [p.strip() for p in (ad.get("media_path") or "").splitlines() if p.strip()]


def is_video(path: str) -> bool:
    return path.lower().endswith(VIDEO_EXT)


def _abs(rel: str) -> str:
    return os.path.join(data.DATASET, rel)


@lru_cache(maxsize=None)
def probe(rel: str) -> dict:
    """ffprobe summary: duration_s, has_audio, width, height. Empty dict if the file is missing."""
    path = _abs(rel)
    if not os.path.exists(path):
        return {}
    try:
        out = subprocess.run([FFPROBE, "-v", "error", "-show_entries",
                              "format=duration:stream=codec_type,width,height", "-of", "json", path],
                             capture_output=True, text=True, timeout=60).stdout
        j = json.loads(out or "{}")
    except Exception:
        return {}
    streams = j.get("streams", [])
    v = next((s for s in streams if s.get("codec_type") == "video"), {})
    dur = j.get("format", {}).get("duration")
    return {"duration_s": float(dur) if dur not in (None, "N/A") else None,
            "has_audio": any(s.get("codec_type") == "audio" for s in streams),
            "width": v.get("width"), "height": v.get("height")}


def playback_window(ctx, scope_id: str, ad_id: str) -> Optional[dict]:
    """Played window of this ad in this scope from video_segment_metrics reported by as_of.

    Returns {"start_ms", "end_ms", "segment_ids", "delivery_ids"} or None when no segment rows are visible.
    """
    as_of = ctx.req["as_of"]
    cand = next((c for c in ctx.candidates if c.scope_id == scope_id and c.ad_id == ad_id), None)
    if cand is None:
        return None
    segs, dels = [], []
    for d in cand.deliveries:
        rows = [s for s in data.segments_by_delivery().get(d["delivery_id"], []) if s["reported_on"] <= as_of]
        if rows:
            dels.append(d["delivery_id"])
            segs += rows
    if not segs:
        return None
    segs.sort(key=lambda s: (s["segment_start_ms"], s["segment_report_id"]))
    return {"start_ms": min(s["segment_start_ms"] for s in segs), "end_ms": max(s["segment_end_ms"] for s in segs),
            "segment_ids": [s["segment_report_id"] for s in segs], "delivery_ids": dels}


def ts(ms: float) -> str:
    """00:31.7 style timestamp (tenths shown only when non-zero)."""
    tenths = int(round(ms / 100.0))
    m, rem = divmod(tenths, 600)
    s, t = divmod(rem, 10)
    return f"{m:02d}:{s:02d}" + (f".{t}" if t else "")


def frame_times(start_ms: int, end_ms: int, fps: float = None, max_frames: int = None) -> list[int]:
    """Timestamps (ms) to sample inside [start, end): the first frame, one at +0.5s (opening-second conditions),
    then about `fps` per second, evenly thinned to `max_frames` while keeping the first two and the last."""
    fps = fps or FRAMES_PER_SEC
    max_frames = max_frames or MAX_FRAMES
    end = max(start_ms + 1, end_ms - 100)  # stay inside the last decoded frame
    step = int(round(1000.0 / fps))
    ts_ = {start_ms, min(start_ms + 500, end)}
    t = start_ms + step
    while t < end:
        ts_.add(t)
        t += step
    ts_.add(end)
    out = sorted(ts_)
    if len(out) > max_frames:
        head, rest = out[:2], out[2:]
        k = max_frames - 2
        idx = sorted({round(i * (len(rest) - 1) / max(k - 1, 1)) for i in range(k)})
        out = head + [rest[i] for i in idx]
    return out


def _stem(rel: str) -> str:
    h = hashlib.sha1(rel.encode()).hexdigest()[:8]
    return f"{os.path.splitext(os.path.basename(rel))[0][:60]}_{h}"


def _run_ffmpeg(args: list[str]) -> bool:
    try:
        r = subprocess.run([FFMPEG, "-v", "error", "-y"] + args, capture_output=True, timeout=120)
        return r.returncode == 0
    except Exception:
        return False


def video_frame(rel: str, t_ms: int, width: int = None) -> Optional[str]:
    """Extract (and cache) one JPEG frame at t_ms, scaled to `width`. Returns its path or None."""
    width = width or IMAGE_WIDTH
    out = os.path.join(FRAME_DIR, _stem(rel), f"w{width}_t{t_ms:07d}.jpg")
    if os.path.exists(out):
        return out
    os.makedirs(os.path.dirname(out), exist_ok=True)
    ok = _run_ffmpeg(["-ss", f"{t_ms / 1000.0:.3f}", "-i", _abs(rel), "-frames:v", "1",
                      "-vf", f"scale='min({width},iw)':-2", "-q:v", "4", out])
    return out if ok and os.path.exists(out) else None


def still_image(rel: str, width: int = None, top_pct: Optional[float] = None) -> Optional[str]:
    """Downscaled (optionally top-cropped) copy of an image, cached. Returns its path or None."""
    width = width or IMAGE_WIDTH
    tag = f"w{width}" + (f"_top{int(round(top_pct))}" if top_pct else "")
    out = os.path.join(FRAME_DIR, _stem(rel), tag + ".jpg")
    if os.path.exists(out):
        return out
    src = _abs(rel)
    if not os.path.exists(src):
        return None
    os.makedirs(os.path.dirname(out), exist_ok=True)
    vf = (f"crop=iw:trunc(ih*{top_pct / 100.0:.4f}/2)*2:0:0," if top_pct else "") + f"scale='min({width},iw)':-2"
    ok = _run_ffmpeg(["-i", src, "-vf", vf, "-q:v", "4", out])
    return out if ok and os.path.exists(out) else None


def image_dims(path: str) -> tuple:
    p = probe_abs(path)
    return p.get("width") or IMAGE_WIDTH, p.get("height") or IMAGE_WIDTH


@lru_cache(maxsize=None)
def probe_abs(path: str) -> dict:
    try:
        out = subprocess.run([FFPROBE, "-v", "error", "-show_entries", "stream=width,height", "-of", "json", path],
                             capture_output=True, text=True, timeout=30).stdout
        s = (json.loads(out or "{}").get("streams") or [{}])[0]
        return {"width": s.get("width"), "height": s.get("height")}
    except Exception:
        return {}


def image_tokens(path: str) -> int:
    """Anthropic vision estimate: width*height/750 tokens."""
    w, h = image_dims(path)
    return int(w * h / 750) + 1


# ------------------------------------------------------------------ checks

def condition_text(reason: str) -> str:
    """Strip boilerplate that carries no creative condition."""
    t = reason.replace(CROSS_CHECK, "").strip()
    t = re.sub(r"^(Signed trafficking handoff for both trial variants in this placement\.|"
               r"Preliminary slot spec superseded by the signed handoff\.)\s*", "", t)
    return t.strip()


def crop_top_pct(cond: str) -> Optional[float]:
    m = re.search(r"top (\d+(?:\.\d+)?)% of its height", cond)
    return float(m.group(1)) if m else None


@dataclass
class Check:
    case_id: str
    scope_id: str
    ad_id: str
    kind: str                     # placement_requirement | ad_limit
    source_id: str                # limit_id, or ad_id for a request-level placement requirement
    condition: str                # condition text sent to the model
    copy: str
    cta: str
    media: list = field(default_factory=list)      # relative paths, served order
    window: Optional[dict] = None                   # playback window (videos with segment rows)
    limit_signed: Optional[bool] = None             # False when the effective limit is a superseded/preliminary row

    def key(self) -> tuple:
        return (self.scope_id, self.ad_id)

    def to_json(self) -> dict:
        d = {k: getattr(self, k) for k in ("case_id", "scope_id", "ad_id", "kind", "source_id", "condition",
                                            "copy", "cta", "media", "window", "limit_signed")}
        d["media_info"] = [dict(path=p, **probe(p)) for p in self.media]
        return d


def enumerate_checks(ctx, rr) -> list[Check]:
    """All creative checks for a case: candidates with confirmed outcomes in eligible scopes."""
    from . import planner as P

    ads = data.ad_by_id()
    elig = {s["scope_id"] for s in ctx.eligible_scopes}
    out: list[Check] = []
    for c in ctx.candidates:
        if c.scope_id not in elig or c.outcome_status != "confirmed":
            continue
        lim = P._limit_for(ctx, c.scope_id, c.ad_id)
        if lim is not None and lim["max_spend_usd"] is not None and float(lim["max_spend_usd"]) <= 0:
            continue  # zero limit: excluded regardless of the creative
        ad = ads.get(c.ad_id, {})
        media = media_paths(ad)
        win = playback_window(ctx, c.scope_id, c.ad_id) if any(is_video(p) for p in media) else None
        base = dict(case_id=ctx.req["case_id"], scope_id=c.scope_id, ad_id=c.ad_id, copy=ad.get("ad_copy") or "",
                    cta=ad.get("cta") or "", media=media, window=win)
        if rr.placement_requirement:
            out.append(Check(kind="placement_requirement", source_id=c.ad_id,
                             condition=f"Placement approval requires the shipped creative to use "
                                       f"{rr.placement_requirement}.", **base))
        if lim is not None and R.has_creative_condition(lim["reason"]):
            out.append(Check(kind="ad_limit", source_id=lim["limit_id"], condition=condition_text(lim["reason"]),
                             limit_signed=not R.is_superseded(lim["reason"]), **base))
    return out


# ------------------------------------------------------------------ prompt

SYSTEM = (
    "You are a strict ad-trafficking reviewer. You decide whether one ad's creative package, exactly as it was "
    "served, satisfies one written placement condition. The package is the body copy, the CTA button and the "
    "attached media (image, gallery in served order, or video). Rules:\n"
    "- Judge the literal condition. Every element it requires must be present; anything it excludes must be absent.\n"
    "- Visual requirements (\"show\", \"visible\", \"in the artwork\", \"on screen\", \"in the image\") must be met "
    "by what is visible in the media, not by a claim in the copy. Copy requirements are met by the copy/CTA.\n"
    "- For video, only the frames provided from the played window count. Footage outside that window did not play "
    "in this placement and cannot satisfy the condition. Each frame is labelled with its timestamp in the "
    "original video.\n"
    "- A unit with no attached media is text-only. A condition that requires a caption-only/text-only unit fails "
    "if any image or video is attached; a condition that requires something visible in artwork fails for a "
    "text-only unit.\n"
    "- If a crop is the only cleared render, judge the cropped render.\n"
    "- Duration limits (e.g. a maximum N-second slot) apply to the length of the played window.\n"
    "- A \"silent\" or mute-autoplay cut means the message must work with the sound off (on-screen text and "
    "graphics); the mere presence of an audio track does not fail it.\n"
    "- Answer \"uncertain\" only when the frames/images genuinely cannot settle it (e.g. text too small to read).\n"
    "- In `reference`, cite the decisive evidence: a timestamp range like 00:00.4–00:04.4 for video, "
    "\"image N: <detail>\" for images, or the exact line of copy in quotes.\n"
    "- In `proposed_change`, give one short instruction for this placement: what to keep (if it satisfies) or "
    "what must change / not be shipped (if it does not).")

SCHEMA = {
    "type": "object",
    "properties": {
        "satisfies": {"type": "string", "enum": ["yes", "no", "uncertain"]},
        "reference": {"type": "string"},
        "evidence": {"type": "string"},
        "element": {"type": "string"},
        "proposed_change": {"type": "string"},
    },
    "required": ["satisfies", "reference", "evidence", "element", "proposed_change"],
    "additionalProperties": False,
}


def _img_block(path: str) -> dict:
    with open(path, "rb") as f:
        b64 = base64.standard_b64encode(f.read()).decode()
    return {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": b64}}


def media_plan(chk: Check) -> list[tuple]:
    """[(label, frame_path_or_None)] describing exactly what is sent to the model, in order."""
    items: list[tuple] = []
    top = crop_top_pct(chk.condition)
    n_img = sum(1 for p in chk.media if not is_video(p))
    shown = [p for p in chk.media if is_video(p)] + [p for p in chk.media if not is_video(p)][:MAX_GALLERY_IMAGES]
    for i, rel in enumerate([p for p in chk.media if p in shown], 1):
        if is_video(rel):
            info = probe(rel)
            dur_ms = int((info.get("duration_s") or 0) * 1000)
            if chk.window:
                s, e = chk.window["start_ms"], min(chk.window["end_ms"], dur_ms or chk.window["end_ms"])
            else:
                s, e = 0, dur_ms
            for t in frame_times(s, e):
                items.append((f"Video frame at {ts(t)}", video_frame(rel, t)))
        else:
            if top:  # only the cleared crop will run, so only the crop is judged
                items.append((f"Cleared render (the only version that will run): top {top:g}% of the image's "
                              f"height", still_image(rel, top_pct=top)))
                continue
            lab = (f"Image {i} of {n_img} in served gallery order" if n_img > 1 else "Attached image (full render)")
            items.append((lab, still_image(rel)))
    return items


def build_content(chk: Check) -> list:
    lines = [f"PLACEMENT CONDITION ({chk.source_id}):\n{chk.condition}", "",
             f"AD {chk.ad_id}", f"Body copy: {json.dumps(chk.copy, ensure_ascii=False)}",
             f"CTA button: {json.dumps(chk.cta, ensure_ascii=False)}"]
    if not chk.media:
        lines.append("Attached media: NONE (text-only unit; nothing visual was served).")
    for rel in chk.media:
        if is_video(rel):
            info = probe(rel)
            dur = info.get("duration_s")
            lines.append(f"Attached video: {os.path.basename(rel)}; duration {ts((dur or 0) * 1000)}; "
                         f"audio stream in file: {'yes' if info.get('has_audio') else 'no'}.")
            if chk.window:
                w = chk.window
                lines.append(f"Played window in this placement (video_segment_metrics "
                             f"{', '.join(w['segment_ids'])}): {ts(w['start_ms'])}–{ts(w['end_ms'])} "
                             f"({(w['end_ms'] - w['start_ms']) / 1000:.1f}s). Only this window played.")
            else:
                lines.append("No segment report for this delivery: frames are sampled across the whole video.")
    n_img = sum(1 for p in chk.media if not is_video(p))
    if n_img:
        lines.append(f"Attached image(s): {n_img}" + (" (swipe gallery, served order)" if n_img > 1 else ""))
    if chk.kind == "placement_requirement":
        lines += ["", "This requirement names a creative concept that one of the client's existing ads embodies. "
                  "Answer yes if this ad is that creative: its message, wording and visual subject match the "
                  "named concept. Answer no if it is a different creative concept. Do not demand elements the "
                  "name does not state."]
    lines += ["", "Frames/images follow, each preceded by its label. Decide whether the package satisfies the "
              "condition."]
    content: list = [{"type": "text", "text": "\n".join(lines)}]
    for label, path in media_plan(chk):
        if path is None:
            content.append({"type": "text", "text": f"{label}: (could not be extracted)"})
            continue
        content.append({"type": "text", "text": label + ":"})
        content.append(_img_block(path))
    return content


# ------------------------------------------------------------------ inspector

def _is_credential_error(e: BaseException) -> bool:
    name = type(e).__name__
    msg = str(e).lower()
    return (isinstance(e, ImportError) or name in ("AuthenticationError", "PermissionDeniedError")
            or "api_key" in msg or "auth" in msg or "credential" in msg)


def _combine(prev: Optional[tuple], new: tuple) -> tuple:
    """Several conditions on one scope x ad: any False wins, then None (uncertain), else True."""
    if prev is None:
        return new
    for v in (False, None):
        if prev[0] is v:
            return prev
        if new[0] is v:
            return new
    return prev


class CreativeInspector:
    """verdicts(ctx, rr, trace) -> (creative_ok, creative_notes), per PLAN.md 1c."""

    def __init__(self, model: Optional[str] = None):
        self.model = model or CREATIVE_MODEL
        self.disabled = False
        self.failures = 0
        self._warned = False

    def _warn(self, msg: str):
        if not self._warned:
            print(f"[warn] creative inspector: {msg}", file=sys.stderr)
            self._warned = True

    def judge(self, chk: Check) -> dict:
        from . import llm

        kw = {"max_tokens": 1200, "effort": "medium", "tag": f"creative:{chk.case_id}:{chk.ad_id}:{chk.source_id}"}
        if self.model:
            kw["model"] = self.model
        return llm.call_json(SYSTEM, build_content(chk), SCHEMA, **kw)

    def verdicts(self, ctx, rr, trace=None) -> tuple:
        if self.disabled:
            return {}, {}
        checks = enumerate_checks(ctx, rr)
        if not checks:
            return {}, {}
        results = []
        for chk in checks:
            try:
                res = self.judge(chk)
                self.failures = 0
            except Exception as e:  # never crash the run
                if _is_credential_error(e):
                    self.disabled = True
                    self._warn(f"no usable model credentials ({type(e).__name__}); creative conditions not checked")
                    return {}, {}
                self.failures += 1
                print(f"[warn] creative check {chk.case_id}/{chk.ad_id}/{chk.source_id} failed: "
                      f"{type(e).__name__}: {e}", file=sys.stderr)
                if self.failures >= 5:
                    self.disabled = True
                    self._warn("too many consecutive failures; disabling creative inspection")
                    return {}, {}
                res = None
            results.append((chk, res))
            if trace is not None:
                trace.log("inspect_creative",
                          {"scope_id": chk.scope_id, "ad_id": chk.ad_id, "source_id": chk.source_id,
                           "condition": chk.condition, "media": chk.media,
                           "window": [chk.window["start_ms"], chk.window["end_ms"]] if chk.window else None},
                          res)
        return self.assemble(results)

    @staticmethod
    def assemble(results: list) -> tuple:
        """Combine per-check model answers into the planner/composer contract."""
        ok_map: dict = {}
        notes: dict = {}
        for chk, res in results:
            if not res:
                continue
            sat = {"yes": True, "no": False}.get(res.get("satisfies"))
            why = (f"creative condition ({chk.source_id}) not met: {res.get('evidence', '').strip()}" if sat is False
                   else res.get("evidence", "").strip())
            ok_map[chk.key()] = _combine(ok_map.get(chk.key()), (sat, why, chk.source_id))
            n = notes.setdefault(chk.key(), {"recommendations": [], "refs": []})
            n["recommendations"].append({
                "ad_variant_id": chk.ad_id,
                "element": res.get("element") or "creative",
                "proposed_change": res.get("proposed_change", "").strip(),
                "reference": res.get("reference", "").strip(),
                "reason": (("Meets" if sat else "Does not meet" if sat is False else "Cannot confirm") +
                           f" the placement condition: {res.get('evidence', '').strip()}"),
                "source_id": chk.source_id,
            })
            n["refs"].append({"source_id": chk.source_id,
                              "detail": f"Placement condition checked for {chk.ad_id} in {chk.scope_id}: "
                                        f"{chk.condition[:200]}"})
            n["refs"].append({"source_id": chk.ad_id,
                              "detail": f"Creative as served ({res.get('reference', '').strip()}): "
                                        f"{res.get('evidence', '').strip()}"})
            if chk.window:
                w = chk.window
                for sid in (w["segment_ids"][0], w["segment_ids"][-1]):
                    n["refs"].append({"source_id": sid,
                                      "detail": f"Played window of {chk.ad_id} in {chk.scope_id}: "
                                                f"{ts(w['start_ms'])}–{ts(w['end_ms'])} "
                                                f"({', '.join(w['delivery_ids'])})."})
        return ok_map, notes
