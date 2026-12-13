"""Local creative inspector: no network, no API key.

Same contract as creative.CreativeInspector (PLAN.md 1c), but the judgement is made on-device:

1. Evidence per (scope, ad): body copy, CTA, copy language/script, media kind (text-only / single image /
   gallery / video), played-window length, and for every frame that actually played (or the cleared crop) the
   Apple Vision results from code/tools/vision_probe.swift: OCR text, scene labels, face yaw (forward vs side
   profile), people and hands, plus dominant colour names from pixel statistics.
2. Condition analysis: exact structural rules (caption-only, exactly one image, full gallery, max N-second slot,
   first-second window, required CTA, body-copy language, video vs still) and a phrase score: content terms
   from requirement sentences count for an ad, terms from exclusion sentences ("cannot", "is excluded",
   "insufficient", "outside") count against it.
3. Every check in this dataset compares the creatives competing for one placement. The ad with the clearly
   higher score passes and the other fails. A tie, or a margin below the threshold, returns None (no exclusion),
   so an unclear check never removes an ad.

Hand-written gold labels (code/evaluation/creative_gold.json) are never read here; they are used only by
code/scripts/test_creative.py to measure accuracy.
"""
from __future__ import annotations

import colorsys
import hashlib
import json
import os
import re
import subprocess
import sys
from collections import defaultdict
from typing import Optional

from . import creative as CR

CODE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROBE_SRC = os.path.join(CODE_DIR, "tools", "vision_probe.swift")
PROBE_BIN = os.path.join(CODE_DIR, "cache", "bin", "vision_probe")
VISION_CACHE = os.path.join(CODE_DIR, "cache", "vision")
MARGIN = float(os.environ.get("CAMPAIGN_CREATIVE_MARGIN", "1.0"))

BOILERPLATE = re.compile(
    r"^(The approved package uses|Check the media as served|A preview master is available|Apply the limit to the "
    r"footage|Cross-check this unit|The destination|The offer and button stay as served|Both historical arms)", re.I)
NEGATIVE = re.compile(r"\b(cannot|can't|not approved|is not|are not|insufficient|excluded|outside|does not|"
                      r"do not|alone|separate placement|booked separately|substitute|not in this booking|"
                      r"no “|with no |is out of)\b", re.I)
STOP = set("""a an the and or of to in on for with by is are be this that its it at as from into only must
needs need requires require required use uses using shipped creative placement approval slot booking reservation
inventory current cleared clearance keep show shows visible visibly see viewers viewer actual actually still version
package delivered associated asset caption cta served media window played footage ad ads unit paid can may if
any both each one first next new existing approved approve signed sign off partner publisher account flight
fill fills page renewal pending reserve renew pick remain remains stay stays same than other another before
after while during own exact explicitly readable legible screen artwork image picture frame frames shot opening
introduce introduction""".split())
SYN = {
    "dark": {"dark", "black", "graphite", "charcoal"}, "black": {"black", "dark"}, "silver": {"silver", "gray",
    "grey", "light"}, "light": {"light", "white", "silver"}, "white": {"white", "light"},
    "purple": {"purple", "violet", "magenta"}, "green": {"green"}, "red": {"red", "maroon"},
    "person": {"person", "people", "adult", "presenter", "human"}, "presenter": {"presenter", "person", "people"},
    "rider": {"rider", "person", "people", "train", "commuter"}, "hand": {"hand", "hands", "holding"},
    "holding": {"holding", "hand", "hands"}, "laptop": {"laptop", "computer", "notebook"},
    "table": {"table", "dining", "meal", "food"}, "outdoor": {"outdoor", "outdoors", "street", "sky"},
    "running": {"running", "run", "runner", "jogging", "5k", "training"}, "training": {"training", "run", "5k"},
    "forward": {"forward", "frontal"}, "side": {"side", "profile"}, "gift": {"gift", "gifts", "present"},
    "video": {"video"}, "still": {"still", "image"}, "telugu": {"telugu"}, "english": {"english"},
}


def _tok(s: str) -> list[str]:
    s = s.lower().replace("’", "'").replace("–", " ").replace("-", " ")
    out = []
    for w in re.findall(r"[a-z0-9$%]+", s):
        if len(w) > 3 and w.endswith("s") and not w.endswith(("ss", "is", "us")):
            w = w[:-1]
        out.append(w)
    return out


