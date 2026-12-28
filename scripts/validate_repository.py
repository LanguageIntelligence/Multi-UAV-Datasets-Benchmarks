"""Validate catalog identifiers, bibliography alignment and analysis outputs."""
from pathlib import Path
import csv
import json
import re
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

def read(name):
    with (DATA / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

resources = read("resource_catalog.csv")
sources = read("literature_index.csv")
refs = read("manuscript_references.csv")
ids = {r["id"] for r in resources}
keys = {r["key"] for r in sources}
refmap = {r["citation_key"]: r["reference_number"] for r in refs}
assert len(resources) == len(ids) == 53
assert len(sources) == len(keys) == 87
assert len(refs) == len(refmap) == 81
assert [int(r["reference_number"]) for r in refs] == list(range(1, 82))
assert len(keys & set(refmap)) == 64
assert len(set(refmap) - keys) == 17
assert len(keys - set(refmap)) == 23
for name, keyfield in [("literature_index.csv", "key"),
                       ("method_literature_matrix.csv", "key"),
                       ("scale_evidence.csv", "source_key"),
                       ("reported_results.csv", "citation_key")]:
    for row in read(name):
        assert row["manuscript_reference_number"] == refmap.get(row[keyfield], "")
        assert row["citation_status"] == ("cited" if row[keyfield] in refmap else "catalog only")
for name in ["evidence_matrix.csv", "benchmark_design_matrix.csv"]:
    rows = read(name)
    assert len(rows) == 53 and {r["resource_id"] for r in rows} == ids
assert len(read("unique_urls.csv")) == 200
assert len(read("link_register.csv")) == 490
assert len(read("github_repository_index.csv")) == 33
assert len(read("screening_log.csv")) == 22
assert len(read("scale_evidence.csv")) == 35
assert len(read("reported_results.csv")) == 9
assert len(read("method_literature_matrix.csv")) == 60
assert Counter(r["category"] for r in resources) == {"A":16, "B":10, "C":11, "D":3, "E":13}
counts = json.loads((ROOT / "analysis/review_counts.json").read_text())
assert counts["manuscript_reference_count"] == 81 and counts["catalog_records_cited"] == 64
assert counts["reported_current"] == 8 and counts["reported_total"] == 9
assert counts["direct_planning_both_ids"] == ["A11", "A15"]
with (ROOT / "analysis/joint_task_access.csv").open(newline="") as f:
    groups = list(csv.DictReader(f))
assert [int(r["total"]) for r in groups] == [7,3,2,4,16]
bib = (DATA / "manuscript_references.bib").read_text()
assert re.findall(r"^@\w+\{([^,]+),", bib, re.M) == [r["citation_key"] for r in refs]
for name in ["figure1.pdf", "figure1.png", "figure2.pdf", "figure2.png"]:
    assert (ROOT / "analysis" / name).stat().st_size > 0
readme = (ROOT / "README.md").read_text()
for r in refs:
    n = r["reference_number"]
    key = r["citation_key"]
    assert (f"`{key}`<br>**Cited [{n}]**" in readme if key in keys else f"[{n}] `{key}`" in readme), key
for path in re.findall(r"\]\(([^):]+)\)", readme):
    if path.startswith(("data/", "analysis/", "docs/", "scripts/", "CITATION.cff")):
        assert (ROOT / path).exists(), path
print("Repository validation passed: resources, references, original links, figures and analysis counts.")
