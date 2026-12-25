# Search and selection protocol

Review period: 1 January 2024 to 24 December 2026. Catalog evidence cutoff: 24 December 2026; manuscript alignment: 25 December 2026. This is a curated expanded resource review, not a PRISMA systematic review or exhaustive cross-platform census. Historical context covers 2010–2026.

## Discovery sources and example queries

Publisher and proceedings landing records (IEEE Xplore, ACM, CVF, AAAI, NeurIPS, Elsevier, Springer, Wiley, MDPI), arXiv, primary data repositories (Zenodo, Figshare, Mendeley Data, Bristol Research Data, institutional websites), the NLM Dataset Catalog, and GitHub and Hugging Face project/dataset documentation were consulted. Searches were web-index assisted; no full licensed bibliographic database export or exhaustive GitHub crawl was performed, and no global search hit count is asserted.

Representative search phrases used in the review and follow-up audit:

- multi UAV cooperative coverage path planning benchmark dataset GitHub 2024 2025 2026
- multi drone coverage exploration path planning dataset GitHub 2024 2025
- multi UAV field experiment data repository coverage path planning 2025 2026 Zenodo figshare
- multi drone mapping exploration dataset 2024 2025 multi UAV SLAM dataset GitHub cooperative
- multi-agent aerial robot benchmark 2024 2025 2026 navigation multi UAV GitHub simulator
- multi UAV coverage path planning benchmark scenario instances dataset 2024 2025 2026 Mendeley
- UAV swarm real flight trajectories autonomous multi UAV motion dataset Zenodo
- FANET simulation artifact and communication benchmarks 2024–2026
- Targeted searches by dataset name, DOI or deposit ID, including CoreSense, PoC2, mUDAI, UVDAR, CARIC, AeroCollab3D, MVDRP, MDRP-P, ESARBench, Osprey, GrapeSLAM, PASTEL, UAVScenes, IDF_DS and AIResQ.

## Screening and year

Include dated publications or dated releases from 2024–2026. A publication about older software is identified as such; no older underlying dataset is recounted merely because it was cited later. Deposit/year and final paper/year are distinguished.

- Groups A–C cover multi-UAV mission, perception and component evidence, mixed air–ground systems, or directly relevant task planners. Group A contains mission-related static/evaluable artifacts, not all executable.
- Groups D–E capture transferable routing problems, control simulators and single-UAV sensing separately; they do not substantiate multi-UAV performance.
- A named extension is separate only with additional capabilities or measurements. A recent publication about an older unchanged artifact does not make that resource new. The year follows the selected publication or dated repository version.
- A documented partial release is explicitly marked; paper-reported collection size is not necessarily downloadable scale. Ground-only, single-UAV, legacy, date-unverified or sample-only resources are not part of the main count.
- The screening log lists selected investigated exclusions and pending candidates; it does not enumerate every web search result. AGI-Coop full corpus and the 4D swarm dataset remain on the watchlist.
- Versions, train/test sets and companion records are merged except where distinct artifact scope is documented. Related algorithms or implementations can be separate resources, not independent datasets.

The expanded snapshot contains 53 resources (16 A, 10 B, 11 C, 3 D, 13 E), 87 catalog source records, 75 current manuscript references (66 catalog records plus 9 contextual studies), 22 original screening decisions, 33 normalized GitHub repositories, 200 original exact catalog URLs and 490 URL–owner–role associations. Eight former citations and 13 other uncited catalog records are retained for historical traceability but are not current supporting references.

## Access evidence codes

- `archive_listed`: primary deposit excerpt identifies an archive or file list; contents were not downloaded.
- `landing_retrieved`: at least one relevant project, data or software landing page was retrieved; not every link was tested.
- `paper_documented`: a paper identifies an access route; release contents were not checked.
- `primary_record_indexed`: a primary repository record or authoritative dataset catalog is indexed with documented content; direct landing retrieval was unsuccessful or limited.
- `publisher_documented`: the final publication documents an access route, but the direct artifact page could not be retrieved during the current check.
- `repository_documented`: official project, repository or institutional documentation identifies an artifact.
- Bibliographic / primary documentation: a literature, DOI or source URL is recorded, not a measured HTTP status.

No raw data were mirrored or downloaded, no simulation runs were independently performed, and licenses not explicitly established are marked not assessed. URL evidence is at resource level, not a claim that every URL works. The optional link checker measures live HTTP responses only; an HTTP success does not establish archive completeness. Original licenses remain with source providers.

## GitHub-specific search and normalization

Search by publication titles, dataset names, DOI/deposit identifiers and repository owner/name. Normalize GitHub paths to owner/repository pairs, preserving role and provenance. The 33 normalized repositories include candidate and exclusion records (screening IDs beginning with S); this is not a count of 33 released datasets. For a future dated update, optionally query the GitHub REST repository metadata API and repository search API; record query, retrieval date, filters, candidate decisions, errors and rate limits. No live GitHub API crawl or dynamic metadata collection was performed for this snapshot. The two methodological links are not part of the 200-URL evidence register.

## Quantitative evidence and updates

No incomparable metrics are pooled. The 35 extracted resource-scale facts and 8 representative source-reported comparison rows retain their original settings, denominators and outcomes; they are documentary evidence, not independently reproduced measurements.

To propose a correction or addition, supply the resource name, DOI or primary URL, publication/release date, agent configuration, artifact type, access and license evidence, scope, quantitative evidence and known limitations. Record the updated evidence cutoff; never infer availability, successful execution or mission-level gains from a repository listing.

The catalog does not redistribute third-party data, flight logs, model weights or provider code, and does not claim that all advertised releases are downloadable or executable.