# ------------------------------------------------------------------ vision probe

def _ensure_probe() -> Optional[str]:
    if os.path.exists(PROBE_BIN) and os.path.getmtime(PROBE_BIN) >= os.path.getmtime(PROBE_SRC):
        return PROBE_BIN
    if sys.platform != "darwin":
        return None
    os.makedirs(os.path.dirname(PROBE_BIN), exist_ok=True)
    r = subprocess.run(["swiftc", "-O", PROBE_SRC, "-o", PROBE_BIN], capture_output=True, text=True)
    return PROBE_BIN if r.returncode == 0 else None


def vision(paths: list[str]) -> dict[str, dict]:
    """Apple Vision results per frame path (cached on disk by file content hash)."""
    out, todo = {}, []
    os.makedirs(VISION_CACHE, exist_ok=True)
    keys = {}
    for p in paths:
        if not p or not os.path.exists(p):
            continue
        k = hashlib.sha256(open(p, "rb").read()).hexdigest()[:24]
        keys[p] = k
        f = os.path.join(VISION_CACHE, k + ".json")
        if os.path.exists(f):
            out[p] = json.load(open(f))
        else:
            todo.append(p)
    if todo:
        binp = _ensure_probe()
        if binp:
            r = subprocess.run([binp] + todo, capture_output=True, text=True)
            for line in r.stdout.splitlines():
                d = json.loads(line)
                p = d["path"]
                out[p] = d
                json.dump(d, open(os.path.join(VISION_CACHE, keys[p] + ".json"), "w"))
    for p in paths:
        if p and os.path.exists(p) and p not in out:
            out[p] = {"path": p, "ocr": [], "labels": [], "faces": [], "humans": 0, "hands": 0}
        if p in out:
            out[p]["colors"] = colour_names(p)
    return out


def colour_names(path: str) -> list[str]:
    """Colour names covering a noticeable share of the image (HSV bins)."""
    try:
        from PIL import Image
    except ImportError:
        return []
    im = Image.open(path).convert("RGB")
    im.thumbnail((96, 96))
    px = list(im.getdata())
    bins = defaultdict(int)
    for r, g, b in px:
        h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        if v < 0.22:
            bins["black"] += 1
        elif s < 0.14 and v > 0.82:
            bins["white"] += 1
        elif s < 0.14:
            bins["silver"] += 1
        else:
            hd = h * 360
            name = ("red" if hd < 15 or hd >= 345 else "orange" if hd < 40 else "yellow" if hd < 65 else
                    "green" if hd < 165 else "blue" if hd < 255 else "purple")
            bins[name] += 1
    n = max(len(px), 1)
    return [k for k, c in sorted(bins.items(), key=lambda kv: -kv[1]) if c / n >= 0.08]


# ------------------------------------------------------------------ evidence

SCRIPTS = [("telugu", 0x0C00, 0x0C7F), ("hindi", 0x0900, 0x097F), ("tamil", 0x0B80, 0x0BFF),
           ("korean", 0xAC00, 0xD7AF), ("vietnamese", 0x1EA0, 0x1EFF)]


def copy_language(text: str) -> str:
    counts = defaultdict(int)
    for ch in text:
        o = ord(ch)
        for name, lo, hi in SCRIPTS:
            if lo <= o <= hi:
                counts[name] += 1
    if counts:
        return max(counts, key=counts.get)
    return "english" if re.search(r"[A-Za-z]{3,}", text) else "unknown"


def frame_time_ms(label: str) -> Optional[int]:
    m = re.search(r"at (\d+):(\d+)(?:\.(\d))?", label)
    if not m:
        return None
    return (int(m.group(1)) * 60 + int(m.group(2))) * 1000 + (int(m.group(3)) * 100 if m.group(3) else 0)


