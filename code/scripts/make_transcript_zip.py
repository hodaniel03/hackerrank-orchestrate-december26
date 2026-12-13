"""Build agent-trace.zip and chat_transcript.zip (per agent_trace_instructions.md / SUBMISSION.md).

Run from the repository root AFTER closing the Claude Code session, so its final messages are written:

    python3 code/scripts/make_transcript_zip.py ~/.claude/projects/<project>/<session-id>.jsonl \
        --redact "you@example.com" [--redact "other text"]

Stages agent-trace/claude-code/<session-id>.jsonl plus the session's subagent transcripts
(agent-trace/claude-code/<session-id>/subagents/), replaces every --redact string with [REDACTED],
refuses to continue if anything that looks like a credential remains, then builds and verifies both zips.
"""
import argparse, os, re, shutil, sys, zipfile

SECRET = re.compile(r"sk-ant-[A-Za-z0-9_-]{10,}|ANTHROPIC_API_KEY=[A-Za-z0-9_-]{8,}|BEGIN [A-Z ]*PRIVATE KEY|"
                    r"ghp_[A-Za-z0-9]{20,}|xox[bp]-[A-Za-z0-9-]{10,}|AKIA[0-9A-Z]{16}")

ap = argparse.ArgumentParser()
ap.add_argument("session_jsonl")
ap.add_argument("--redact", action="append", default=[])
args = ap.parse_args()

root = os.getcwd()
assert os.path.exists(os.path.join(root, "AGENTS.md")) and os.path.exists(os.path.join(root, "log.txt")), \
    "run from the repository root (log.txt must exist)"
src = os.path.expanduser(args.session_jsonl)
sid = os.path.basename(src)[:-len(".jsonl")]
sub_src = os.path.join(os.path.dirname(src), sid, "subagents")

stage = os.path.join(root, "agent-trace")
if os.path.exists(stage):
    shutil.rmtree(stage)
dst = os.path.join(stage, "claude-code")
os.makedirs(os.path.join(dst, sid, "subagents"))
files = [(src, os.path.join(dst, sid + ".jsonl"))]
if os.path.isdir(sub_src):
    for f in sorted(os.listdir(sub_src)):
        if f.endswith((".jsonl", ".meta.json")):
            files.append((os.path.join(sub_src, f), os.path.join(dst, sid, "subagents", f)))

counts = {}
for a, b in files:
    text = open(a, encoding="utf-8").read()
    for r in args.redact:
        counts[r] = counts.get(r, 0) + text.count(r)
        text = text.replace(r, "[REDACTED]")
    hits = SECRET.findall(text)
    if hits:
        sys.exit(f"credential-like text in {a}: {hits[:3]} - redact it and rerun")
    open(b, "w", encoding="utf-8").write(text)
print(f"staged {len(files)} files; redactions: " + ", ".join(f"{len(k)}-char string x{v}" for k, v in counts.items()))

for z in ("agent-trace.zip", "chat_transcript.zip"):
    if os.path.exists(z):
        os.remove(z)
with zipfile.ZipFile("agent-trace.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for _, b in files:
        z.write(b, os.path.relpath(b, root))
with zipfile.ZipFile("chat_transcript.zip", "w", zipfile.ZIP_DEFLATED) as z:
    z.write("log.txt")
    z.write("agent-trace.zip")
for z in ("agent-trace.zip", "chat_transcript.zip"):
    with zipfile.ZipFile(z) as zz:
        assert zz.testzip() is None
        print(z, f"{os.path.getsize(z) / 1e6:.1f} MB:", ", ".join(zz.namelist()[:6]), "..." if len(zz.namelist()) > 6 else "")
with zipfile.ZipFile("chat_transcript.zip") as zz:
    assert sorted(zz.namelist()) == ["agent-trace.zip", "log.txt"], zz.namelist()
print("ok")
