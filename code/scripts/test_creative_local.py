"""Accuracy of the local (no-API) creative inspector against the test-only gold labels.

The gold file is read here only; the runtime inspector never sees it.
    python3 code/scripts/test_creative_local.py [-v]
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from agent import data, engine, rules, creative_local as CL

gold = json.load(open(os.path.join(os.path.dirname(__file__), "..", "evaluation", "creative_gold.json")))["checks"]
reqs = {r["case_id"]: r for r in data.read_requests(os.path.join(data.DATASET, "marketing_requests.csv"))}
insp = CL.LocalCreativeInspector()
cache = {}
right = wrong = abstain = 0
for g in gold:
    cid = g["case_id"]
    if cid not in cache:
        req = reqs[cid]
        cache[cid] = insp.verdicts(engine.build_context(req), rules.parse(req["question"]))[0]
    v = cache[cid].get((g["scope_id"], g["ad_id"]))
    got = v[0] if v else None
    if got is None:
        abstain += 1; tag = "ABSTAIN"
    elif got == g["label"]:
        right += 1; tag = "OK"
    else:
        wrong += 1; tag = "WRONG"
    if tag != "OK" or "-v" in sys.argv:
        print(f"{tag:8} {cid} {g['ad_id']} gold={g['label']} got={got} | {(v[1] if v else '')[:200]}")
n = len(gold)
print(f"\ncorrect {right}/{n}, wrong {wrong}, abstain {abstain}  (decided accuracy {right / max(right + wrong, 1):.0%})")
