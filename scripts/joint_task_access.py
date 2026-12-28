"""Cross-classify mission tasks and access routes from the frozen 24 December 2026 catalog.
No new flight data or benchmark results are used."""
from pathlib import Path
from collections import defaultdict
import csv
base=Path(__file__).resolve().parent.parent/"data"
def read(name):
    with (base/name).open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))
resources={r["id"]:r for r in read("resource_catalog.csv")}
matrix=read("benchmark_design_matrix.csv")
labels={(True,False):"Direct coverage; not direct adaptation",
        (False,True):"Direct adaptation; not direct coverage",
        (True,True):"Both direct tasks",
        (False,False):"Neither direct code established"}
groups=defaultdict(list)
for m in matrix:
    if m["category"]=="A":
        groups[(m["coverage"]=="direct",m["adaptation"]=="direct")].append(resources[m["resource_id"]])
with (base.parent/"analysis"/"joint_task_access.csv").open("w",encoding="utf-8",newline="") as f:
    w=csv.writer(f)
    w.writerow(["direct_task_category","resource_ids","total","data_without_code","code_without_data","both","neither_route","source_keys"])
    totals=[]
    for k,label in labels.items():
        a=groups[k]
        counts=[len(a),sum(bool(x["data"]) and not x["code"] for x in a),sum(bool(x["code"]) and not x["data"] for x in a),sum(bool(x["data"]) and bool(x["code"]) for x in a),sum(not x["data"] and not x["code"] for x in a)]
        w.writerow([label,";".join(x["id"] for x in a),*counts,";".join(x["citation_keys"] for x in a)])
        totals.append(tuple(counts))
    assert totals==[(7,1,4,2,0),(3,1,1,1,0),(2,0,1,1,0),(4,3,0,1,0)],totals
    w.writerow(["Total","",*[sum(v) for v in zip(*totals)],""])
print("Joint-task and access counts validated.")
