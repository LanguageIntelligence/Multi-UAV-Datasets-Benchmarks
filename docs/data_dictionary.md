# Data dictionary

## Catalog scope
- **A**: coverage/planning native evidence, including algorithms, scenarios, planned paths, logs and outcome records. Not all A entries are raw datasets or executable.
- **B**: cooperative observation/perception, including mixed aerial-ground systems. Perception quality is not measured mission coverage.
- **C**: cooperative state, mapping and network evidence; component-level data may be synthetic.
- **D**: routing/scheduling benchmark transfer. The task is visit/assignment or logistics, not aerial area coverage.
- **E**: adjacent platform or primarily single-aircraft benchmark. Multiple flights, parallel environments, different sensors, or moving objects do not establish multiple cooperating aircraft.

| File | Row unit | Purpose |
|---|---|---|
| resource_catalog | One distinct artifact/resource family | Year, artifact, origin, agents, scope, links, evidence |
| literature_index | One publication/deposit/software record | Year, named authors where extracted, title, record type, DOI, linked ID |
| method_literature_matrix | One publication/preprint record | Method family, evaluation evidence, release relation |
| link_register | Owner × role × exact URL | Provenance and access route; not successful HTTP status |
| unique_urls | Exact URL string | Deduplicated link analysis; aliases for same work can remain |
| screening_log | One screening decision | Original and extension decisions; repeated candidate decisions possible |
| evidence_matrix | One resource | Availability evidence and untested raw download/execution |
| benchmark_design_matrix | One resource × 12 dimensions | Native task / support / not established, reviewer-defined suitability |
| scale_evidence | One reported value and unit | Newly extracted scale facts, non-poolable units |
| reported_results | One documented comparison | Original conditions and results |

Year refers to primary publication or release. Deposit versus publication differences are noted in lineage. Edition paper_snapshot retains the manuscript evidence; extended is supplementary. Data, code and project fields indicate a route to documentation or release, not direct archive verification. Empty fields mean not established in this search, not unavailable. Recommended metrics are proposed, not results. Scale is provider-described; units in scale_evidence are as reported.

Evidence terms:
- landing_retrieved, primary_record_indexed, publisher_documented: original evidence statuses.
- archive_listed: primary public deposit excerpt provides archive metadata or file list; contents not downloaded.
- repository_documented: official project/repository or institutional documentation identifies artifact.
- paper_documented: paper identifies public access route; release contents unverified.

Author strings require checking for completeness, order and role before citation. No author is invented when not extracted. Source-record metadata is preserved in the original index. Current bibliographic metadata and citation number are tracked separately in manuscript_references.csv and manuscript_references.bib. A blank manuscript_reference_number denotes a record outside the current bibliography.


## Additional repository files

| File | Row unit or contents |
| --- | --- |
| data/manuscript_references.csv | Current citation number and publication metadata, including catalog-record match, DOI and access route |
| data/manuscript_references.bib | Current bibliography in BibTeX |
| data/reference_links.csv | Publication/source URL association outside the original URL register |
| data/reference_quality_audit.csv | Bibliographic metadata and historical journal-title check |
| data/reference_changes.csv | Bibliographic provenance changes, separate from resource inclusion |
| data/github_repository_index.csv | Normalized repository URL and associated artifacts |
| analysis/summary.json | Frozen catalog counts and bibliography alignment |
| analysis/review_counts.json | Recalculated catalog and citation counts |
| analysis/joint_task_access.csv | Exclusive direct-task categories and exclusive artifact routes |
| analysis/figure1.pdf and .png | Conceptual task–evidence–metric framework |
| analysis/figure2.pdf and .png | Catalog-derived resource access and mission task comparison |

The citation status fields added to the literature, method, scale and result records are alignment metadata; they do not change the original recorded observations. An author-preprint DOI is distinguished from a formal proceedings DOI. A source record may refer to an older preprint or dataset release even when the current publication metadata identifies a later version.