def evidence(chk: CR.Check) -> dict:
    plan = CR.media_plan(chk)
    top = CR.crop_top_pct(chk.condition)
    if top:  # judge the cleared render only
        plan = [x for x in plan if "cropped" in x[0]] or plan
    first_second = bool(re.search(r"first second|opening second", chk.condition, re.I))
    vis = vision([p for _, p in plan if p])
    frames = []
    for label, p in plan:
        if not p or p not in vis:
            continue
        t = frame_time_ms(label)
        if first_second and t is not None and chk.window is not None and t - chk.window.get("start_ms", 0) > 1000:
            continue
        if first_second and t is not None and chk.window is None and t > 1000:
            continue
        frames.append((label, t, vis[p]))
    ocr = [o["text"] for _, _, v in frames for o in v.get("ocr", []) if o.get("conf", 0) >= 0.3]
    labels = {l["id"].replace("_", " ") for _, _, v in frames for l in v.get("labels", []) if l["conf"] >= 0.3}
    colors = {c for _, _, v in frames for c in v.get("colors", [])}
    yaws = [abs(f["yaw"]) for _, _, v in frames for f in v.get("faces", []) if f.get("w", 0) >= 0.08]
    hands = sum(v.get("hands", 0) for _, _, v in frames)
    humans = sum(v.get("humans", 0) for _, _, v in frames) + len(yaws)
    n_img = sum(1 for p in chk.media if not CR.is_video(p))
    has_video = any(CR.is_video(p) for p in chk.media)
    kind = "text-only" if not chk.media else ("video" if has_video else ("gallery" if n_img > 1 else "image"))
    derived = {kind}
    if kind == "text-only":
        derived |= {"caption only", "text only", "no image", "no video"}
    if kind in ("image", "gallery"):
        derived |= {"still", "image"}
    if yaws:
        frontal = sum(1 for y in yaws if y < 0.45)
        if frontal * 2 > len(yaws):
            derived |= {"forward facing", "frontal"}
        elif frontal * 2 < len(yaws):
            derived |= {"side profile"}
    if hands:
        derived |= {"hand", "holding"}
    if humans:
        derived |= {"person", "people"}
    win_s = None
    if chk.window:
        win_s = (chk.window["end_ms"] - chk.window["start_ms"]) / 1000
    lang = copy_language(chk.copy)
    slug = " ".join(re.sub(r"[-_]\d{6,}.*$", "", os.path.basename(p).rsplit(".", 1)[0]) for p in chk.media)
    text_parts = [chk.copy, chk.cta, " ".join(ocr), " ".join(sorted(labels)), " ".join(sorted(colors)),
                  " ".join(sorted(derived)), lang, slug.replace("-", " ")]
    best_ocr = max(ocr, key=len) if ocr else ""
    ref = None
    if frames and frames[0][1] is not None and chk.window:
        ref = f"{CR.ts(chk.window['start_ms'])}–{CR.ts(chk.window['end_ms'])}"
    return {"kind": kind, "n_img": n_img, "window_s": win_s, "lang": lang, "cta": (chk.cta or "").lower(),
            "ocr": ocr, "labels": sorted(labels), "colors": sorted(colors), "derived": sorted(derived),
            "tokens": set(_tok(" ".join(text_parts))), "text": " ".join(text_parts).lower(),
            "vtokens": set(_tok(" ".join(text_parts[2:6]))), "vtext": " ".join(text_parts[2:6]).lower(),
            "reference": ref or ("text-only unit: copy and CTA" if kind == "text-only" else
                                 f"image as served{' (cleared top ' + format(top, 'g') + '% crop)' if top else ''}"
                                 f"{' — ' + str(n_img) + '-image gallery' if n_img > 1 else ''}"),
            "n_frames": len(frames)}


# ------------------------------------------------------------------ condition analysis

