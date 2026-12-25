#!/usr/bin/env python3
"""Offline consistency validation and deterministic summaries for the expanded catalog."""
from __future__ import annotations

import collections
import csv
import json
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
CATEGORY_SCOPES = {
    "A": "Coverage, planning and mission evidence",
    "B": "Cooperative perception and observation",
    "C": "Cooperative state, mapping and network evidence",
    "D": "Routing and scheduling transfer benchmarks",
    "E": "Adjacent platforms and single-aircraft resources",
}


def load(name: str) -> list[dict[str, str]]:
    with (ROOT / "data" / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def counts(values) -> dict[str, int]:
    return dict(sorted(collections.Counter(values).items()))


def main() -> None:
    resources = load("resource_catalog.csv")
    literature = load("literature_index.csv")
    links = load("link_register.csv")
    screening = load("screening_log.csv")
    results = load("reported_results.csv")
    facts = load("scale_facts.csv")
    github = load("github_repositories.csv")

    resource_ids = {x["resource_id"] for x in resources}
    lit_keys = {x["citation_key"] for x in literature}
    screening_ids = {x["screening_id"] for x in screening}

    # Structural checks
    assert len(resource_ids) == len(resources) == 53
    assert len(lit_keys) == len(literature) == 96
    assert all(x["primary_year"] in ("2024", "2025", "2026") for x in resources)
    assert all(x["category"] in CATEGORY_SCOPES for x in resources)
    assert all(x["year"] in ("2024", "2025", "2026") for x in literature)
    assert all(set(x["citation_keys"].split("; ")) <= lit_keys for x in resources if x["citation_keys"])
    assert all(x["citation_key"] in lit_keys for x in results)
    assert all(x["source_key"] in lit_keys for x in facts)
    assert all(set(x["associated_resource_ids"].split("; ")) <= resource_ids for x in literature if x["associated_resource_ids"])
    assert all(x["data_or_benchmark_url"] or x["code_url"] for x in resources)
    assert all(urlsplit(x["url"]).scheme == "https" and urlsplit(x["url"]).netloc for x in links)
    assert all(x["resource_or_paper"] in resource_ids | lit_keys | screening_ids for x in links)
    assert len({x["url"] for x in links}) == 200
    assert len(links) == 490
    assert len(screening) == 22
    assert len(results) == 8
    assert len(facts) == 35
    assert len(github) == 33
    assert len(screening_ids) == len(screening)
    cited_numbers = {
        int(x["manuscript_reference_number"])
        for x in literature
        if x["cited_in_manuscript"] == "yes"
    }
    assert cited_numbers == set(range(1, 76)), "manuscript reference numbers must be 1..75"
    catalog = [x for x in literature if x["record_group"] == "catalog"]
    contextual = [x for x in literature if x["record_group"] == "contextual"]
    assert len(catalog) == 87 and len(contextual) == 9
    assert sum(x["manuscript_status"] == "cited" for x in catalog) == 66
    assert sum(x["manuscript_status"] == "superseded" for x in catalog) == 8
    assert sum(x["manuscript_status"] == "catalog_only" for x in catalog) == 13
    assert all(x["cited_in_manuscript"] == "yes" for x in contextual)

    unique_catalog_urls = sorted({x["url"] for x in links})
    summary = {
        "cutoff": "2026-12-24",
        "manuscript_alignment": "2026-12-25",
        "resources": len(resources),
        "literature_records": len(literature),
        "catalog_source_records": len(catalog),
        "contextual_references": len(contextual),
        "manuscript_references": len(cited_numbers),
        "references": len(cited_numbers),
        "catalog_records_cited": sum(x["manuscript_status"] == "cited" for x in catalog),
        "catalog_records_uncited": sum(x["manuscript_status"] != "cited" for x in catalog),
        "superseded_catalog_records": sum(x["manuscript_status"] == "superseded" for x in catalog),
        "catalog_only_records": sum(x["manuscript_status"] == "catalog_only" for x in catalog),
        "link_associations": len(links),
        "unique_catalog_urls": len(unique_catalog_urls),
        "github_repositories": len(github),
        "scale_fact_rows": len(facts),
        "reported_result_rows": len(results),
        "resources_by_year": counts(x["primary_year"] for x in resources),
        "resources_by_category": counts(x["category"] for x in resources),
        "year_category": {
            y: {g: sum(x["primary_year"] == y and x["category"] == g for x in resources) for g in CATEGORY_SCOPES}
            for y in ("2024", "2025", "2026")
        },
        "catalog_records_by_year": counts(x["year"] for x in catalog),
        "catalog_records_cited_by_year": counts(x["year"] for x in catalog if x["manuscript_status"] == "cited"),
        "contextual_references_by_year": counts(x["year"] for x in contextual),
        "manuscript_references_by_year": counts(x["year"] for x in literature if x["cited_in_manuscript"] == "yes"),
        "references_by_year": counts(x["year"] for x in literature if x["cited_in_manuscript"] == "yes"),
        "catalog_publication_types": counts(x["publication_type"] for x in catalog),
        "publication_types": counts(x["publication_type"] for x in catalog),
        "catalog_review_roles": counts(x["review_role"] for x in catalog),
        "literature_roles": counts(x["review_role"] for x in catalog),
        "artifact_types": counts(x["artifact_type"] for x in resources),
        "access_evidence": counts(x["access_evidence"] for x in resources),
        "partial_release_count": sum(x["release_scope"] == "partial release" for x in resources),
        "licenses_not_assessed": sum(x["license_evidence"] == "not assessed" for x in resources),
        "resources_with_data_route": sum(bool(x["data_or_benchmark_url"]) for x in resources),
        "resources_with_code_route": sum(bool(x["code_url"]) for x in resources),
        "resources_with_both_routes": sum(bool(x["data_or_benchmark_url"] and x["code_url"]) for x in resources),
        "link_roles": counts(x["role"] for x in links),
        "url_hosts": counts(urlsplit(x).netloc for x in unique_catalog_urls),
        "screening_decisions": counts(x["decision"] for x in screening),
    }

    (ROOT / "analysis" / "summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    lines = [
        "# Catalog analysis",
        "",
        "Counts refer to the curated 53-resource snapshot (catalog evidence cutoff 24 December 2026; manuscript alignment 25 December 2026), not web-wide prevalence or independently executed benchmarks.",
        "",
        "## Resources by year and category",
        "",
        "| Year | A | B | C | D | E | Total |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for y, v in summary["year_category"].items():
        lines.append(f"| {y} | {v['A']} | {v['B']} | {v['C']} | {v['D']} | {v['E']} | {sum(v.values())} |")
    lines.extend([
        "| **Total** | " + " | ".join(str(summary["resources_by_category"].get(g, 0)) for g in "ABCDE") + " | **53** |",
        "",
        "| Year | Resources | Catalog source records | Catalog records cited in current manuscript | Additional contextual citations | Total manuscript references |",
        "|---|---:|---:|---:|---:|---:|",
    ])
    for y in ("2024", "2025", "2026"):
        lines.append(
            f"| {y} | {summary['resources_by_year'].get(y,0)} | {summary['catalog_records_by_year'].get(y,0)} | "
            f"{summary['catalog_records_cited_by_year'].get(y,0)} | {summary['contextual_references_by_year'].get(y,0)} | "
            f"{summary['manuscript_references_by_year'].get(y,0)} |"
        )
    lines.extend([
        f"| **Total** | **{summary['resources']}** | **{summary['catalog_source_records']}** | **{summary['catalog_records_cited']}** | **{summary['contextual_references']}** | **{summary['manuscript_references']}** |",
        "",
        "## Access and artifact coverage",
        "",
        f"- 53 resources: 16 A, 10 B, 11 C, 3 D and 13 E; 37 core resources (A–C) and 16 transfer/adjacent resources (D–E).",
        f"- {summary['resources_with_data_route']}/53 ({summary['resources_with_data_route']/53*100:.1f}%) document a data/benchmark access route; {summary['resources_with_code_route']}/53 ({summary['resources_with_code_route']/53*100:.1f}%) document a code route; {summary['resources_with_both_routes']}/53 ({summary['resources_with_both_routes']/53*100:.1f}%) have both. Documentation is not evidence that an archive was downloaded or a program executed.",
        f"- {summary['link_associations']} resource/publication-to-URL associations; {summary['unique_catalog_urls']} distinct recorded original catalog URLs (including candidate/exclusion routes labeled by screening ID; additional manuscript reference links outside the snapshot are excluded).",
        f"- {summary['access_evidence'].get('landing_retrieved',0)} have a retrievable relevant landing page; {summary['access_evidence'].get('archive_listed',0)} have a primary deposit excerpt listing files; {summary['access_evidence'].get('primary_record_indexed',0)} have indexed primary data records; {summary['access_evidence'].get('publisher_documented',0)} have publisher-documented access routes; {summary['access_evidence'].get('paper_documented',0)} are paper-documented; {summary['access_evidence'].get('repository_documented',0)} are repository-documented.",
        f"- {summary['licenses_not_assessed']}/53 licenses were not assessed; 0 raw archives independently downloaded and 0 environments independently executed during this catalog review.",
        f"- {summary['partial_release_count']} explicitly partial release. Other release descriptions are claims in documentation, not confirmed full downloads.",
        f"- {summary['scale_fact_rows']} extracted resource-scale facts and {summary['reported_result_rows']} representative source-reported comparison rows are retained with their original settings and outcomes.",
        "",
        "## Artifact types",
        "",
        "| Artifact type | Count |",
        "|---|---:|",
    ])
    for k in sorted(summary["artifact_types"]):
        lines.append(f"| {k} | {summary['artifact_types'][k]} |")
    lines.extend([
        "",
        "## Literature types and roles (87 catalog source records)",
        "",
        "The nine contextual references in Section 6.4 are additional manuscript references and are not counted among the 87 catalog source records.",
        "",
        "| Publication type | Count |",
        "|---|---:|",
    ])
    for k, v in summary["catalog_publication_types"].items():
        lines.append(f"| {k} | {v} |")
    lines.extend(["", "| Review role | Count |", "|---|---:|"])
    for k, v in summary["catalog_review_roles"].items():
        lines.append(f"| {k} | {v} |")

    lines.extend([
        "",
        "## Interpretation",
        "",
        "Direct planning resources include executable mission tests, plan-only records and summary artifacts; only task-specific outcomes establish performance under the stated protocol. Observation, localization, mapping and networking resources measure component capabilities. Recorded paths are not counterfactual execution; simulated tasks, field summaries, synthetic reconstructions and actual sensor streams must remain distinct. The eight quantitative comparison rows retain their original evaluation settings and are not pooled. Counts of 53 resources, 87 catalog source records, 75 current manuscript references (66 catalog records plus 9 contextual studies), 33 normalized GitHub repositories, 200 original URLs, 490 URL–owner–role associations and 22 original screening decisions follow the expanded README.",
        "",
        "## URL hosts (unique entries)",
        "",
    ])
    for k, v in sorted(summary["url_hosts"].items(), key=lambda x: (-x[1], x[0])):
        lines.append(f"- {k}: {v}")
    lines.extend([
        "",
        "## Follow-up screening",
        "",
        "The log contains 22 original screening decisions: 8 excluded, 4 pending, 4 merged_family, 3 adjacent_only, 2 watchlist and 1 legacy_context. This is not a census of all rejected search results.",
        "",
        "No raw files were downloaded; the optional checker tests live HTTP accessibility only.",
    ])
    (ROOT / "analysis" / "analysis.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
