"""Compare the deterministic planner against the worked sample plans (allocations + unallocated)."""
import csv, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from agent import data, engine, planner, rules

D = data.DATASET
reqs = data.read_requests(os.path.join(D, "sample_marketing_requests.csv"))
gold = {r["case_id"]: r for r in csv.DictReader(open(os.path.join(D, "sample_output.csv"), encoding="utf-8"))}
ok = 0
for req in reqs:
    ctx = engine.build_context(req)
    p = planner.make_plan(ctx, rules.parse(req["question"]))
    got = sorted((a.ad_id, a.scope_id, round(a.amount, 2)) for a in p.allocations)
    g = gold[req["case_id"]]
    exp = sorted((a["ad_variant_id"], a["scope"]["scope_id"], round(float(a["allocation_usd"]), 2)) for a in json.loads(g["allocations_json"]))
    match = got == exp and abs(p.unallocated - float(g["unallocated_budget_usd"])) < 0.01
    ok += match
    if not match or "-v" in sys.argv:
        print(("OK  " if match else "MISS"), req["case_id"], "got", got, p.unallocated, "| exp", exp, g["unallocated_budget_usd"])
print(f"{ok}/{len(reqs)} exact allocation matches")