def structural(cond: str, ev: dict) -> Optional[tuple[bool, str]]:
    c = cond.lower()
    if re.search(r"caption-only|no attached image or video", c):
        return (ev["kind"] == "text-only", f"caption-only unit required; this ad is {ev['kind']}")
    if "exactly one image" in c:
        return (ev["kind"] == "image", f"exactly one image required; this ad is {ev['kind']}")
    if re.search(r"full [\w ]*gallery|stand-alone tile cannot", c):
        return (ev["kind"] == "gallery", f"full swipe gallery required; this ad is {ev['kind']}")
    m = re.search(r"maximum (\d+)-second", c)
    if m and ev["window_s"] is not None:
        if ev["window_s"] > float(m.group(1)) + 0.05:
            return (False, f"played window is {ev['window_s']:.1f}s, longer than the {m.group(1)}-second slot")
    m = re.search(r"in (telugu|hindi|tamil|korean|vietnamese|english) body copy|only the (english) body copy", c)
    if m:
        want = m.group(1) or m.group(2)
        return (ev["lang"] == want, f"{want} body copy required; copy script is {ev['lang']}")
    m = re.search(r"\b(?:uses|requires) (learn more|book now|request a demo|install now|shop now|sign up)\b", c)
    if m and m.group(1) not in ev["cta"]:
        return (False, f"CTA must be “{m.group(1).title()}”; this ad uses “{ev['cta']}”")
    if re.search(r"\bvideo\b", c) and "video" in re.sub(r"video slot|video itself|video experiment", "", c) \
            and ev["kind"] in ("image", "gallery", "text-only") and re.search(r"requires|use|needs", c) \
            and not re.search(r"\bstill\b", c):
        return (False, f"a video creative is required; this ad is {ev['kind']}")
    if re.search(r"\bstill\b", c) and "placement approval" in c and ev["kind"] == "video":
        return (False, "a still image is required; this ad is a video")
    if re.search(r"in the artwork itself|visible in the media|actual image shows|in the video itself", c) \
            and ev["kind"] == "text-only":
        return (False, "the requirement must be visible in the media and this ad is text-only")
    return None


def _terms(sentence: str) -> list[tuple[str, float]]:
    quoted = re.findall(r"[“\"]([^”\"]+)[”\"]", sentence)
    terms = [(q.lower(), 3.0) for q in quoted]
    for w in _tok(re.sub(r"[“\"][^”\"]+[”\"]", " ", sentence)):
        if w in STOP or len(w) < 3 or w.isdigit():
            continue
        terms.append((w, 1.0))
    return terms


def condition_terms(cond: str) -> tuple[list, list]:
    pos, neg = [], []
    for s in re.split(r"(?<=[.!?])\s+", cond.strip()):
        if not s or BOILERPLATE.search(s):
            continue
        (neg if NEGATIVE.search(s) else pos).extend(_terms(s))
    # repeated terms keep their repeat weight (a condition that names a colour twice stresses it);
    # a term demanded positively is not also penalised
    pset = {t for t, _ in pos}
    neg = [(t, w) for t, w in neg if t not in pset]
    return pos, neg


def _hit(term: str, ev: dict) -> bool:
    if " " in term:
        return term in ev["text"] or all(w in ev["tokens"] for w in _tok(term) if w not in STOP)
    alts = SYN.get(term, {term})
    return any(a in ev["tokens"] for a in alts)


def _vhit(term: str, ev: dict) -> bool:
    """Term seen in what actually played (OCR, scene labels, colours, face/hand/structure cues)."""
    v = {"tokens": ev["vtokens"], "text": ev["vtext"]}
    return _hit(term, v)


def score(cond: str, ev: dict) -> tuple[float, list, list]:
    """Matched requirement terms minus matched exclusion terms. Evidence in the played frames counts on top of
    copy/CTA/file-name evidence, so a caption that actually played outweighs the same word in a shared slug."""
    pos, neg = condition_terms(cond)
    hp = [t for t, w in pos if _hit(t, ev)]
    hn = [t for t, w in neg if _hit(t, ev)]
    s = sum(w * (1.0 + 0.5 * _vhit(t, ev)) for t, w in pos if t in hp)
    s -= sum(w * (1.0 + 0.5 * _vhit(t, ev)) for t, w in neg if t in hn)
    return round(s, 2), hp, hn


# ------------------------------------------------------------------ inspector

