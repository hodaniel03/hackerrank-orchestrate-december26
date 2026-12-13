"""Stage code/ into submission-stage/ and build code.zip (per SUBMISSION.md).

    python3 code/scripts/package.py            # from the repository root
Excludes caches, runs, virtual environments, __pycache__ and the dataset. Includes scored traces and reports.
"""
import os, shutil, subprocess, sys, zipfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SRC = os.path.join(ROOT, "code")
STAGE = os.path.join(ROOT, "submission-stage")
SKIP_DIRS = {"cache", "runs", ".venv", "venv", "__pycache__", ".pytest_cache", ".mypy_cache", "node_modules"}
SKIP_FILES = {".DS_Store", ".env"}

if os.path.exists(STAGE):
    shutil.rmtree(STAGE)
for dirpath, dirs, files in os.walk(SRC):
    dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
    rel = os.path.relpath(dirpath, SRC)
    for f in files:
        if f in SKIP_FILES or f.endswith((".pyc", ".zip")):
            continue
        dst = os.path.join(STAGE, rel, f)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(os.path.join(dirpath, f), dst)

for need in ("README.md", "main.py", "requirements.txt", "evaluation/evaluation.md",
             "evaluation/usage_report.md", "tools/vision_probe.swift", "recorded_responses"):
    assert os.path.exists(os.path.join(STAGE, need)), f"missing {need}"
n_traces = len(os.listdir(os.path.join(STAGE, "traces")))
assert n_traces >= 500, f"only {n_traces} traces"

out = os.path.join(ROOT, "code.zip")
if os.path.exists(out):
    shutil.move(out, out + ".prev")
subprocess.run(["zip", "-qr", out, "."], cwd=STAGE, check=True)
with zipfile.ZipFile(out) as z:
    names = z.namelist()
    assert z.testzip() is None
    bad = [n for n in names if n.endswith(".zip") or "/cache/" in n or n.startswith("cache/") or ".env" in n]
    assert not bad, bad
print(f"code.zip: {len(names)} entries, {os.path.getsize(out) / 1e6:.1f} MB, {n_traces} traces")