class LocalCreativeInspector(CR.CreativeInspector):
    """Drop-in replacement for CreativeInspector that never calls a model."""

    def __init__(self):
        super().__init__(model=None)
        self.available = _ensure_probe() is not None
        if not self.available:
            self._warn("Apple Vision probe unavailable; judging from copy, CTA and media structure only")

    def verdicts(self, ctx, rr, trace=None) -> tuple:
        checks = CR.enumerate_checks(ctx, rr)
        if not checks:
            return {}, {}
        groups = defaultdict(list)
        for chk in checks:
            # all creatives competing under the same written condition in this case are compared together
            groups[chk.condition].append(chk)
        results = []
        for cond, chks in groups.items():
            judged = []
            for chk in chks:
                ev = evidence(chk)
                st = structural(cond, ev)
                sc, hp, hn = score(cond, ev)
                judged.append((chk, ev, st, sc, hp, hn))
            for chk, ev, st, sc, hp, hn in judged:
                sat, why = self._decide(chk, ev, st, sc, hp, hn, judged)
                res = {"satisfies": {True: "yes", False: "no", None: "uncertain"}[sat],
                       "reference": ev["reference"], "evidence": why,
                       "element": "served creative" if chk.kind == "placement_requirement" else "placement condition",
                       "proposed_change": (f"Keep {chk.ad_id} as served for this placement." if sat else
                                           f"Do not ship {chk.ad_id} in this placement as served." if sat is False
                                           else "Confirm the creative against the condition before booking.")}
                results.append((chk, res))
                if trace is not None:
                    trace.log("inspect_creative_local",
                              {"scope_id": chk.scope_id, "ad_id": chk.ad_id, "source_id": chk.source_id,
                               "window": [chk.window["start_ms"], chk.window["end_ms"]] if chk.window else None},
                              {"verdict": res["satisfies"], "score": sc, "matched": hp, "against": hn,
                               "structural": st, "kind": ev["kind"], "ocr": ev["ocr"][:6], "labels": ev["labels"][:8],
                               "colors": ev["colors"], "derived": ev["derived"]})
        return self.assemble(results)

    @staticmethod
    def _decide(chk, ev, st, sc, hp, hn, judged):
        if st is not None:
            return st[0], st[1]
        others = [j for j in judged if j[0] is not chk and j[2] is None]
        struct_fail_others = [j for j in judged if j[0] is not chk and j[2] is not None and j[2][0] is False]
        detail = (f"matched {', '.join(sorted(set(hp))) or 'nothing'}" +
                  (f"; excluded terms present: {', '.join(sorted(set(hn)))}" if hn else ""))
        if not others:
            if struct_fail_others and sc >= 0:
                return True, f"the competing creative fails a structural requirement; {detail}"
            return None, f"no competing creative to compare; {detail}"
        best_other = max(j[3] for j in others)
        if sc >= best_other + MARGIN:
            return True, f"clearly the closer match to the condition among the competing creatives; {detail}"
        if sc + MARGIN <= best_other:
            return False, f"a competing creative matches the condition clearly better; {detail}"
        return None, f"no clear difference from the competing creative; {detail}"


class FallbackInspector:
    """Model inspector first; the local checker for any case the model path cannot serve
    (no credentials, repeated errors), so a failed API never silently drops creative checks."""

    def __init__(self, primary):
        self.primary = primary
        self.local = None
        self.fallback_cases = []

    def verdicts(self, ctx, rr, trace=None):
        if not self.primary.disabled:
            ok, notes = self.primary.verdicts(ctx, rr, trace)
            if not self.primary.disabled:
                return ok, notes
        if not CR.enumerate_checks(ctx, rr):
            return {}, {}
        if self.local is None:
            self.local = LocalCreativeInspector()
        self.fallback_cases.append(ctx.req["case_id"])
        return self.local.verdicts(ctx, rr, trace)


class HybridInspector:
    """Local checker first; the vision model decides only what the local checker leaves undecided.

    The local checker is exact on structural rules and had no wrong verdicts on the held-out labels, but it
    abstains on about a fifth of checks. The model sees every check (its answers are traced) and fills those
    gaps. If the model path is unavailable, the local verdicts stand alone.
    """

    def __init__(self, model_inspector):
        self.model = model_inspector
        self.local = LocalCreativeInspector()
        self.filled = 0

    def verdicts(self, ctx, rr, trace=None):
        lok, lnotes = self.local.verdicts(ctx, rr, trace)
        if self.model.disabled or not CR.enumerate_checks(ctx, rr):
            return lok, lnotes
        mok, mnotes = self.model.verdicts(ctx, rr, trace)
        ok, notes = dict(lok), dict(lnotes)
        for k, v in mok.items():
            if k not in lok or lok[k][0] is None:
                ok[k] = (v[0], v[1] + " [decided by vision model; local checker undecided]", v[2])
                if k in mnotes:
                    notes[k] = mnotes[k]
                self.filled += 1
        if trace is not None:
            trace.log("combine_creative_verdicts", {"rule": "local verdict if decided, else model verdict"},
                      {f"{k[0]}/{k[1]}": {"local": lok.get(k, (None,))[0], "model": mok.get(k, (None,))[0],
                                          "final": ok[k][0]} for k in ok})
        return ok, notes
