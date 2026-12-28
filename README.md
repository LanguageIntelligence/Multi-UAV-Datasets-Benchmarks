# Cooperative coverage and adaptive planning in multi-UAV systems: a review of datasets and benchmarks

**Research companion | Catalog evidence cutoff: 24 December 2026 | Bibliography alignment: 28 December 2026**

**Repository:** [LanguageIntelligence/Multi-UAV-Datasets-Benchmarks](https://github.com/LanguageIntelligence/Multi-UAV-Datasets-Benchmarks)

This curated companion supports the review of multi-UAV cooperative coverage and adaptive planning. It distinguishes native planning/mission evidence from cooperative perception, state and communication evidence, as well as transferable routing benchmarks and adjacent platforms. It provides a resource-level taxonomy, evidence-aware comparison, and a benchmark-selection framework for reproducible software evaluation.

**53 resources · 87 catalog source records · 81 manuscript references (64 catalog records + 17 contextual references) · 33 GitHub repositories · 200 original catalog URLs · 490 original URL–owner–role associations · 22 screening decisions.**

The catalog contains 63 source records linked to one or more resource IDs and 24 contextual, methodological or screened records without an assigned resource ID. The current bibliography links 64 catalog records and 17 additional contextual references; the 23 other catalog records remain available for supplementary evidence and provenance. Bibliography updates do not change the original resource counts or access-route statistics.

All catalog tables, source records, evidence, metrics, and access routes are displayed here. External links lead directly to the original providers. The catalog does **not** redistribute third-party data or software, claim successful downloads or execution, or represent an exhaustive census of the web. The 53 entries include data, code, benchmark artifacts, and adjacent resources; they are not 53 independent multi-UAV flight datasets.

## 1. Catalog overview and comparative analysis


| Category | Scope | Resources | Data/benchmark routes | Code routes | Both routes |
| --- | --- | --- | --- | --- | --- |
| A | Coverage, planning and mission evidence | 16 | 10 | 11 | 5 |
| B | Cooperative perception and observation | 10 | 10 | 8 | 8 |
| C | Cooperative state, mapping and network evidence | 11 | 11 | 3 | 3 |
| D | Routing and scheduling transfer benchmarks | 3 | 3 | 0 | 0 |
| E | Adjacent platforms and single-aircraft resources | 13 | 10 | 4 | 1 |
| **Total** | All categories | 53 | 44 | 26 | 17 |

| Year | Resources | Catalog source records | Cited catalog records (source-record year) | Additional contextual references (publication year) |
| --- | --- | --- | --- | --- |
| 2023 | 0 | 0 | 0 | 1 |
| 2024 | 10 | 15 | 13 | 2 |
| 2025 | 19 | 32 | 20 | 3 |
| 2026 | 24 | 40 | 31 | 11 |
| **Total** | 53 | 87 | 64 | 17 |

The 2023 reference supplies historical context outside the 2024–2026 catalog window. Resource/release dates and formal publication dates can differ.

- **37 core resources (A–C)** and **16 transfer/adjacent resources (D–E)**. The original 25-entry provenance and the 28 additional entries are consolidated in this page.
- **44/53 (83.0%)** document a data/benchmark access route; **26/53 (49.1%)** document a code route; **17/53 (32.1%)** have both. Documentation is not evidence that an archive was downloaded or a program executed.
- In Group A, **9/16** are classified as direct coverage evidence and **5/16** as direct adaptation evidence. Only **2/16 (A11 and A15)** have both native-task classifications. These two resources are different artifact types: A11 documents recorded coverage and fault-triggered reassignment, whereas A15 supports executable inspection with task discovery and assignment under known/unknown environment conditions. A15 is not evidence of demonstrated UAV-failure recovery. The classifications do not establish identical evaluation capabilities or verified coverage improvement.
- **38/53** licenses were not assessed; **0** raw archives independently downloaded and **0** environments independently executed during this catalog review. Review the source licenses before reuse.


### 1.1 Artifact and source record types


| Artifact type | Count |
| --- | --- |
| Benchmark result records | 1 |
| Curated imagery dataset | 1 |
| Curated tracking benchmark | 1 |
| Executable benchmark + tasks | 4 |
| Field dataset | 11 |
| Field dataset + algorithm | 2 |
| Network simulator + traces | 1 |
| Network traces | 3 |
| Optimization instances | 3 |
| Perception / navigation dataset | 1 |
| Perception dataset | 4 |
| Perception dataset + code | 8 |
| Planner + executable benchmark | 1 |
| Planner implementation | 5 |
| Planning records | 1 |
| Scenario outcome archive | 1 |
| Simulation dataset | 1 |
| Simulation platform | 3 |
| Simulation platform + dataset | 1 |



| Original catalog source record type | Count |
| --- | --- |
| conference paper | 15 |
| data paper | 1 |
| dataset | 16 |
| dataset/repository | 8 |
| journal article | 36 |
| preprint | 9 |
| software | 1 |
| software and dataset | 1 |

Publication metadata for the current bibliography is listed separately in Section 6 and the reference files. Original catalog records are not overwritten when a formal publication becomes available.

### 1.2 Evidence status


| Documentation status | Count | Meaning |
| --- | --- | --- |
| archive_listed | 15 | Primary deposit excerpt identifies archive or file list; contents not downloaded. |
| landing_retrieved | 19 | A landing record was retrieved in the evidence review. |
| paper_documented | 5 | A paper identifies an access route; release contents were not checked. |
| primary_record_indexed | 5 | A primary record is indexed. |
| publisher_documented | 2 | Publisher documentation identifies a route. |
| repository_documented | 7 | Official project, repository or institutional documentation identifies an artifact. |



### 1.3 Joint-task and access analysis

| Direct task classification | Resource IDs | Total | Data without code | Code without data | Both routes | Neither route |
| --- | --- | --- | --- | --- | --- | --- |
| Direct coverage; not direct adaptation | A01;A02;A04;A10;A12;A13;A14 | 7 | 1 | 4 | 2 | 0 |
| Direct adaptation; not direct coverage | A03;A05;A06 | 3 | 1 | 1 | 1 | 0 |
| Both direct tasks | A11;A15 | 2 | 0 | 1 | 1 | 0 |
| Neither direct code established | A07;A08;A09;A16 | 4 | 3 | 0 | 1 | 0 |
| Total | — | 16 | 5 | 6 | 5 | 0 |

The mutually exclusive classifications use the direct coverage and adaptation codes in the catalog. A11 and A15 meet both task classifications, but they support different forms of evidence: A11 provides recorded mission evidence, and A15 provides an executable inspection setting. Neither is evidence of a newly conducted comparative experiment.

![Task–evidence–metric framework](analysis/figure1.png)

*Figure 1. Research gap and proposed task–evidence–metric framework. 2027 onward denotes prospective evaluation design, not catalog evidence.*

![Resource routes and direct task classifications](analysis/figure2.png)

*Figure 2. Documented artifact access and direct mission-task coverage.*

### 1.4 Research priorities and proposed evaluation configurations


1. **Coverage and allocation:** A02, A04 and A10 provide complementary region, benchmark and inspection evidence; define the same region and valid sensor footprint.
2. **Online adaptive planning:** compare field mission logs (A11) with separately executed environments/implementations (A03, A06 and A15); distinguish planning changes from counterfactual flight outcomes.
3. **Outdoor robustness:** C08 and C02 supply map/state evidence; pair these with an executable planner without claiming measured mission outcomes from state data alone.
4. **Communication-constrained exploration:** A12 with C07/C11; report network and mission indicators separately.
5. **Heterogeneous inspection:** A01, A14 and A15; compare common scenario conditions and respect benchmark family lineage. Cooperative perception in Group B informs sensing quality, not automatically area coverage.
6. **Reproducibility:** report actual release version, execution conditions, seeds, denominators, resource scopes, and failure cases. Treat related datasets and releases as correlated rather than independent experiments.

These are proposed experiment designs, **not performed experiments**.


## 2. Complete resource catalog (53 entries)

The year is that of the primary publication or release chosen for the catalog. The associated citation keys are matched in Section 6. An absent route means not established in this review, not necessarily unavailable.


### 2.1 Group A — Coverage, planning and mission evidence (16 resources)


| ID / name / year | Artifact / origin | Agents / reported scale | Task / modality / scenario | Primary source and access links | Associated citations |
| --- | --- | --- | --- | --- | --- |
| **A01 — SOAR** (2024) | Planner implementation<br>Simulator / code | 4 UAVs per comparison<br>Two reconstruction scenes; four UAVs per comparison | Heterogeneous exploration and surface observation<br>Modality: Simulated map and inspection sensing<br>Scenario: Sydney and Pisa reconstruction scenes | [Source](https://arxiv.org/abs/2409.02738) · [Code](https://github.com/Robotics-STAR-Lab/SOAR) · [Project](https://sysu-star.github.io/SOAR) | soar2024 |
| **A02 — Search-and-rescue ROI** (2025) | Planning records<br>Recorded planning messages | Varying fleet size; one path per UAV<br>JSON archive (170.2 kB); ROI and waypoint paths per UAV | Planned coverage and multi-UAV coordination<br>Modality: JSON ROI and planned waypoints<br>Scenario: SAR planning cases | [Source](https://doi.org/10.5281/zenodo.16038089) · [Data / benchmark](https://zenodo.org/records/16038089) | roi2025 |
| **A03 — Task allocation framework** (2025) | Planner implementation<br>Procedural simulation | Multi-UAV; scale varies<br>Four compared assignment algorithms; multiple scale and disturbance settings | Static and dynamic task allocation<br>Modality: Simulated tasks and assignment<br>Scenario: Static and dynamic disturbances | [Source](https://www.mdpi.com/2504-446x/9/8/530) · [Code](https://github.com/YunzeSong/Multi-UAVs-Task-Allocation-Algorithms) | song2025alloc |
| **A04 — SAREnv** (2025) | Executable benchmark + tasks<br>Geospatial scenarios | UAV planning; fleet support not independently tested<br>60 scenarios; four baseline planners; v1.0 deposit in 2026 | Probabilistic search and coverage<br>Modality: Geospatial region, probability maps and baseline planners<br>Scenario: Wilderness SAR | [Source](https://research-information.bris.ac.uk/en/publications/sarenv-an-open-source-dataset-and-benchmark-tool-for-informed-wil/) · [Data / benchmark](https://data.bris.ac.uk/data/en_GB/dataset/2k50yyk57qlrj27r4abckbrsfr) · [Code](https://github.com/namurproject/SAREnv) · [Project](https://research-information.bris.ac.uk/en/datasets/sarenv-v10/) | sarenv2025paper;sarenv2026 |
| **A05 — PAIR** (2026) | Simulation dataset<br>Procedural simulation | 9 UAVs<br>Nine urban scenarios; nine UAVs | Dynamic navigation<br>Modality: Dynamic 2D navigation scenarios<br>Scenario: Urban MEC | [Source](https://www.mdpi.com/2504-446x/10/1/58) · [Data / benchmark](https://doi.org/10.6084/m9.figshare.30787730) | taher2026 |
| **A06 — MultiUAV-Plat** (2026) | Executable benchmark + tasks<br>Executable benchmark | Multi-UAV<br>75 sessions; 1,500 tasks; 9,396 validation checks | Assignment, area search and patrol<br>Modality: REST observations, mission tasks and validation<br>Scenario: Area search, patrol, assignment | [Source](https://doi.org/10.48550/arXiv.2606.31073) · [Data / benchmark](https://github.com/zhangsheng93/MultiUAV-Plat) · [Code](https://github.com/zhangsheng93/MultiUAV-Plat) · [Project](https://zhangsheng93.github.io/multiuavweb/) | multiuavplat2026 |
| **A07 — Inspection benchmark** (2026) | Executable benchmark + tasks<br>Generated scenarios | Multi-UAV<br>19 scenarios; 574 tasks; scheduling and controller seeds | Inspection scheduling and control<br>Modality: Scenario and task seeds; result records<br>Scenario: Inspection scheduling | [Source](https://link.springer.com/article/10.1007/s10791-026-10675-z) · [Data / benchmark](https://github.com/Zhengzijie/POMDP-IPSO) · [Code](https://github.com/Zhengzijie/POMDP-IPSO) | zheng2026 |
| **A08 — Swarm-Steward v2** (2026) | Benchmark result records<br>Benchmark result records | 5–500 simulated agents<br>5–500 simulated agents; 15 language models; structured CSV and JSON | High-level coordination and scalability assessment<br>Modality: Structured model evaluation and scalability statistics<br>Scenario: High-level coordination | [Source](https://doi.org/10.5281/zenodo.19737360) · [Data / benchmark](https://zenodo.org/records/19737360) | swarmsteward2026 |
| **A09 — Swarm-Steward SAR** (2026) | Field dataset<br>Measured field records | 1, 2, 4 UAVs<br>12 outdoor experiments; one-, two- and four-UAV teams; per-run summaries | Search and perception-to-response evaluation<br>Modality: Outdoor experiment summaries and manifests<br>Scenario: SAR field evaluation | [Source](https://doi.org/10.5281/zenodo.20643214) · [Data / benchmark](https://zenodo.org/records/20643214) | swarmfield2026 |
| **A10 — mUDAI / FISR** (2024) | Field dataset + algorithm<br>Real field + simulation | 1 and 2 UAVs in large-scale comparison<br>5.6 GB; 2 sites; 5 missions described | Disjoint-region inspection<br>Modality: Images; processed orthomosaics, 3D, elevation and vegetation maps<br>Scenario: Athens and Thessaloniki | [Source](https://zenodo.org/records/13866483) · [Data / benchmark](https://zenodo.org/records/13866483) · [Code](https://github.com/soc12/mUDAI) · [Project](https://doi.org/10.1016/j.robot.2025.105297) | mudai_data2024;mudai_paper2026 |
| **A11 — CoreSense Inspection Testbed** (2026) | Field dataset + algorithm<br>Real indoor flight | 3 Crazyflie UAVs<br>478 MB; 3 ROSbag archives | Cooperative coverage and failure recovery<br>Modality: ROS 2 pose, IMU, odometry, commands, knowledge and mission events<br>Scenario: Solar-panel inspection testbed; nominal and induced-failure runs | [Source](https://zenodo.org/records/23243295) · [Data / benchmark](https://zenodo.org/records/23243295) · [Code](https://github.com/CoreSenseEU/tb2_project) · [Project](https://github.com/CoreSenseEU/aerostack2) | coresense2026 |
| **A12 — GVP-MREP** (2024) | Planner implementation<br>Simulator / experimental system | Multiple UAVs<br>Distributed exploration experiments | Distributed exploration and connectivity<br>Modality: Dynamic topological graphs; exploration goals<br>Scenario: Unknown 3D environments | [Source](https://arxiv.org/abs/2408.05808) · [Code](https://github.com/NKU-MobFly-Robotics/GVP-MREP) · [Project](https://doi.org/10.1109/IROS58592.2024.10801613) | gvpmrep2024 |
| **A13 — TerraPlan / DARP-3D** (2025) | Planner implementation<br>Simulation + real flight validation | Multi-UAV planner; field fleet size not extracted<br>Multiple 3D environments and DJI real-flight test | Terrain-aware coverage and reconstruction<br>Modality: Terrain geometry; waypoints; camera orientations<br>Scenario: 3D terrains and occluded surfaces | [Published source](https://doi.org/10.1109/MED64031.2025.11073484) · [Preprint](https://arxiv.org/abs/2507.17519) · [Code](https://github.com/konskara/TerraPlan) | terraplan2025 |
| **A14 — CARIC baseline (2024 method)** (2024) | Planner implementation<br>Simulation / challenge baseline | Heterogeneous UAV teams<br>Multi-trial inspection benchmark | Cooperative 3D inspection<br>Modality: Voxel map; inspection tasks<br>Scenario: Unknown geometry | [Published source](https://doi.org/10.1109/ICCA62789.2024.10591842) · [Preprint](https://arxiv.org/abs/2403.01225) · [Code](https://github.com/ntu-aris/caric_baseline) | caricbaseline2024 |
| **A15 — ROS 2 CARIC** (2026) | Planner + executable benchmark<br>ROS 2 / PX4 simulation | 2 explorer UAVs + 3 photographer UAVs<br>2 simulation environments (known/unknown models; 10/50 POIs; 3 runs per condition) | Coordinated infrastructure inspection<br>Modality: Inspection imagery, task assignment, trajectories<br>Scenario: Infrastructure, obstacle and communication constraints | [Source](https://shadow.merl.com/research/downloads/ros2_caric) · [Code](https://github.com/merlresearch/ros2_caric) | ros2caric2026 |
| **A16 — PANTHEON earthquake response** (2025) | Scenario outcome archive<br>Simulation outputs | UAV swarm; fleet size not extracted<br>Athens earthquake scenario | Disaster assessment and observed-area outcomes<br>Modality: Road status; simulated damage; assessment outputs; imagery links<br>Scenario: Earthquake-response simulation | [Source](https://zenodo.org/records/17903051) · [Data / benchmark](https://zenodo.org/records/17903051) | pantheon2025 |


### 2.2 Group B — Cooperative perception and observation (10 resources)


| ID / name / year | Artifact / origin | Agents / reported scale | Task / modality / scenario | Primary source and access links | Associated citations |
| --- | --- | --- | --- | --- | --- |
| **B01 — UAV3D** (2024) | Perception dataset + code<br>Simulated; multi-UAV | Multi-UAV simulation<br>1,000 scenes; 500,000 RGB images; 3.3 million 3D boxes | 3D detection and tracking<br>Modality: RGB; 3D boxes<br>Scenario: Synthetic aerial urban scenes | [Source](https://papers.nips.cc/paper_files/paper/2024/hash/643ea9b3843bd8f525ad8801437a2022-Abstract-Datasets_and_Benchmarks_Track.html) · [Data / benchmark](https://huiyegit.github.io/UAV3D_Benchmark/) · [Code](https://github.com/huiyegit/UAV3D) · [Project](https://huiyegit.github.io/UAV3D_Benchmark/) | uav3d2024 |
| **B02 — U2UData** (2024) | Perception dataset + code<br>Simulated; 3 UAVs | 3 UAVs<br>315,000 LiDAR frames; 945,000 RGB and depth frames; 2.41 million 3D boxes | Cooperative 3D detection and tracking<br>Modality: LiDAR, RGB, depth and 3D boxes<br>Scenario: Synthetic terrain/weather | [Source](https://doi.org/10.1145/3664647.3681151) · [Data / benchmark](https://github.com/fengtt42/U2UData) · [Code](https://github.com/fengtt42/U2UData) | u2udata2024 |
| **B03 — M3OT** (2025) | Perception dataset<br>Real; 2 UAVs | 2 UAVs<br>21,580 frames; 10,790 RGB–IR pairs; 220,000 boxes | Multi-modal detection and tracking<br>Modality: RGB–IR and bounding boxes<br>Scenario: Real aerial sequences | [Source](https://www.nature.com/articles/s41597-025-06204-0) · [Data / benchmark](https://doi.org/10.6084/m9.figshare.28308887.v1) · [Project](https://datasetcatalog.nlm.nih.gov/dataset?q=0001204085) | m3ot2025 |
| **B04 — AGC-Drive** (2025) | Perception dataset + code<br>Real; 1 UAV, 2 ground vehicles | 1 UAV + 2 ground vehicles<br>350 scenes; approx. 80,000 LiDAR and 360,000 images (final paper; partial release) | Air–ground 3D perception<br>Modality: LiDAR, RGB and radar reported; partial release<br>Scenario: Driving scenes | [Source](https://papers.neurips.cc/paper_files/paper/2025/hash/910ac01a3e5c5e7e67d64f23c0e1a740-Abstract-Datasets_and_Benchmarks_Track.html) · [Data / benchmark](https://github.com/AGC-Drive/AGC-Drive) · [Code](https://github.com/AGC-Drive/AGC-Drive) · [Project](https://agc-drive.github.io/) | agc2025 |
| **B05 — U2UData+** (2026) | Perception dataset<br>Simulated; 15 UAVs | 15 simulated UAVs<br>12 scenes; 720 traces; 4.32 million LiDAR and 12.96 million RGB frames | Long-horizon observation and collaborative tracking<br>Modality: LiDAR and RGB sequences<br>Scenario: Long-horizon cooperative observation | [Source](https://doi.org/10.1609/aaai.v40i3.37158) · [Data / benchmark](https://huggingface.co/datasets/fengtt42/U2UData-2) · [Project](https://fengtt42.github.io/U2UData-2/) | u2uplus2026 |
| **B06 — FusionTrack / MDMOT** (2026) | Perception dataset + code<br>Real; multi-UAV | Multiple real UAVs<br>Approx. 122,000 annotated images in released UAV-V dataset | Cross-view multi-object tracking<br>Modality: Annotated images and tracks<br>Scenario: Cross-view motion | [Source](https://arxiv.org/abs/2505.18727) · [Data / benchmark](https://huggingface.co/datasets/seanlxh123/FusionTrack) · [Code](https://github.com/acs-coder/FusionTrack) | fusiontrack2026 |
| **B07 — AirCopBench** (2026) | Perception dataset + code<br>Simulated and real; multi-UAV | Multi-UAV<br>2,900+ multi-view images; 14,600+ question–answer pairs | Collaborative perception and reasoning<br>Modality: Multi-view images and QA annotations<br>Scenario: Real and simulated scenes | [Source](https://doi.org/10.1609/aaai.v40i2.37126) · [Data / benchmark](https://huggingface.co/datasets/EasonFan/AirCopBench/tree/main) · [Code](https://github.com/zhajirong/AirCopBench) · [Project](https://embodiedcity.github.io/AirCopBench/) | aircop2026 |
| **B08 — V2U4Real** (2026) | Perception dataset + code<br>Real; 1 UAV, 1 ground vehicle | 1 UAV + 1 vehicle<br>56,000+ LiDAR frames, 56,000+ images, 700,000+ 3D boxes | Air–ground perception and tracking<br>Modality: LiDAR; images; 3D boxes<br>Scenario: Air–ground driving | [Source](https://openaccess.thecvf.com/content/CVPR2026/papers/Li_V2U4Real_A_Real-world_Large-scale_Dataset_for_Vehicle-to-UAV_Cooperative_Perception_CVPR_2026_paper.pdf) · [Data / benchmark](https://github.com/VjiaLi/V2U4Real) · [Code](https://github.com/VjiaLi/V2U4Real) | v2u2026 |
| **B09 — Griffin** (2026) | Perception dataset + code<br>Simulated; air–ground | Heterogeneous air-ground agents<br>200+ scenes; 30,000+ frames; 270,000+ images | Detection, tracking and robustness<br>Modality: Multi-view observations<br>Scenario: Simulation scenes | [Source](https://dblp.org/rec/conf/aaai/WangCZZHYZHXW26) · [Data / benchmark](https://huggingface.co/datasets/wjh-svm/Griffin) · [Code](https://github.com/wang-jh18-SVM/Griffin) | griffin2026 |
| **B10 — AeroCollab3D / UCDNet** (2025) | Perception dataset + code<br>Simulated cooperative perception | Multiple UAVs<br>3D collaborative detection benchmark | Multi-UAV 3D object detection<br>Modality: Camera imagery and 3D boxes<br>Scenario: Synthetic urban perception | [Source](https://ieeexplore.ieee.org/document/10802930/) · [Data / benchmark](https://github.com/Smarome/UCDNet) · [Code](https://github.com/Smarome/UCDNet) | ucdnet2024 |


### 2.3 Group C — Cooperative state, mapping and network evidence (11 resources)


| ID / name / year | Artifact / origin | Agents / reported scale | Task / modality / scenario | Primary source and access links | Associated citations |
| --- | --- | --- | --- | --- | --- |
| **C01 — UWB cluster** (2025) | Field dataset<br>Measured; 7 UAVs | 7 UAVs<br>8 anchors; four formations; ranging and position measurements | Cooperative positioning<br>Modality: UWB ranges; positions; 8 anchors<br>Scenario: Prescribed formations | [Source](https://doi.org/10.1038/s41597-025-04808-0) · [Data / benchmark](https://doi.org/10.6084/m9.figshare.28121846) | uwbcluster2025 |
| **C02 — OPENSWARM forestry** (2025) | Field dataset<br>Real; multi-UAV | Multi-UAV<br>Forest field experiments; collaborative LiDAR SLAM records | Cooperative mapping<br>Modality: LiDAR and collaborative SLAM logs<br>Scenario: Forest | [Source](https://doi.org/10.3390/drones9020080) · [Data / benchmark](https://zenodo.org/records/14701641) | forestry2025;forestrydata2025 |
| **C03 — UAVIDS-2025** (2025) | Network traces<br>NS-3.24 simulation | Simulated aerial network<br>122,171 labeled flow records; 22 features | Network intrusion detection<br>Modality: Labeled flows<br>Scenario: NS-3 | [Source](https://doi.org/10.1109/CNS66487.2025.11194990) · [Data / benchmark](https://zenodo.org/records/15336998) | uavids2025 |
| **C04 — MILUV** (2026) | Field dataset<br>Real; 3 UAVs | 3 UAVs<br>36 trials, 217 min; UWB, vision, IMU and reference poses | Indoor cooperative localization<br>Modality: UWB, vision, IMU, reference poses<br>Scenario: Indoor localization trials | [Source](https://pmc.ncbi.nlm.nih.gov/articles/PMC13552925/) · [Data / benchmark](https://doi.org/10.25452/figshare.plus.28386041.v1) · [Code](https://github.com/decargroup/miluv) · [Project](https://decargroup.github.io/miluv/) | miluv2026;miluvdata2025 |
| **C05 — CAS-MSRS** (2026) | Field dataset<br>Real; multi-UAV | Multi-UAV<br>Four reported real-world mapping datasets | Collaborative dense mapping<br>Modality: Dense mapping data<br>Scenario: Real remote sensing | [Source](https://doi.org/10.1016/j.jag.2026.105387) · [Data / benchmark](https://github.com/Truck-runmarathon/CAS_MSRS_Dataset) | msrs2026 |
| **C06 — HERCULES** (2026) | Simulation platform + dataset<br>Simulated; 2 UAVs + 2 UGVs | 2 UAVs + 2 UGVs<br>Four large-scale environments; synchronized multimodal streams | Heterogeneous SLAM, exploration<br>Modality: Synchronized multimodal streams<br>Scenario: Desert, forest, urban and other worlds | [Source](https://doi.org/10.48550/arXiv.2606.22756) · [Data / benchmark](https://huggingface.co/datasets/GeorgiaTech/HERCULES) · [Code](https://github.com/lunarlab-gatech/HERCULES) · [Project](https://lunarlab-gatech.github.io/HERCULES-website) | hercules2026;herculesdata2026 |
| **C07 — FANET v2** (2026) | Network traces<br>NS-3.40 simulation | Multi-node simulation<br>Eight scenarios; packet traces, node state, QoS and routing | Aerial-network behavior<br>Modality: Packets, node state, QoS and routes<br>Scenario: Eight NS-3 scenarios | [Source](https://doi.org/10.5281/zenodo.19373220) · [Data / benchmark](https://zenodo.org/records/19373220) | fanet2026;fanetpaper2026 |
| **C08 — PoC2 forestry 9-UAV** (2026) | Field dataset<br>Real forest deployment | 9 UAVs<br>21.8 GB; nine-aircraft validation | Integrated navigation, mapping and planning evidence<br>Modality: ROS telemetry, RTK/GNSS, LiDAR, octomaps, trajectories, TF<br>Scenario: Forest environments | [Source](https://zenodo.org/records/20378479) · [Data / benchmark](https://zenodo.org/records/20378479) | poc2_2026 |
| **C09 — AAU Multi-Agent UVDAR** (2024) | Field dataset<br>Real indoor flight | 3 F450 UAVs<br>Relative-position data and mocap reference | Cooperative relative localization<br>Modality: UVDAR relative measurements; motion capture ground truth<br>Scenario: Dronehall | [Source](https://zenodo.org/records/13768604) · [Data / benchmark](https://zenodo.org/records/13768604) | uvdar2024 |
| **C10 — FAN-GHETS24 v2** (2024) | Network traces<br>Network scenarios | Multi-node FANET; UAV count not extracted<br>18.6 GB of multi-part simulation archives, v2 | Network anomaly classification for reliability testing<br>Modality: Anonymized time series and engineered network features<br>Scenario: FANET reliability | [Source](https://zenodo.org/records/13692267) · [Data / benchmark](https://zenodo.org/records/13692267) | fanghets2024 |
| **C11 — FANET UAV Simulation Artifact family** (2026) | Network simulator + traces<br>Synthetic / replay network | Multi-node configurable<br>120.8 kB artifact; companion 54 kB framework release | Communication-aware network simulation<br>Modality: CSV mobility/routing and channel metrics<br>Scenario: Synthetic mobility; AirSim-compatible trace replay | [Source](https://zenodo.org/records/20369732) · [Data / benchmark](https://zenodo.org/records/20369732) · [Code](https://github.com/ErcanErkalkan/Simulation/tree/v0.1.0) · [Project](https://zenodo.org/records/19999071) | fanetartifact2026;fanetsim2026 |


### 2.4 Group D — Routing and scheduling transfer benchmarks (3 resources)


| ID / name / year | Artifact / origin | Agents / reported scale | Task / modality / scenario | Primary source and access links | Associated citations |
| --- | --- | --- | --- | --- | --- |
| **D01 — MVDRP instances** (2026) | Optimization instances<br>Geospatial + generated | Multi-vessel and carrier-mounted drones<br>90 instances; 174 turbine coordinates in source set | Collaborative offshore wind-turbine inspection routing<br>Modality: Coordinates; vessel and drone instance parameters<br>Scenario: Offshore wind farm | [Source](https://zenodo.org/records/22784576) · [Data / benchmark](https://zenodo.org/records/22784576) | mvdrp2026 |
| **D02 — MDRP-P** (2026) | Optimization instances<br>Adapted VRP instances | Drone routing; fleet details not extracted<br>15.9 kB compressed instance set | Energy-constrained multi-objective routing<br>Modality: Coordinates; energy, payload and charging constraints<br>Scenario: Delivery routing | [Source](https://data.mendeley.com/datasets/ygxgwrfmvp/1) · [Data / benchmark](https://data.mendeley.com/datasets/ygxgwrfmvp/1) | mdrpp2026 |
| **D03 — Multi-visit drone pickup/delivery** (2026) | Optimization instances<br>Generated instances | Drone fleet not established from abstract<br>Small and large sets; 53.6 and 444 kB ZIPs | Scheduling with time windows, release dates and resupply<br>Modality: Routing instances<br>Scenario: Delivery logistics | [Source](https://data.mendeley.com/datasets/2przkb88h2/1) · [Data / benchmark](https://data.mendeley.com/datasets/2przkb88h2/1) | pickup2026 |


### 2.5 Group E — Adjacent platforms and single-aircraft resources (13 resources)


| ID / name / year | Artifact / origin | Agents / reported scale | Task / modality / scenario | Primary source and access links | Associated citations |
| --- | --- | --- | --- | --- | --- |
| **E01 — OmniDrones** (2024) | Simulation platform<br>NVIDIA Isaac Sim | Single/multi-drone tasks<br>4 drone models; 5 sensor modalities; 4 control modes; &gt;10 tasks | RL control and multi-drone benchmark tasks<br>Modality: Sensor and dynamics simulation<br>Scenario: Configurable simulated environments | [Source](https://ieeexplore.ieee.org/document/10409589/) · [Code](https://github.com/btx0424/OmniDrones) | omnidrones2024 |
| **E02 — MuJoCo-Drones-Gym** (2026) | Simulation platform<br>MuJoCo / Gymnasium | Configurable N drones<br>7 listed task environments | Multi-agent control and waypoint navigation<br>Modality: State, RGB/depth/segmentation, adjacency<br>Scenario: Configurable control tasks | [Source](https://arxiv.org/abs/2606.08039) · [Code](https://github.com/tau-intelligence/MuJoCo-drones-gym) | mujocodrones2026 |
| **E03 — Aerial Gym Simulator** (2025) | Simulation platform<br>Isaac Gym GPU simulation | Parallel multirotor instances; cooperation not established<br>Multiple multirotor types and depth navigation examples | Aerial control and navigation<br>Modality: Depth, segmentation, vertex labels<br>Scenario: Configurable environments | [Published source](https://doi.org/10.1109/LRA.2025.3548507) · [Preprint](https://arxiv.org/abs/2503.01471) · [Code](https://github.com/ntnu-arl/aerial_gym_simulator) | aerialgym2025 |
| **E04 — ESARBench** (2026) | Executable benchmark + tasks<br>UE5 / AirSim  | Individual UAV agent benchmark<br>4 GIS-based environments; 600 tasks | Embodied search and rescue<br>Modality: Visual observations, mission descriptions<br>Scenario: Realistic simulated rescue cases | [Source](https://arxiv.org/abs/2605.01371) · [Data / benchmark](https://4amgodvzx.github.io/ESAR.github.io) · [Project](https://4amgodvzx.github.io/ESAR.github.io) | esarbench2026 |
| **E05 — Oxford Osprey** (2024) | Field dataset<br>Real multi-session flights | Single DJI M600<br>3 sites; 2528 m² aggregate survey ground area | Next-best-view mapping and SLAM<br>Modality: LiDAR, IMU, three fisheye cameras; survey-grade reference<br>Scenario: Industrial structures | [Source](https://dynamic.robots.ox.ac.uk/datasets/oxford-osprey/) · [Data / benchmark](https://dynamic.robots.ox.ac.uk/datasets/oxford-osprey/) · [Project](https://robotic-esp.com/datasets/osprey/) | osprey2024 |
| **E06 — GrapeSLAM v2** (2025) | Field dataset<br>Real vineyard flights | Single UAV per clip<br>24 RGB videos; 40.4 GB | Monocular SLAM and flight trajectory<br>Modality: RGB; flight telemetry in spreadsheets<br>Scenario: Vineyards in Spain | [Source](https://zenodo.org/records/14979685) · [Data / benchmark](https://zenodo.org/records/14979685) | grapeslam2025 |
| **E07 — PASTEL** (2025) | Field dataset<br>Real single aerial robot | One robot, three LiDARs<br>3 synchronized LiDAR types; several environment types | Robust LiDAR SLAM<br>Modality: LiDAR; navigation data<br>Scenario: Open, confined and GNSS-denied environments | [Source](https://zenodo.org/records/14796964) · [Data / benchmark](https://zenodo.org/records/14796964) | pastel2025 |
| **E08 — UAVScenes** (2025) | Perception / navigation dataset<br>Real single UAV | One platform<br>2D and 3D benchmark tasks | Segmentation, depth and localization<br>Modality: Multimodal images, point clouds<br>Scenario: Multiple urban/other scenes | [Source](https://github.com/sijieaaa/UAVScenes) · [Data / benchmark](https://huggingface.co/datasets/sijieaaa/UAVScenes) · [Code](https://github.com/sijieaaa/UAVScenes) | uavscenes2025 |
| **E09 — AIResQ Benchmark** (2025) | Perception dataset<br>Real SAR images | Single-camera images; interacting fleet not documented<br>1988 images; 640 × 512 resolution | Search-and-rescue vision<br>Modality: Aerial imagery<br>Scenario: Real rescue operations | [Source](https://datasetcatalog.nlm.nih.gov/dataset?q=0001989943) · [Data / benchmark](https://doi.org/10.5281/zenodo.17405074) | airesq2025 |
| **E10 — Unicamp-UAV** (2026) | Perception dataset<br>Real UAV imagery | Single recording UAV<br>6500 images; 6000 with person labels; 58555 annotated instances | Human detection<br>Modality: RGB; bounding boxes<br>Scenario: University campus, Brazil | [Source](https://doi.org/10.1016/j.isprsjprs.2025.10.026) · [Data / benchmark](https://github.com/SimoesDP/Unicamp-UAV-Dataset) | unicamp2026 |
| **E11 — IDF_DS fixed-wing telemetry** (2025) | Field dataset<br>Real fixed-wing repeated flights | Single aircraft per flight<br>240 autonomous flights; 2 circuits; 2 onboard architectures | Flight dynamics and trajectory optimization<br>Modality: IMU, GNSS, barometer, airspeed, commands, electrical data<br>Scenario: Outdoor waypoint missions | [Source](https://zenodo.org/records/16992976) · [Data / benchmark](https://zenodo.org/records/16992976) | idf2025 |
| **E12 — msuav500k** (2025) | Curated imagery dataset<br>Multiple independent sources | No synchronized fleet established<br>598300 curated images; 185 GB processed in dataset record | Multispectral remote sensing<br>Modality: RGB and multispectral images, orthomosaics/raw<br>Scenario: Multiple sensor and crop settings | [Source](https://zenodo.org/records/16743975) · [Data / benchmark](https://zenodo.org/records/16743975) · [Project](https://zenodo.org/records/19677071) | msuav2025;msuavpaper2025 |
| **E13 — Beyond Strong Baseline tracking** (2025) | Curated tracking benchmark<br>Reused public source videos | Tracking competition; multi-platform cooperation not established<br>200 source training videos; distinct train and test deposits | Tracking benchmark<br>Modality: Videos and evaluation data<br>Scenario: Vision in Action competition | [Source](https://zenodo.org/records/15853476) · [Data / benchmark](https://zenodo.org/records/15853476) · [Project](https://zenodo.org/records/16299533) | bsbtrain2025;bsbtest2025 |


## 3. Resource evidence, release scope and limitations (53 entries)

All download/execution flags below are documentary-review results, not statements about provider availability. No raw archive or executable environment was independently downloaded or run. Data and code licenses may differ. *Initial inventory* and *Extension* are provenance labels only; both are now included in the revised review.


### 3.1 Group A — evidence matrix


| ID / resource | Data / code route | Release scope / evidence | License / independent check | Lineage / limitations | Provenance |
| --- | --- | --- | --- | --- | --- |
| **A01** SOAR | Data: not established<br>Code: documented | executable simulation/code<br>landing_retrieved | not assessed<br>Raw download: no; execution: no | Lineage: —<br>Planner and scenario examples; no separate sensor dataset counted. | Initial inventory<br>2026-12-24 |
| **A02** Search-and-rescue ROI | Data: documented<br>Code: not established | planning-message archive<br>landing_retrieved | not assessed<br>Raw download: no; execution: no | Lineage: —<br>ROI and planned waypoints, not measured trajectories. | Initial inventory<br>2026-12-24 |
| **A03** Task allocation framework | Data: not established<br>Code: documented | simulation/code route documented<br>publisher_documented | not assessed<br>Raw download: no; execution: no | Lineage: —<br>Paper explicitly names implementation; direct repository retrieval unsuccessful. | Initial inventory<br>2026-12-24 |
| **A04** SAREnv | Data: documented<br>Code: documented | scenarios and benchmark code<br>landing_retrieved | Non-Commercial Government Licence (Bristol deposit)<br>Raw download: no; execution: no | Lineage: Paper 2025 and v1.0 2026 counted once<br>2026 archive, primary 2025 paper; archive indexed by university. | Initial inventory<br>2026-12-24 |
| **A05** PAIR | Data: documented<br>Code: not established | simulation data route documented<br>publisher_documented | not assessed<br>Raw download: no; execution: no | Lineage: —<br>Publisher names Figshare DOI; direct landing retrieval unsuccessful; extra scripts on request. | Initial inventory<br>2026-12-24 |
| **A06** MultiUAV-Plat | Data: documented<br>Code: documented | benchmark and platform release<br>landing_retrieved | not assessed<br>Raw download: no; execution: no | Lineage: —<br>Preprint; benchmark via GitHub release assets. | Initial inventory<br>2026-12-24 |
| **A07** Inspection benchmark | Data: documented<br>Code: documented | reconstructed benchmark and code<br>landing_retrieved | MIT (repository)<br>Raw download: no; execution: no | Lineage: —<br>Public synthetic data and run results; operational coordinates, original simulator, checkpoints and field logs restricted. | Initial inventory<br>2026-12-24 |
| **A08** Swarm-Steward v2 | Data: documented<br>Code: not established | benchmark result archive<br>landing_retrieved | not assessed<br>Raw download: no; execution: no | Lineage: Related but distinct SAR field extension A09<br>Simulated high-level coordination, not physical 500-UAV fleet. | Initial inventory<br>2026-12-24 |
| **A09** Swarm-Steward SAR | Data: documented<br>Code: not established | field summaries and manifests<br>primary_record_indexed | CC BY 4.0 data; AGPL-3.0 model weights<br>Raw download: no; execution: no | Lineage: Field extension to A08; separate data<br>2026 v1; twelve outdoor runs; source training images not redistributed; separate field extension; indexed Zenodo record lists files. | Initial inventory<br>2026-12-24 |
| **A10** mUDAI / FISR | Data: documented<br>Code: documented | Files or archive described by primary deposit<br>archive_listed | not assessed<br>Raw download: no; execution: no | Lineage: FISR paper 2026; data v1 2024<br>Images and maps are not necessarily a complete synchronized multi-agent trajectory log. | Extension<br>2026-12-24 |
| **A11** CoreSense Inspection Testbed | Data: documented<br>Code: documented | Files or archive described by primary deposit<br>archive_listed | CC BY 4.0 (data)<br>Raw download: no; execution: no | Lineage: —<br>Replay cannot establish a new planner's causal performance without execution; indoor testbed. | Extension<br>2026-12-24 |
| **A12** GVP-MREP | Data: not established<br>Code: documented | Repository or official project documented<br>repository_documented | not assessed<br>Raw download: no; execution: no | Lineage: —<br>Algorithm implementation; separate raw flight dataset not established. | Extension<br>2026-12-24 |
| **A13** TerraPlan / DARP-3D | Data: not established<br>Code: documented | Release route named by publication<br>paper_documented | not assessed<br>Raw download: no; execution: no | Lineage: Extension of 2D DARP<br>Formal MED paper and code; do not infer raw datasets or multi-UAV field fleet size. | Extension<br>2026-12-24 |
| **A14** CARIC baseline (2024 method) | Data: not established<br>Code: documented | Release route named by publication<br>paper_documented | not assessed<br>Raw download: no; execution: no | Lineage: Method reported in 2024; original CARIC challenge 2023; related A15<br>Not a new 2024 raw dataset; original benchmark not recounted. | Extension<br>2026-12-24 |
| **A15** ROS 2 CARIC | Data: not established<br>Code: documented | Repository or official project documented<br>repository_documented | not assessed<br>Raw download: no; execution: no | Lineage: ROS 2 port of earlier CARIC; distinct implementation A14<br>Not a separate new flight dataset; original scenario lineage retained. Dynamic POI discovery and assignment are not a demonstrated UAV-failure recovery test. | Extension<br>2026-12-24 |
| **A16** PANTHEON earthquake response | Data: documented<br>Code: not established | Files or archive described by primary deposit<br>archive_listed | ODbL 1.0 for road data; others verify<br>Raw download: no; execution: no | Lineage: EU PANTHEON project<br>Outputs only; unobserved regions excluded; no full counterfactual planner evaluation. | Extension<br>2026-12-24 |


### 3.2 Group B — evidence matrix


| ID / resource | Data / code route | Release scope / evidence | License / independent check | Lineage / limitations | Provenance |
| --- | --- | --- | --- | --- | --- |
| **B01** UAV3D | Data: documented<br>Code: documented | dataset and code reported<br>landing_retrieved | not assessed<br>Raw download: no; execution: no | Lineage: —<br>Project provides cloud-download links; archive contents not checked. | Initial inventory<br>2026-12-24 |
| **B02** U2UData | Data: documented<br>Code: documented | dataset and code reported<br>landing_retrieved | not assessed<br>Raw download: no; execution: no | Lineage: Predecessor of B05; do not pool overlapping lineage<br>Data download instructions; predecessor of U2UData+. | Initial inventory<br>2026-12-24 |
| **B03** M3OT | Data: documented<br>Code: not established | dataset archive indexed<br>primary_record_indexed | CC BY 4.0 (NLM catalog)<br>Raw download: no; execution: no | Lineage: —<br>NLM confirms Figshare deposit and license; direct DOI retrieval unsuccessful. | Initial inventory<br>2026-12-24 |
| **B04** AGC-Drive | Data: documented<br>Code: documented | partial release<br>landing_retrieved | not assessed<br>Raw download: no; execution: no | Lineage: —<br>Final paper: 350 scenes, 80k LiDAR, 360k images; repository lists LiDAR-only download, PNG coming soon, radar processing. Preprint counts differ. | Initial inventory<br>2026-12-24 |
| **B05** U2UData+ | Data: documented<br>Code: not established | dataset and platform documented<br>landing_retrieved | not assessed<br>Raw download: no; execution: no | Lineage: Extension of B02; avoid treating as independent samples<br>2026 final paper, 2025 preprint; extends U2UData. Code link not separately verified. | Initial inventory<br>2026-12-24 |
| **B06** FusionTrack / MDMOT | Data: documented<br>Code: documented | released UAV-V data<br>landing_retrieved | not assessed<br>Raw download: no; execution: no | Lineage: —<br>ECCV 2026; paper text via arXiv; count released annotated subset. | Initial inventory<br>2026-12-24 |
| **B07** AirCopBench | Data: documented<br>Code: documented | dataset and code reported<br>landing_retrieved | not assessed<br>Raw download: no; execution: no | Lineage: —<br>Repository lists June 2026 correction. VQA is not coverage. | Initial inventory<br>2026-12-24 |
| **B08** V2U4Real | Data: documented<br>Code: documented | dataset links and code reported<br>landing_retrieved | not assessed<br>Raw download: no; execution: no | Lineage: —<br>README reports July 2026 links; archive completeness not tested. | Initial inventory<br>2026-12-24 |
| **B09** Griffin | Data: documented<br>Code: documented | dataset and code reported<br>landing_retrieved | MIT (Hugging Face card)<br>Raw download: no; execution: no | Lineage: —<br>2025 v1 deposit and 2026 final AAAI publication; heterogeneous setting. | Initial inventory<br>2026-12-24 |
| **B10** AeroCollab3D / UCDNet | Data: documented<br>Code: documented | Repository or official project documented<br>repository_documented | not assessed<br>Raw download: no; execution: no | Lineage: 2024 online/preprint; final journal volume 63 (2025)<br>Dataset route via project; older comparison CoPerception-UAV not recounted; no coverage metric. | Extension<br>2026-12-24 |


### 3.3 Group C — evidence matrix


| ID / resource | Data / code route | Release scope / evidence | License / independent check | Lineage / limitations | Provenance |
| --- | --- | --- | --- | --- | --- |
| **C01** UWB cluster | Data: documented<br>Code: not established | dataset archive<br>landing_retrieved | not assessed<br>Raw download: no; execution: no | Lineage: —<br>Figshare landing resolves; prescribed formations and UWB measurements. | Initial inventory<br>2026-12-24 |
| **C02** OPENSWARM forestry | Data: documented<br>Code: not established | field dataset archive indexed<br>primary_record_indexed | not assessed<br>Raw download: no; execution: no | Lineage: Related research area C08; inspect overlap<br>Indexed Zenodo record describes collaborative forest mapping; direct retrieval limited. | Initial inventory<br>2026-12-24 |
| **C03** UAVIDS-2025 | Data: documented<br>Code: not established | network-flow dataset indexed<br>primary_record_indexed | CC BY 4.0 (Zenodo)<br>Raw download: no; execution: no | Lineage: —<br>Record indexed; direct open unsuccessful; network component only. | Initial inventory<br>2026-12-24 |
| **C04** MILUV | Data: documented<br>Code: documented | dataset and development kit documented<br>landing_retrieved | CC BY 4.0 data (NLM catalog)<br>Raw download: no; execution: no | Lineage: Deposit 2025; paper 2026<br>NLM indexes 2025 deposit; final article and devkit confirm link. | Initial inventory<br>2026-12-24 |
| **C05** CAS-MSRS | Data: documented<br>Code: not established | dataset download route<br>landing_retrieved | not assessed<br>Raw download: no; execution: no | Lineage: —<br>GitHub data landing links Baidu Netdisk; not algorithm code release. | Initial inventory<br>2026-12-24 |
| **C06** HERCULES | Data: documented<br>Code: documented | dataset and simulator code<br>landing_retrieved | not assessed<br>Raw download: no; execution: no | Lineage: Mixed aerial-ground system<br>Preprint; active mixed aerial-ground simulator and generated benchmark. | Initial inventory<br>2026-12-24 |
| **C07** FANET v2 | Data: documented<br>Code: not established | network scenario archive<br>landing_retrieved | not assessed<br>Raw download: no; execution: no | Lineage: —<br>Version 2 network traces; mission coupling needed. | Initial inventory<br>2026-12-24 |
| **C08** PoC2 forestry 9-UAV | Data: documented<br>Code: not established | Files or archive described by primary deposit<br>archive_listed | not assessed<br>Raw download: no; execution: no | Lineage: Related forestry research area C02; verify dataset intersection<br>No benchmark mission denominator established; separate archive from 2025 proof of concept. | Extension<br>2026-12-24 |
| **C09** AAU Multi-Agent UVDAR | Data: documented<br>Code: not established | Files or archive described by primary deposit<br>archive_listed | source-available noncommercial software terms; data verify<br>Raw download: no; execution: no | Lineage: —<br>Relative sensing, not area coverage; check data and software terms separately. | Extension<br>2026-12-24 |
| **C10** FAN-GHETS24 v2 | Data: documented<br>Code: not established | Files or archive described by primary deposit<br>archive_listed | not assessed<br>Raw download: no; execution: no | Lineage: v2 supersedes v1<br>Network-only defensive assessment; no realized coverage or flight geometry. | Extension<br>2026-12-24 |
| **C11** FANET UAV Simulation Artifact family | Data: documented<br>Code: documented | Files or archive described by primary deposit<br>archive_listed | not assessed<br>Raw download: no; execution: no | Lineage: Two related same-author deposits grouped conservatively<br>Not independent physical swarm data; routing simulation needs planner integration. | Extension<br>2026-12-24 |


### 3.4 Group D — evidence matrix


| ID / resource | Data / code route | Release scope / evidence | License / independent check | Lineage / limitations | Provenance |
| --- | --- | --- | --- | --- | --- |
| **D01** MVDRP instances | Data: documented<br>Code: not established | Files or archive described by primary deposit<br>archive_listed | not assessed<br>Raw download: no; execution: no | Lineage: Anonymous deposit v1<br>Heterogeneous logistics task, not area-sensing coverage; anonymous authorship. | Extension<br>2026-12-24 |
| **D02** MDRP-P | Data: documented<br>Code: not established | Files or archive described by primary deposit<br>archive_listed | CC BY 4.0<br>Raw download: no; execution: no | Lineage: Derived from CVRPLIB P-set<br>Not coverage footprints or actual drone telemetry; benchmark generation lineage. | Extension<br>2026-12-24 |
| **D03** Multi-visit drone pickup/delivery | Data: documented<br>Code: not established | Files or archive described by primary deposit<br>archive_listed | CC BY 4.0<br>Raw download: no; execution: no | Lineage: —<br>Routing constraint transfer only; not proof of cooperative aerial sensing. | Extension<br>2026-12-24 |


### 3.5 Group E — evidence matrix


| ID / resource | Data / code route | Release scope / evidence | License / independent check | Lineage / limitations | Provenance |
| --- | --- | --- | --- | --- | --- |
| **E01** OmniDrones | Data: not established<br>Code: documented | Repository or official project documented<br>repository_documented | not assessed<br>Raw download: no; execution: no | Lineage: 2023 initial release; 2024 peer-reviewed platform paper<br>Publication-in-window software, not a newly released 2024 dataset; coverage task must be supplied. | Extension<br>2026-12-24 |
| **E02** MuJoCo-Drones-Gym | Data: not established<br>Code: documented | Repository or official project documented<br>repository_documented | not assessed<br>Raw download: no; execution: no | Lineage: —<br>Preprint; no standardized area coverage benchmark established. | Extension<br>2026-12-24 |
| **E03** Aerial Gym Simulator | Data: not established<br>Code: documented | Release route named by publication<br>paper_documented | not assessed<br>Raw download: no; execution: no | Lineage: —<br>Parallel environments do not imply interacting drone fleets. | Extension<br>2026-12-24 |
| **E04** ESARBench | Data: documented<br>Code: not established | Release route named by publication<br>paper_documented | not assessed<br>Raw download: no; execution: no | Lineage: —<br>Single-agent capability; no verified multi-UAV coordination, resource files not downloaded. | Extension<br>2026-12-24 |
| **E05** Oxford Osprey | Data: documented<br>Code: not established | Repository or official project documented<br>repository_documented | not assessed<br>Raw download: no; execution: no | Lineage: —<br>Multi-session is not multi-UAV; use for geometry and SLAM calibration. | Extension<br>2026-12-24 |
| **E06** GrapeSLAM v2 | Data: documented<br>Code: not established | Files or archive described by primary deposit<br>archive_listed | not assessed<br>Raw download: no; execution: no | Lineage: v2 only; earlier v1 not counted<br>Manual single-UAV imagery; no cooperative trajectories. | Extension<br>2026-12-24 |
| **E07** PASTEL | Data: documented<br>Code: not established | Files or archive described by primary deposit<br>archive_listed | not assessed<br>Raw download: no; execution: no | Lineage: Excluded from paper core, now adjacent only<br>Multiple sensors do not mean multiple agents. | Extension<br>2026-12-24 |
| **E08** UAVScenes | Data: documented<br>Code: documented | Repository or official project documented<br>repository_documented | not assessed<br>Raw download: no; execution: no | Lineage: Extension of MARS-LVIG; original not counted separately<br>Not a new cooperative dataset; maintain split provenance. | Extension<br>2026-12-24 |
| **E09** AIResQ Benchmark | Data: documented<br>Code: not established | Primary repository indexed by an authoritative catalogue<br>primary_record_indexed | CC BY 4.0 (NLM catalog)<br>Raw download: no; execution: no | Lineage: —<br>Primary DOI indexed but direct retrieval not established; no mission trajectories. | Extension<br>2026-12-24 |
| **E10** Unicamp-UAV | Data: documented<br>Code: not established | Release route named by publication<br>paper_documented | not assessed<br>Raw download: no; execution: no | Lineage: 2025 online / 2026 final volume<br>Human detection supports sensing module but not coverage. | Extension<br>2026-12-24 |
| **E11** IDF_DS fixed-wing telemetry | Data: documented<br>Code: not established | Files or archive described by primary deposit<br>archive_listed | not assessed<br>Raw download: no; execution: no | Lineage: —<br>Not 240 simultaneous aircraft; suitable for dynamics/energy modeling only. | Extension<br>2026-12-24 |
| **E12** msuav500k | Data: documented<br>Code: not established | Files or archive described by primary deposit<br>archive_listed | verify original source-specific terms<br>Raw download: no; execution: no | Lineage: Aggregation; two deposits one family<br>Check overlap, original licenses and splits; not multi-agent trajectories. | Extension<br>2026-12-24 |
| **E13** Beyond Strong Baseline tracking | Data: documented<br>Code: not established | Files or archive described by primary deposit<br>archive_listed | verify source-video terms<br>Raw download: no; execution: no | Lineage: Train/test combined as one family<br>Not necessarily fresh captures; not evidence of interacting UAV planners. | Extension<br>2026-12-24 |


## 4. Native-task and benchmark suitability matrix (53 × 12 dimensions)

**D** = a directly addressed native task; **S** = supporting evidence for a downstream task; **—** = the dimension is not established in the reviewed documentation. These are reviewer-assigned suitability codes, not experimental performance scores. A resource may support multiple dimensions; task counts therefore must not be added as numbers of distinct datasets.

Coverage is coded D when an explicitly documented native task addresses region search/coverage, exploration or inspection completion; it does not require a measured area-coverage ratio. Adaptation is coded D for documented native dynamic planning/assignment or responses to changing observations, tasks or conditions; it does not necessarily indicate failure recovery. A resource is coded S when it informs a downstream evaluation without establishing a native evaluation of that dimension. For example, A06 is coded S for coverage because task-level validation does not establish a dedicated physical-coverage metric.


| Dimension | Direct native-task entries | Supporting entries | Not established |
| --- | --- | --- | --- |
| Coverage | 9 | 40 | 4 |
| Assignment | 6 | 8 | 39 |
| Adaptation | 5 | 5 | 43 |
| Inspection | 6 | 1 | 46 |
| Rescue | 5 | 0 | 48 |
| Navigation | 9 | 7 | 37 |
| Perception | 15 | 0 | 38 |
| Localization | 3 | 6 | 44 |
| Mapping | 8 | 7 | 38 |
| Network | 5 | 0 | 48 |
| Routing | 3 | 0 | 50 |
| Energy | 1 | 2 | 50 |


### 4.1 Group A — task applicability


| ID / resource | Cov. | Assign. | Adapt. | Inspect. | Rescue | Nav. | Percep. | Loc. | Map | Net. | Route | Energy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **A01** SOAR | **D** | — | — | **D** | — | — | — | — | S | — | — | — |
| **A02** Search-and-rescue ROI | **D** | — | — | — | **D** | — | — | — | — | — | — | — |
| **A03** Task allocation framework | S | **D** | **D** | — | — | — | — | — | — | — | — | — |
| **A04** SAREnv | **D** | — | — | — | **D** | — | — | — | — | — | — | — |
| **A05** PAIR | S | — | **D** | — | — | **D** | — | — | — | — | — | — |
| **A06** MultiUAV-Plat | S | **D** | **D** | — | — | — | — | — | — | — | — | — |
| **A07** Inspection benchmark | S | **D** | — | **D** | — | — | — | — | — | — | — | — |
| **A08** Swarm-Steward v2 | S | **D** | — | — | — | — | — | — | — | — | — | — |
| **A09** Swarm-Steward SAR | S | — | — | — | **D** | — | — | — | — | — | — | — |
| **A10** mUDAI / FISR | **D** | — | — | **D** | — | — | — | — | S | — | — | — |
| **A11** CoreSense Inspection Testbed | **D** | **D** | **D** | — | — | — | — | S | S | — | — | — |
| **A12** GVP-MREP | **D** | — | — | — | — | **D** | — | — | S | **D** | — | — |
| **A13** TerraPlan / DARP-3D | **D** | — | — | **D** | — | **D** | — | — | S | — | — | — |
| **A14** CARIC baseline (2024 method) | **D** | — | — | **D** | — | **D** | — | — | S | — | — | — |
| **A15** ROS 2 CARIC | **D** | **D** | **D** | **D** | — | **D** | — | — | S | — | — | — |
| **A16** PANTHEON earthquake response | S | — | — | — | **D** | — | — | — | — | — | — | — |


### 4.2 Group B — task applicability


| ID / resource | Cov. | Assign. | Adapt. | Inspect. | Rescue | Nav. | Percep. | Loc. | Map | Net. | Route | Energy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **B01** UAV3D | S | — | — | — | — | — | **D** | — | — | — | — | — |
| **B02** U2UData | S | — | — | — | — | — | **D** | — | — | — | — | — |
| **B03** M3OT | S | — | — | — | — | — | **D** | — | — | — | — | — |
| **B04** AGC-Drive | S | S | — | — | — | — | **D** | — | — | — | — | — |
| **B05** U2UData+ | S | S | — | — | — | — | **D** | — | — | — | — | — |
| **B06** FusionTrack / MDMOT | S | — | — | — | — | — | **D** | — | — | — | — | — |
| **B07** AirCopBench | S | S | — | — | — | — | **D** | — | — | — | — | — |
| **B08** V2U4Real | S | S | — | — | — | — | **D** | — | — | — | — | — |
| **B09** Griffin | S | S | — | — | — | — | **D** | — | — | — | — | — |
| **B10** AeroCollab3D / UCDNet | S | — | — | — | — | — | **D** | — | — | — | — | — |


### 4.3 Group C — task applicability


| ID / resource | Cov. | Assign. | Adapt. | Inspect. | Rescue | Nav. | Percep. | Loc. | Map | Net. | Route | Energy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **C01** UWB cluster | S | — | — | — | — | S | — | **D** | — | — | — | — |
| **C02** OPENSWARM forestry | S | — | — | — | — | S | — | — | **D** | — | — | — |
| **C03** UAVIDS-2025 | S | — | S | — | — | — | — | — | — | **D** | — | — |
| **C04** MILUV | S | — | — | — | — | S | — | **D** | — | — | — | — |
| **C05** CAS-MSRS | S | — | — | — | — | S | — | — | **D** | — | — | — |
| **C06** HERCULES | S | — | — | — | — | S | — | — | **D** | — | — | — |
| **C07** FANET v2 | S | — | S | — | — | — | — | — | — | **D** | — | — |
| **C08** PoC2 forestry 9-UAV | S | — | S | — | — | S | — | S | **D** | — | — | — |
| **C09** AAU Multi-Agent UVDAR | S | — | — | — | — | S | — | **D** | — | — | — | — |
| **C10** FAN-GHETS24 v2 | S | — | S | — | — | — | — | — | — | **D** | — | — |
| **C11** FANET UAV Simulation Artifact family | S | — | S | — | — | — | — | — | — | **D** | — | — |


### 4.4 Group D — task applicability


| ID / resource | Cov. | Assign. | Adapt. | Inspect. | Rescue | Nav. | Percep. | Loc. | Map | Net. | Route | Energy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **D01** MVDRP instances | — | S | — | S | — | — | — | — | — | — | **D** | — |
| **D02** MDRP-P | — | S | — | — | — | — | — | — | — | — | **D** | S |
| **D03** Multi-visit drone pickup/delivery | — | S | — | — | — | — | — | — | — | — | **D** | S |


### 4.5 Group E — task applicability


| ID / resource | Cov. | Assign. | Adapt. | Inspect. | Rescue | Nav. | Percep. | Loc. | Map | Net. | Route | Energy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **E01** OmniDrones | S | — | — | — | — | **D** | — | — | — | — | — | — |
| **E02** MuJoCo-Drones-Gym | S | — | — | — | — | **D** | — | — | — | — | — | — |
| **E03** Aerial Gym Simulator | S | — | — | — | — | **D** | — | — | — | — | — | — |
| **E04** ESARBench | S | — | — | — | **D** | — | — | — | — | — | — | — |
| **E05** Oxford Osprey | S | — | — | — | — | — | — | S | **D** | — | — | — |
| **E06** GrapeSLAM v2 | S | — | — | — | — | — | — | S | **D** | — | — | — |
| **E07** PASTEL | S | — | — | — | — | — | — | S | **D** | — | — | — |
| **E08** UAVScenes | S | — | — | — | — | — | **D** | S | **D** | — | — | — |
| **E09** AIResQ Benchmark | S | — | — | — | — | — | **D** | — | — | — | — | — |
| **E10** Unicamp-UAV | S | — | — | — | — | — | **D** | — | — | — | — | — |
| **E11** IDF_DS fixed-wing telemetry | — | — | — | — | — | **D** | — | — | — | — | — | **D** |
| **E12** msuav500k | S | — | — | — | — | — | **D** | — | — | — | — | — |
| **E13** Beyond Strong Baseline tracking | S | — | — | — | — | — | **D** | — | — | — | — | — |


### 4.6 Suggested resource-specific evaluation metrics

The following metrics are recommendations, not reported experimental results.


| Resource ID | Recommended metrics | Source |
| --- | --- | --- |
| **A01** SOAR | Reconstruction F-score; time; exploration completeness | [Primary evidence](https://arxiv.org/abs/2409.02738) |
| **A02** Search-and-rescue ROI | Planned footprint union; path length; allocation balance | [Primary evidence](https://doi.org/10.5281/zenodo.16038089) |
| **A03** Task allocation framework | Task success; reallocation latency; computation time | [Primary evidence](https://www.mdpi.com/2504-446x/9/8/530) |
| **A04** SAREnv | Search probability; time; area coverage | [Primary evidence](https://research-information.bris.ac.uk/en/publications/sarenv-an-open-source-dataset-and-benchmark-tool-for-informed-wil/) |
| **A05** PAIR | Goal completion; collision; travel time | [Primary evidence](https://www.mdpi.com/2504-446x/10/1/58) |
| **A06** MultiUAV-Plat | Task pass rate; validation checks; resource balance | [Primary evidence](https://doi.org/10.48550/arXiv.2606.31073) |
| **A07** Inspection benchmark | Task success; deadline violations; completion time | [Primary evidence](https://link.springer.com/article/10.1007/s10791-026-10675-z) |
| **A08** Swarm-Steward v2 | Task success; scaling latency; cost | [Primary evidence](https://doi.org/10.5281/zenodo.19737360) |
| **A09** Swarm-Steward SAR | Mission time; detection recall; task outcome | [Primary evidence](https://doi.org/10.5281/zenodo.20643214) |
| **A10** mUDAI / FISR | Region completion; time; image quality; energy | [Primary evidence](https://zenodo.org/records/13866483) |
| **A11** CoreSense Inspection Testbed | Completion; reassignment latency; trajectory error; time | [Primary evidence](https://zenodo.org/records/23243295) |
| **A12** GVP-MREP | Exploration completion; communication volume; time | [Primary evidence](https://arxiv.org/abs/2408.05808) |
| **A13** TerraPlan / DARP-3D | Surface coverage; reconstruction completeness; distance | [Published source](https://doi.org/10.1109/MED64031.2025.11073484) |
| **A14** CARIC baseline (2024 method) | Inspection coverage; completion time; allocation balance | [Published source](https://doi.org/10.1109/ICCA62789.2024.10591842) |
| **A15** ROS 2 CARIC | Scoring mission time; inspection quality; workload balance | [Primary evidence](https://shadow.merl.com/research/downloads/ros2_caric) |
| **A16** PANTHEON earthquake response | Observed area; assessment rate; missing-region rate | [Primary evidence](https://zenodo.org/records/17903051) |
| **B01** UAV3D | 3D detection mAP; tracking | [Primary evidence](https://papers.nips.cc/paper_files/paper/2024/hash/643ea9b3843bd8f525ad8801437a2022-Abstract-Datasets_and_Benchmarks_Track.html) |
| **B02** U2UData | Detection mAP; tracking | [Primary evidence](https://doi.org/10.1145/3664647.3681151) |
| **B03** M3OT | Detection and tracking metrics | [Primary evidence](https://www.nature.com/articles/s41597-025-06204-0) |
| **B04** AGC-Drive | 3D detection and tracking; fusion robustness | [Primary evidence](https://papers.neurips.cc/paper_files/paper/2025/hash/910ac01a3e5c5e7e67d64f23c0e1a740-Abstract-Datasets_and_Benchmarks_Track.html) |
| **B05** U2UData+ | Tracking; detection; association | [Primary evidence](https://doi.org/10.1609/aaai.v40i3.37158) |
| **B06** FusionTrack / MDMOT | Multi-object tracking; ID association | [Primary evidence](https://arxiv.org/abs/2505.18727) |
| **B07** AirCopBench | QA accuracy and reasoning reliability | [Primary evidence](https://doi.org/10.1609/aaai.v40i2.37126) |
| **B08** V2U4Real | 3D detection; tracking and fusion | [Primary evidence](https://openaccess.thecvf.com/content/CVPR2026/papers/Li_V2U4Real_A_Real-world_Large-scale_Dataset_for_Vehicle-to-UAV_Cooperative_Perception_CVPR_2026_paper.pdf) |
| **B09** Griffin | Detection; tracking; robustness | [Primary evidence](https://dblp.org/rec/conf/aaai/WangCZZHYZHXW26) |
| **B10** AeroCollab3D / UCDNet | 3D mAP; localization error | [Primary evidence](https://ieeexplore.ieee.org/document/10802930/) |
| **C01** UWB cluster | Ranging error; pose RMSE | [Primary evidence](https://doi.org/10.1038/s41597-025-04808-0) |
| **C02** OPENSWARM forestry | Map agreement; localization error | [Primary evidence](https://doi.org/10.3390/drones9020080) |
| **C03** UAVIDS-2025 | Defensive classification; false positives | [Primary evidence](https://doi.org/10.1109/CNS66487.2025.11194990) |
| **C04** MILUV | Absolute and relative pose RMSE | [Primary evidence](https://pmc.ncbi.nlm.nih.gov/articles/PMC13552925/) |
| **C05** CAS-MSRS | Map completeness; reconstruction error | [Primary evidence](https://doi.org/10.1016/j.jag.2026.105387) |
| **C06** HERCULES | Map and pose accuracy; exploration | [Primary evidence](https://doi.org/10.48550/arXiv.2606.22756) |
| **C07** FANET v2 | Delivery, delay, continuity | [Primary evidence](https://doi.org/10.5281/zenodo.19373220) |
| **C08** PoC2 forestry 9-UAV | Pose error; map completeness; path tracking; connectivity | [Primary evidence](https://zenodo.org/records/20378479) |
| **C09** AAU Multi-Agent UVDAR | Relative-position RMSE; association availability | [Primary evidence](https://zenodo.org/records/13768604) |
| **C10** FAN-GHETS24 v2 | Classification F1; false positives; network continuity | [Primary evidence](https://zenodo.org/records/13692267) |
| **C11** FANET UAV Simulation Artifact family | Packet delivery; delay; connectivity; traffic volume | [Primary evidence](https://zenodo.org/records/20369732) |
| **D01** MVDRP instances | Makespan; path cost; task allocation; energy | [Primary evidence](https://zenodo.org/records/22784576) |
| **D02** MDRP-P | Route cost; energy; feasibility | [Primary evidence](https://data.mendeley.com/datasets/ygxgwrfmvp/1) |
| **D03** Multi-visit drone pickup/delivery | Feasibility; lateness; makespan | [Primary evidence](https://data.mendeley.com/datasets/2przkb88h2/1) |
| **E01** OmniDrones | Control success; collisions; training throughput | [Primary evidence](https://ieeexplore.ieee.org/document/10409589/) |
| **E02** MuJoCo-Drones-Gym | Tracking error; safety; step throughput | [Primary evidence](https://arxiv.org/abs/2606.08039) |
| **E03** Aerial Gym Simulator | Navigation success; collision rate; runtime | [Published source](https://doi.org/10.1109/LRA.2025.3548507) |
| **E04** ESARBench | Rescue task success; observation accuracy; time | [Primary evidence](https://arxiv.org/abs/2605.01371) |
| **E05** Oxford Osprey | Map completeness; reconstruction accuracy; pose error | [Primary evidence](https://dynamic.robots.ox.ac.uk/datasets/oxford-osprey/) |
| **E06** GrapeSLAM v2 | Pose error; 3D reconstruction; tracking | [Primary evidence](https://zenodo.org/records/14979685) |
| **E07** PASTEL | Localization robustness; map accuracy | [Primary evidence](https://zenodo.org/records/14796964) |
| **E08** UAVScenes | mIoU; depth and localization error | [Primary evidence](https://github.com/sijieaaa/UAVScenes) |
| **E09** AIResQ Benchmark | Detection recall; precision | [Primary evidence](https://datasetcatalog.nlm.nih.gov/dataset?q=0001989943) |
| **E10** Unicamp-UAV | Person detection recall; AP | [Primary evidence](https://doi.org/10.1016/j.isprsjprs.2025.10.026) |
| **E11** IDF_DS fixed-wing telemetry | Tracking RMSE; power and energy; flight time | [Primary evidence](https://zenodo.org/records/16992976) |
| **E12** msuav500k | Calibration consistency; segmentation; sensing accuracy | [Primary evidence](https://zenodo.org/records/16743975) |
| **E13** Beyond Strong Baseline tracking | Tracking metrics; generalization | [Primary evidence](https://zenodo.org/records/15853476) |


## 5. Source-reported quantitative evidence

Reported data scales and results retain their original units and conditions. Do not pool incomparable metrics or interpret them as reproduced measurements.


### 5.1 Extracted resource-scale facts (35 records)


| Resource | Quantity | Value | Unit | Scope / condition | Source |
| --- | --- | --- | --- | --- | --- |
| A10 | archive_size | 5.6 | GB | mUDAI dataset v1 compressed archive | [mudai_data2024](https://zenodo.org/records/13866483) |
| A10 | experiment_sites | 2 | sites | Small and large field experimental sites | [mudai_data2024](https://zenodo.org/records/13866483) |
| A11 | fleet_size | 3 | UAVs | Real inspection testbed | [coresense2026](https://zenodo.org/records/23243295) |
| A11 | archive_size | 478 | MB | Total three listed archive files | [coresense2026](https://zenodo.org/records/23243295) |
| A11 | archive_count | 3 | files | Nominal and failure ROSbag archives | [coresense2026](https://zenodo.org/records/23243295) |
| A15 | scenario_count | 2 | scenarios | Inspection evaluation described by MERL | [ros2caric2026](https://shadow.merl.com/research/downloads/ros2_caric) |
| C08 | fleet_size | 9 | UAVs | Real forest deployment | [poc2_2026](https://zenodo.org/records/20378479) |
| C08 | archive_size | 21.8 | GB | Listed dataset archive total | [poc2_2026](https://zenodo.org/records/20378479) |
| C09 | fleet_size | 3 | UAVs | Indoor F450 measurements | [uvdar2024](https://zenodo.org/records/13768604) |
| C11 | archive_size | 120.8 | kB | FANET simulation artifact ZIP, not all related files | [fanetartifact2026](https://zenodo.org/records/20369732) |
| D01 | instance_count | 90 | instances | Vessel-drone collaborative routing benchmark | [mvdrp2026](https://zenodo.org/records/22784576) |
| D01 | coordinate_count | 174 | turbines | Source offshore wind farm coordinates, not each instance size | [mvdrp2026](https://zenodo.org/records/22784576) |
| D02 | archive_size | 15.9 | kB | MDRP.rar archive | [mdrpp2026](https://data.mendeley.com/datasets/ygxgwrfmvp/1) |
| D03 | archive_size | 53.6 | kB | Small-instance archive | [pickup2026](https://data.mendeley.com/datasets/2przkb88h2/1) |
| D03 | archive_size | 444 | kB | Large-instance archive | [pickup2026](https://data.mendeley.com/datasets/2przkb88h2/1) |
| E01 | model_count | 4 | drone models | Published platform capability | [omnidrones2024](https://ieeexplore.ieee.org/document/10409589/) |
| E01 | sensor_type_count | 5 | sensor modalities | Published platform capability | [omnidrones2024](https://ieeexplore.ieee.org/document/10409589/) |
| E02 | task_environment_count | 7 | environments | Repository describes seven task environments | [mujocodrones2026](https://github.com/tau-intelligence/MuJoCo-drones-gym) |
| E04 | task_count | 600 | tasks | Individual-UAV rescue tasks, paper-reported | [esarbench2026](https://arxiv.org/abs/2605.01371) |
| E04 | environment_count | 4 | environments | GIS-derived simulation worlds | [esarbench2026](https://arxiv.org/abs/2605.01371) |
| E05 | site_count | 3 | sites | Single aircraft multi-session surveys | [osprey2024](https://dynamic.robots.ox.ac.uk/datasets/oxford-osprey/) |
| E05 | survey_area | 2528 | m² | Sum reported by project, not comparative coverage ratio | [osprey2024](https://dynamic.robots.ox.ac.uk/datasets/oxford-osprey/) |
| E06 | video_count | 24 | videos | Individual RGB flights | [grapeslam2025](https://zenodo.org/records/14979685) |
| E06 | archive_size | 40.4 | GB | Listed v2 files | [grapeslam2025](https://zenodo.org/records/14979685) |
| E07 | sensor_type_count | 3 | LiDAR types | Three sensors on one robot | [pastel2025](https://zenodo.org/records/14796964) |
| E09 | image_count | 1988 | images | NLM-indexed AIResQ benchmark | [airesq2025](https://datasetcatalog.nlm.nih.gov/dataset?q=0001989943) |
| E10 | image_count | 6500 | images | Dataset images; paper reported | [unicamp2026](https://www.sciencedirect.com/science/article/pii/S0924271625004149) |
| E10 | labelled_image_count | 6000 | images | Images containing labeled people | [unicamp2026](https://www.sciencedirect.com/science/article/pii/S0924271625004149) |
| E11 | flight_count | 240 | flights | Sequential fixed-wing telemetry runs | [idf2025](https://zenodo.org/records/16992976) |
| E11 | circuit_count | 2 | circuits | Outdoor circuit types | [idf2025](https://zenodo.org/records/16992976) |
| E12 | image_count | 598300 | images | Curated image count; may share original sources | [msuav2025](https://zenodo.org/records/16743975) |
| E12 | archive_size | 185 | GB | Processed data size, not ZIP size | [msuav2025](https://zenodo.org/records/16743975) |
| E13 | source_training_videos | 200 | videos | Publicly released source videos curated for training | [bsbtrain2025](https://zenodo.org/records/15853476) |
| C10 | archive_size | 18.6 | GB | Listed multi-part network simulation files | [fanghets2024](https://zenodo.org/records/13692267) |
| E10 | annotation_count | 58555 | instances | Manually labeled human instances | [unicamp2026](https://www.sciencedirect.com/science/article/pii/S0924271625004149) |


### 5.2 Representative source-reported performance comparisons (8 records cited in the current manuscript)


| Resource | Evaluation setting | Published outcomes | Interpretation / limitation | Source |
| --- | --- | --- | --- | --- |
| SOAR | Four UAVs; two simulated reconstruction scenes | Reconstruction F-score: 93.2% vs. 85.2% (Multi-EE) in Sydney; 90.1% vs. 87.9% in Pisa | Same scene; reconstruction quality, not a field coverage rate. | [soar2024](https://arxiv.org/abs/2409.02738) |
| M3OT | ByteTrack; validation data from two UAVs | HOTA: RGB 37.7%, 36.0%; infrared 34.9%, 43.5% | Modality and viewpoint affect tracking; not planning success. | [m3ot2025](https://www.nature.com/articles/s41597-025-06204-0) |
| PAIR | Nine simulated navigation cases; nine UAVs | PSO and PAIR: 100% success; mean travel time 214.3 ± 69.3 vs. 207.8 ± 67.8 s | Same success denominator; descriptive comparison, not a test of statistical significance. | [taher2026](https://www.mdpi.com/2504-446x/10/1/58) |
| MultiUAV-Plat | 75 sessions; 1,500 tasks | Agent4Drone: 57.9%; ReAct: 30.6% task pass rate | Preprint; software task completion, not flight reliability. | [multiuavplat2026](https://doi.org/10.48550/arXiv.2606.31073) |
| Inspection | Reconstructed scheduling and controller benchmark | IPSO mean fitness 4.8% lower than PSO; dual-stream MAPPO success 89.3%±10.1% | Separate scheduling and controller metrics. | [zheng2026](https://link.springer.com/article/10.1007/s10791-026-10675-z) |
| CAS-MSRS | Four real-world mapping datasets | Absolute pose error: 0.21–0.70 m | Localization accuracy, not physical coverage. | [msrs2026](https://doi.org/10.1016/j.jag.2026.105387) |
| AirCopBench | 40 multimodal language models | Best model trailed human performance by 24.38%, as reported | Collaborative reasoning, not mission completion. | [aircop2026](https://doi.org/10.1609/aaai.v40i2.37126) |
| UCDNet | AeroCollab3D and CoPerception-UAVs, respective detection experiments | Reported mAP gains of 4.7% and 10% over baseline | Perception gains, not area coverage; percentage convention as stated by paper. | [ucdnet2024](https://ieeexplore.ieee.org/document/10802930/) |


The ninth comparison from the previous catalog edition (emergency-rescue MAPPO) is excluded from the current comparative analysis. Its bibliographic record and historical URL association remain only for provenance.


## 6. Complete literature, dataset and software source index (87 catalog records + 17 contextual references)

The original catalog contains 87 source records, including 64 cited in the current bibliography and 23 retained for supplementary or historical evidence. The 17 additional contextual references bring the bibliography to 81 entries. The catalog includes papers, preprints, data deposits and software records; it is not a list of 87 peer-reviewed articles. **Cited [n]** identifies the current reference number. Catalog-only records are not current manuscript citations. The original source route is preserved alongside current publication metadata.

### 6.1 2024 — 15 catalog source records (13 cited)

| Citation key / status | Title / authors | Venue / publication details | Source / DOI | Resource IDs / role |
| --- | --- | --- | --- | --- |
| `ghauri2024`<br>**Catalog only — not cited** | **A Review of Multi-UAV Task Allocation Algorithms for a Search and Rescue Scenario**<br>Ghauri, Sajjad A. and Sarfraz, Mubashar and Qamar, Rahim Ali and Sohail, Muhammad Farhan and Khan, Sheraz Alam | Journal of Sensor and Actuator Networks · 2024<br>journal article | [Catalog source](https://doi.org/10.3390/jsan13050047)<br>DOI: [10.3390/jsan13050047](https://doi.org/10.3390/jsan13050047) | —<br>related review |
| `guven2024`<br>**Cited [46]** | **Multi-objective path planning for multi-UAV connectivity and area coverage**<br>Güven, İslam and Yanmaz, Evşen | Ad Hoc Networks · 2024 · vol. 160, pp. 103520<br>article | [Catalog source](https://doi.org/10.1016/j.adhoc.2024.103520)<br>DOI: [10.1016/j.adhoc.2024.103520](https://doi.org/10.1016/j.adhoc.2024.103520) | —<br>method context |
| `soar2024`<br>**Cited [30]** | **SOAR: Simultaneous Exploration and Photographing with Heterogeneous UAVs for Fast Autonomous Reconstruction**<br>Zhang, Mingjie and Feng, Chen and Li, Zengzhi and Zheng, Guiyong and Luo, Yiming and Wang, Zhu and Zhou, Jinni and Shen, Shaojie and Zhou, Boyu | 2024 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS) · 2024, pp. 10975–10982<br>inproceedings | [Catalog source](https://arxiv.org/abs/2409.02738)<br>[Current publication/source](https://doi.org/10.1109/IROS58592.2024.10801474)<br>DOI: [10.1109/IROS58592.2024.10801474](https://doi.org/10.1109/IROS58592.2024.10801474) | A01<br>resource evidence |
| `uav3d2024`<br>**Cited [52]** | **UAV3D: A Large-scale 3D Perception Benchmark for Unmanned Aerial Vehicles**<br>Ye, Hui and Sunderraman, Rajshekhar and Ji, Shihao | Advances in Neural Information Processing Systems · 2024 · vol. 37<br>inproceedings | [Catalog source](https://papers.nips.cc/paper_files/paper/2024/hash/643ea9b3843bd8f525ad8801437a2022-Abstract-Datasets_and_Benchmarks_Track.html)<br>[Current publication/source](https://doi.org/10.52202/079017-1760)<br>DOI: [10.52202/079017-1760](https://doi.org/10.52202/079017-1760) | B01<br>resource evidence |
| `u2udata2024`<br>**Cited [53]** | **U2UData: A Large-scale Cooperative Perception Dataset for Swarm UAVs Autonomous Flight**<br>Feng, Tongtong and Wang, Xin and Han, Feilin and Zhang, Leping and Zhu, Wenwu | 32nd ACM International Conference on Multimedia · 2024, pp. 7600–7608<br>inproceedings | [Catalog source](https://doi.org/10.1145/3664647.3681151)<br>DOI: [10.1145/3664647.3681151](https://doi.org/10.1145/3664647.3681151) | B02<br>resource evidence |
| `mudai_data2024`<br>**Cited [23]** | **Beyond Coverage Path Planning: Can UAV Swarms Perfect Scattered Regions Inspections? - Data Collected and Presented for the Experiments**<br>Gkelios, Socratis and Apostolidis, Savvas and Kapoutsis, Pavlos and Kapoutsis, Athanasios and Kosmatopoulos, Elias | Zenodo, dataset · 2024<br>misc | [Catalog source](https://zenodo.org/records/13866483)<br>[Current publication/source](https://doi.org/10.5281/zenodo.13866483)<br>DOI: [10.5281/zenodo.13866483](https://doi.org/10.5281/zenodo.13866483) | A10<br>field dataset |
| `gvpmrep2024`<br>**Cited [41]** | **Fast and Communication-Efficient Multi-UAV Exploration Via Voronoi Partition on Dynamic Topological Graph**<br>Dong, Qianli and Xi, Haobo and Zhang, Shiyong and Bi, Qingchen and Li, Tianyi and Wang, Ziyu and Zhang, Xuebo | 2024 IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS) · 2024, pp. 14063–14070<br>inproceedings | [Catalog source](https://arxiv.org/abs/2408.05808)<br>[Current publication/source](https://doi.org/10.1109/IROS58592.2024.10801613)<br>DOI: [10.1109/IROS58592.2024.10801613](https://doi.org/10.1109/IROS58592.2024.10801613) | A12<br>planner code |
| `caricbaseline2024`<br>**Cited [25]** | **A Cost-Effective Cooperative Exploration and Inspection Strategy for Heterogeneous Aerial System**<br>Xu, Xinhang and Cao, Muqing and Yuan, Shenghai and Nguyen, Thien Hoang and Nguyen, Thien-Minh and Xie, Lihua | 2024 IEEE 18th International Conference on Control and Automation (ICCA) · 2024, pp. 673–678<br>inproceedings | [Catalog source](https://arxiv.org/abs/2403.01225)<br>[Current publication/source](https://doi.org/10.1109/ICCA62789.2024.10591842)<br>DOI: [10.1109/ICCA62789.2024.10591842](https://doi.org/10.1109/ICCA62789.2024.10591842) | A14<br>planner code |
| `uvdar2024`<br>**Cited [61]** | **AAU Multi Agent UVDAR Dataset**<br>Jung, Roland and Horyna, Jiri and Saska, Martin and Weiss, Stephan | Zenodo, dataset · 2024<br>misc | [Catalog source](https://zenodo.org/records/13768604)<br>[Current publication/source](https://doi.org/10.5281/zenodo.13768604)<br>DOI: [10.5281/zenodo.13768604](https://doi.org/10.5281/zenodo.13768604) | C09<br>cooperative localization |
| `fanghets2024`<br>**Cited [69]** | **FAN-GHETS24: A Flying Ad Hoc Network Dataset for Early Time Series Classification of Grey Hole Attacks**<br>Hutchins, Charles and Aniello, Leonardo and Gerding, Enrico and Halak, Basel | Zenodo, dataset · 2024<br>misc | [Catalog source](https://zenodo.org/records/13692267)<br>[Current publication/source](https://doi.org/10.5281/zenodo.13692267)<br>DOI: [10.5281/zenodo.13692267](https://doi.org/10.5281/zenodo.13692267) | C10<br>network reliability data |
| `omnidrones2024`<br>**Cited [75]** | **OmniDrones: An Efficient and Flexible Platform for Reinforcement Learning in Drone Control**<br>Xu, Botian and Gao, Feng and Yu, Chao and Zhang, Ruize and Wu, Yi and Wang, Yu | IEEE Robotics and Automation Letters · 2024 · vol. 9, no. 3, pp. 2838–2844<br>article | [Catalog source](https://ieeexplore.ieee.org/document/10409589/)<br>[Current publication/source](https://doi.org/10.1109/LRA.2024.3356168)<br>DOI: [10.1109/LRA.2024.3356168](https://doi.org/10.1109/LRA.2024.3356168) | E01<br>simulation software |
| `osprey2024`<br>**Cited [79]** | **Osprey: Multi-Session Autonomous Aerial Mapping with LiDAR-based SLAM and Next Best View Planning**<br>Border, Rowan and Chebrolu, Nived and Tao, Yifu and Gammell, Jonathan D. and Fallon, Maurice | IEEE Transactions on Field Robotics · 2024 · vol. 1, pp. 113–130<br>article | [Catalog source](https://dynamic.robots.ox.ac.uk/datasets/oxford-osprey/)<br>[Current publication/source](https://doi.org/10.1109/TFR.2024.3432031)<br>DOI: [10.1109/TFR.2024.3432031](https://doi.org/10.1109/TFR.2024.3432031) | E05<br>single-aircraft dataset |
| `replanning2024`<br>**Cited [11]** | **A multi-UAV system for coverage path planning applications with in-flight re-planning capabilities**<br>Luna, Marco Andres and Molina, Martin and Da-Silva-Gomez, Rodrigo and Melero-Deza, Javier and Arias-Perez, Pedro and Campoy, Pascual | Journal of Field Robotics · 2024 · vol. 41, no. 5, pp. 1480–1497<br>article | [Catalog source](https://doi.org/10.1002/rob.22342)<br>DOI: [10.1002/rob.22342](https://doi.org/10.1002/rob.22342) | —<br>method-only |
| `fdsac2024`<br>**Cited [50]** | **A deep reinforcement learning based distributed multi-UAV dynamic area coverage algorithm for complex environment**<br>Xiao, Jian and Yuan, Guohui and Xue, Yuxi and He, Jinhui and Wang, Yaoting and Zou, Yuanjiang and Wang, Zhuoran | Neurocomputing · 2024 · vol. 595, pp. 127904<br>article | [Catalog source](https://doi.org/10.1016/j.neucom.2024.127904)<br>DOI: [10.1016/j.neucom.2024.127904](https://doi.org/10.1016/j.neucom.2024.127904) | —<br>method-only |
| `voronoiattention2024`<br>**Catalog only — not cited** | **Multi-UAV Area Coverage Track Planning Based on the Voronoi Graph and Attention Mechanism**<br>Wang, Jubo; Wang, Ruixin | Applied Sciences · 2024<br>journal article | [Catalog source](https://www.mdpi.com/2076-3417/14/17/7844)<br>DOI: [10.3390/app14177844](https://doi.org/10.3390/app14177844) | —<br>method-only |

### 6.2 2025 — 32 catalog source records (20 cited)

| Citation key / status | Title / authors | Venue / publication details | Source / DOI | Resource IDs / role |
| --- | --- | --- | --- | --- |
| `rahman2025`<br>**Catalog only — not cited** | **A Survey on Multi-UAV Path Planning: Classification, Algorithms, Open Research Problems, and Future Directions**<br>Rahman, Mamunur and Sarkar, Nurul I. and Lutui, Raymond | Drones · 2025<br>journal article | [Catalog source](https://doi.org/10.3390/drones9040263)<br>DOI: [10.3390/drones9040263](https://doi.org/10.3390/drones9040263) | —<br>related review |
| `alqefari2025`<br>**Catalog only — not cited** | **Multi-UAV Task Assignment in Dynamic Environments: Current Trends and Future Directions**<br>Alqefari, Shahad and Menai, Mohamed El Bachir | Drones · 2025<br>journal article | [Catalog source](https://doi.org/10.3390/drones9010075)<br>DOI: [10.3390/drones9010075](https://doi.org/10.3390/drones9010075) | —<br>related review |
| `kumari2025`<br>**Cited [47]** | **Multi-UAV path planning for connectivity-based sweep coverage**<br>Kumari, Survi and Srirangarajan, Seshan | Ad Hoc Networks · 2025 · vol. 178, pp. 103966<br>article | [Catalog source](https://doi.org/10.1016/j.adhoc.2025.103966)<br>DOI: [10.1016/j.adhoc.2025.103966](https://doi.org/10.1016/j.adhoc.2025.103966) | —<br>method context |
| `song2025alloc`<br>**Cited [32]** | **Comparative Analysis of Centralized and Distributed Multi-UAV Task Allocation Algorithms: A Unified Evaluation Framework**<br>Song, Yunze and Ma, Zhexuan and Chen, Nuo and Zhou, Shenghao and Srigrarom, Sutthiphong | Drones · 2025 · vol. 9, no. 8, pp. 530<br>article | [Catalog source](https://www.mdpi.com/2504-446x/9/8/530)<br>[Current publication/source](https://doi.org/10.3390/drones9080530)<br>DOI: [10.3390/drones9080530](https://doi.org/10.3390/drones9080530) | A03<br>resource evidence |
| `sarenv2025paper`<br>**Cited [29]** | **SAREnv: An Open-Source Dataset and Benchmark Tool for Informed Wilderness Search and Rescue Using UAVs**<br>Gr\ontved, Kasper Andreas R\omer and Jarabo-Peñas, Alejandro and Reid, Sid and Rolland, Edouard George Alain and Watson, Matthew and Richards, Arthur and Bullock, Steve and Christensen, Anders Lyhne | Drones · 2025 · vol. 9, no. 9, pp. 628<br>article | [Catalog source](https://research-information.bris.ac.uk/en/publications/sarenv-an-open-source-dataset-and-benchmark-tool-for-informed-wil/)<br>[Current publication/source](https://doi.org/10.3390/drones9090628)<br>DOI: [10.3390/drones9090628](https://doi.org/10.3390/drones9090628) | A04<br>resource evidence |
| `m3ot2025`<br>**Cited [10]** | **M3OT: A Multi-Drone Multi-Modality dataset for Multi-Object Tracking**<br>Nie, Zhihao and Xue, Luyi and Fang, Zhenyu and Ren, Jinchang and Wei, Yufeng and Zheng, Jiangbin | Scientific Data · 2025 · vol. 12, pp. 1927<br>article | [Catalog source](https://www.nature.com/articles/s41597-025-06204-0)<br>[Current publication/source](https://doi.org/10.1038/s41597-025-06204-0)<br>DOI: [10.1038/s41597-025-06204-0](https://doi.org/10.1038/s41597-025-06204-0) | B03<br>resource evidence |
| `miluvdata2025`<br>**Cited [22]** | **MILUV: A Multi-UAV Indoor Localization dataset with UWB and Vision**<br>Ahmed, Syed Shabbir and Cossette, Charles and Dahdah, Nicholas and Forbes, James Richard and Le Ny, Jerome and Shalaby, Mohammed | Figshare · 2025<br>misc | [Catalog source](https://doi.org/10.25452/figshare.plus.28386041.v1)<br>DOI: [10.25452/figshare.plus.28386041.v1](https://doi.org/10.25452/figshare.plus.28386041.v1) | C04<br>resource evidence |
| `roi2025`<br>**Cited [33]** | **Multi-UAV Exploration and ROI Dataset from Search and Rescue System**<br>Díez Tomillo, Julio and Sáez Pérez, Javier and Salva-Garcia, Pablo | Zenodo, version v1 · 2025<br>misc | [Catalog source](https://doi.org/10.5281/zenodo.16038089)<br>DOI: [10.5281/zenodo.16038089](https://doi.org/10.5281/zenodo.16038089) | A02<br>resource evidence |
| `salinas2025`<br>**Catalog only — not cited** | **Scalable real-time multi-UAV coverage path planning for large geographical areas**<br>Salinas, Lucio R. and Tzoumas, Georgios and Hauert, Sabine | 2025 IEEE International Conference on Advanced Robotics (ICAR) · 2025<br>conference paper | [Catalog source](https://doi.org/10.1109/ICAR65334.2025.11338748)<br>DOI: [10.1109/ICAR65334.2025.11338748](https://doi.org/10.1109/ICAR65334.2025.11338748) | —<br>method context |
| `shang2025`<br>**Cited [43]** | **DEBS: Decentralized Exploration planning for multi-UAV systems using Bio-inspired Self-aggregation mechanism**<br>Shang, Zhengkun and Qi, Juntong and Peng, Yan and Wang, Mingming and Wu, Chong and Ping, Yuan and Huang, Hailong and Ren, Xiaoqiang | Physical Communication · 2025 · vol. 73, pp. 102898<br>article | [Catalog source](https://doi.org/10.1016/j.phycom.2025.102898)<br>DOI: [10.1016/j.phycom.2025.102898](https://doi.org/10.1016/j.phycom.2025.102898) | —<br>method context |
| `cao2025`<br>**Cited [44]** | **Multi-UAV adaptive cooperative coverage search method based on area dynamic sensing**<br>Cao, Junhua and Wang, Yintao and Li, Ke and Zhu, Yinglin and Sun, Qi | Journal of Computational Design and Engineering · 2025 · vol. 12, no. 4, pp. 77–93<br>article | [Catalog source](https://doi.org/10.1093/jcde/qwaf031)<br>DOI: [10.1093/jcde/qwaf031](https://doi.org/10.1093/jcde/qwaf031) | —<br>method context |
| `agc2025`<br>**Cited [54]** | **AGC-Drive: A Large-Scale Dataset for Real-World Aerial-Ground Collaboration in Driving Scenarios**<br>Hou, Yunhao and Zou, Bochao and Zhang, Min and Chen, Ran and Yang, Shangdong and Zhang, Yanmei and Zhuo, Junbao and Chen, Siheng and Chen, Jiansheng and Ma, Huimin | Advances in Neural Information Processing Systems · 2025 · vol. 38<br>inproceedings | [Catalog source](https://papers.neurips.cc/paper_files/paper/2025/hash/910ac01a3e5c5e7e67d64f23c0e1a740-Abstract-Datasets_and_Benchmarks_Track.html)<br>[Current publication/source](https://doi.org/10.52202/085713-3358)<br>DOI: [10.52202/085713-3358](https://doi.org/10.52202/085713-3358) | B04<br>resource evidence |
| `uwbcluster2025`<br>**Cited [60]** | **Data set for UWB Cooperative Navigation and Positioning of UAV Cluster**<br>Zhang, Cunle and Tang, Chengkai and Wang, Haonan and Lian, Baowang and Zhang, Lingling | Scientific Data · 2025 · vol. 12, pp. 486<br>article | [Catalog source](https://doi.org/10.1038/s41597-025-04808-0)<br>DOI: [10.1038/s41597-025-04808-0](https://doi.org/10.1038/s41597-025-04808-0) | C01<br>resource evidence |
| `forestry2025`<br>**Cited [63]** | **A Multi-Drone System Proof of Concept for Forestry Applications**<br>Araújo, André G. and Pizzino, Carlos A. P. and Couceiro, Micael S. and Rocha, Rui P. | Drones · 2025 · vol. 9, no. 2, pp. 80<br>article | [Catalog source](https://doi.org/10.3390/drones9020080)<br>DOI: [10.3390/drones9020080](https://doi.org/10.3390/drones9020080) | C02<br>resource evidence |
| `forestrydata2025`<br>**Cited [64]** | **Dataset of A Multi-Drone System Proof of Concept for Forestry Applications**<br>Araújo, André and Pontes Pizzino, Carlos Alexandre and Couceiro, Micael and Rocha, Rui P. | Zenodo, version v1 · 2025<br>misc | [Catalog source](https://doi.org/10.5281/zenodo.14701641)<br>DOI: [10.5281/zenodo.14701641](https://doi.org/10.5281/zenodo.14701641) | C02<br>resource evidence |
| `uavids2025`<br>**Cited [66]** | **UAVIDS-2025: A Benchmark Dataset for Intrusion Detection in UAV Networks Using Machine Learning Techniques**<br>Zeng, Qingli and Bashir, Abdalrahman and Nait-Abdesselam, Farid | 2025 IEEE Conference on Communications and Network Security (CNS) · 2025<br>inproceedings | [Catalog source](https://doi.org/10.1109/CNS66487.2025.11194990)<br>DOI: [10.1109/CNS66487.2025.11194990](https://doi.org/10.1109/CNS66487.2025.11194990) | C03<br>resource evidence |
| `chen2025`<br>**Cited [48]** | **Multi-UAV Coverage Path Planning Based on Q-Learning**<br>Chen, Jiayu and Wang, Ziyi and Li, Zhiru and Shen, Jian and Chen, Pengyun | IEEE Sensors Journal · 2025 · vol. 25, no. 16, pp. 30444–30454<br>article | [Catalog source](https://doi.org/10.1109/JSEN.2025.3580995)<br>DOI: [10.1109/JSEN.2025.3580995](https://doi.org/10.1109/JSEN.2025.3580995) | —<br>method context |
| `terraplan2025`<br>**Cited [42]** | **Terrain-Aware Adaptation for Two-Dimensional UAV Path Planners**<br>Karakontis, Kostas and Petsanis, Thanos and Kapoutsis, Athanasios Ch. and Kapoutsis, Pavlos Ch. and Kosmatopoulos, Elias B. | 2025 33rd Mediterranean Conference on Control and Automation (MED) · 2025, pp. 636–641<br>inproceedings | [Catalog source](https://arxiv.org/abs/2507.17519)<br>[Current publication/source](https://doi.org/10.1109/MED64031.2025.11073484)<br>DOI: [10.1109/MED64031.2025.11073484](https://doi.org/10.1109/MED64031.2025.11073484) | A13<br>planner code |
| `pantheon2025`<br>**Cited [37]** | **UAV swarm damage, victim and aerial imagery outputs for the Athens earthquake scenario of PANTHEON**<br>Zerrouk, Ilham | Zenodo, dataset · 2025<br>misc | [Catalog source](https://zenodo.org/records/17903051)<br>[Current publication/source](https://doi.org/10.5281/zenodo.17903051)<br>DOI: [10.5281/zenodo.17903051](https://doi.org/10.5281/zenodo.17903051) | A16<br>scenario output data |
| `ucdnet2024`<br>**Cited [5]** | **UCDNet: Multi-UAV Collaborative 3-D Object Detection Network by Reliable Feature Mapping**<br>Tian, Pengju and Wang, Zhirui and Cheng, Peirui and Wang, Yuchao and Wang, Zhechao and Zhao, Liangjin and Yan, Menglong and Yang, Xue and Sun, Xian | IEEE Transactions on Geoscience and Remote Sensing · 2025 · vol. 63, pp. 5602016<br>article | [Catalog source](https://ieeexplore.ieee.org/document/10802930/)<br>[Current publication/source](https://doi.org/10.1109/TGRS.2024.3517594)<br>DOI: [10.1109/TGRS.2024.3517594](https://doi.org/10.1109/TGRS.2024.3517594) | B10<br>cooperative perception data and code |
| `aerialgym2025`<br>**Cited [77]** | **Aerial Gym Simulator: A Framework for Highly Parallelized Simulation of Aerial Robots**<br>Kulkarni, Mihir Vinay and Rehberg, Welf Peter and Alexis, Konstantinos | IEEE Robotics and Automation Letters · 2025 · vol. 10, no. 4, pp. 4093–4100<br>article | [Catalog source](https://arxiv.org/abs/2503.01471)<br>[Current publication/source](https://doi.org/10.1109/LRA.2025.3548507)<br>DOI: [10.1109/LRA.2025.3548507](https://doi.org/10.1109/LRA.2025.3548507) | E03<br>simulation software |
| `grapeslam2025`<br>**Catalog only — not cited** | **GrapeSLAM: UAV-based monocular visual dataset for SLAM with flight trajectories**<br>Wang, Kaiwen; Vélez Martín, Sergio; Kooistra, Lammert; Wang, Wensheng; Valente, João | Zenodo · 2025<br>dataset | [Catalog source](https://zenodo.org/records/14979685)<br>DOI: [10.5281/zenodo.14979685](https://doi.org/10.5281/zenodo.14979685) | E06<br>single-aircraft dataset |
| `pastel2025`<br>**Cited [80]** | **PASTEL: An aerial multi-LiDAR dataset for research in SLAM tuning and robustness**<br>Milijaš, Robert and Martínez de Dios, José Ramiro and Bogdan, Stjepan | Zenodo, dataset · 2025<br>misc | [Catalog source](https://zenodo.org/records/14796964)<br>[Current publication/source](https://doi.org/10.5281/zenodo.14796964)<br>DOI: [10.5281/zenodo.14796964](https://doi.org/10.5281/zenodo.14796964) | E07<br>single-aircraft dataset |
| `uavscenes2025`<br>**Catalog only — not cited** | **UAVScenes: A Multi-Modal Dataset for UAVs**<br>Wang, Sijie; Li, Siqi; Zhang, Yawei; Yu, Shangshu; Yuan, Shenghai; She, Rui; Guo, Quanjiang; Zheng, JinXuan; Ong Kang Howe; Chandra, Leonrich; Srijeyan, Shrivarshann; Sivadas, Aditya; Aggarwal, Toshan; Liu, Heyuan; Zhang, Hongming; Chen, Chujie; Jiang, Junyu; Xie, Lihua; Tay, Wee Peng | ICCV · 2025<br>conference paper | [Catalog source](https://openaccess.thecvf.com/content/ICCV2025/papers/Wang_UAVScenes_A_Multi-Modal_Dataset_for_UAVs_ICCV_2025_paper.pdf) | E08<br>single-aircraft dataset |
| `airesq2025`<br>**Catalog only — not cited** | **AIResQ Benchmark**<br>Büttner, Johannes; Pinzer, Bernd | Zenodo / NLM · 2025<br>dataset | [Catalog source](https://datasetcatalog.nlm.nih.gov/dataset?q=0001989943)<br>DOI: [10.5281/zenodo.17405074](https://doi.org/10.5281/zenodo.17405074) | E09<br>adjacent SAR imagery |
| `idf2025`<br>**Cited [81]** | **Fixed-Wing UAS Telemetry Benchmark (IDF_DS): 240 Flights for ML and Intelligent Trajectory Optimization**<br>García Gascón, César | Zenodo, dataset · 2025<br>misc | [Catalog source](https://zenodo.org/records/16992976)<br>[Current publication/source](https://doi.org/10.5281/zenodo.16992976)<br>DOI: [10.5281/zenodo.16992976](https://doi.org/10.5281/zenodo.16992976) | E11<br>single-aircraft calibration data |
| `msuav2025`<br>**Catalog only — not cited** | **msuav500k: Foundational Dataset for Multispectral and RGB UAV Imagery**<br>Doornbos, Jurrian | Zenodo · 2025<br>dataset | [Catalog source](https://zenodo.org/records/16743975)<br>DOI: [10.5281/zenodo.16743975](https://doi.org/10.5281/zenodo.16743975) | E12<br>curated sensing dataset |
| `msuavpaper2025`<br>**Catalog only — not cited** | **msuav500k: Foundational dataset for multispectral and RGB uncrewed aerial vehicle imagery**<br>Doornbos, Jurrian; Babur, Önder | Zenodo · 2025<br>data paper | [Catalog source](https://zenodo.org/records/19677071)<br>DOI: [10.5281/zenodo.19677071](https://doi.org/10.5281/zenodo.19677071) | E12<br>related documentation |
| `bsbtrain2025`<br>**Catalog only — not cited** | **Beyond Strong Baseline - Training Data**<br>Chen, Yu-Hsi | Zenodo · 2025<br>dataset | [Catalog source](https://zenodo.org/records/15853476)<br>DOI: [10.5281/zenodo.15853476](https://doi.org/10.5281/zenodo.15853476) | E13<br>adjacent tracking training |
| `bsbtest2025`<br>**Catalog only — not cited** | **Beyond Strong Baseline - Test Data**<br>Chen, Yu-Hsi | Zenodo · 2025<br>dataset | [Catalog source](https://zenodo.org/records/16299533)<br>DOI: [10.5281/zenodo.16299533](https://doi.org/10.5281/zenodo.16299533) | E13<br>adjacent tracking testing |
| `windcpp2025`<br>**Catalog only — not cited** | **An algorithm with exact bounds for coverage path planning in UAV-based search and rescue under windy conditions**<br>Kazemdehbashi, Sina; Liu, Yanchao | Computers & Operations Research · 2025<br>journal article | [Catalog source](https://doi.org/10.1016/j.cor.2024.106822)<br>DOI: [10.1016/j.cor.2024.106822](https://doi.org/10.1016/j.cor.2024.106822) | —<br>method-only |
| `dqncoverage2025`<br>**Catalog only — not cited** | **An Improved Multi-UAV Area Coverage Path Planning Approach Based on Deep Q-Networks**<br>Ni, Jianjun; Ge, Yuechen; Zhao, Yonghao; Gu, Yang | Applied Sciences · 2025<br>journal article | [Catalog source](https://www.mdpi.com/2076-3417/15/20/11211)<br>DOI: [10.3390/app152011211](https://doi.org/10.3390/app152011211) | —<br>method-only |

### 6.3 2026 — 40 catalog source records (31 cited)

| Citation key / status | Title / authors | Venue / publication details | Source / DOI | Resource IDs / role |
| --- | --- | --- | --- | --- |
| `sun2026`<br>**Cited [12]** | **A survey on coverage path planning method for UAV**<br>Sun, Weichang and Luo, Zhihao and Shi, Jianmai and Liu, Zhong | Control Theory & Applications · 2026 · vol. 43, no. 4, pp. 709–727<br>article | [Catalog source](https://doi.org/10.7641/CTA.2024.40006)<br>DOI: [10.7641/CTA.2024.40006](https://doi.org/10.7641/CTA.2024.40006) | —<br>related review |
| `li2026survey`<br>**Catalog only — not cited** | **A Comprehensive Review of Path-Planning Algorithms for Multi-UAV Swarms**<br>Li, Junqi and Li, Junjie and Zhang, Jian and Meng, Wenyue | Drones · 2026<br>journal article | [Catalog source](https://doi.org/10.3390/drones10010011)<br>DOI: [10.3390/drones10010011](https://doi.org/10.3390/drones10010011) | —<br>related review |
| `zhang2026survey`<br>**Cited [13]** | **A survey on task allocation methods of heterogeneous UAV swarms**<br>Zhang, Yan and Du, Guangxun and Luo, Feng and Liang, Yueqian | Journal of Information and Intelligence · 2026<br>article | [Catalog source](https://doi.org/10.1016/j.jiixd.2026.08.005)<br>DOI: [10.1016/j.jiixd.2026.08.005](https://doi.org/10.1016/j.jiixd.2026.08.005) | —<br>related review |
| `ejaz2026`<br>**Cited [14]** | **Communication-aware path planning in multi-UAV networks: A systematic review and cross-layer analysis**<br>Ejaz, Muhammad Mudassir and Bingi, Kishore and Ibrahim, Rosdiazli and Rajamallaiah, Anugula and Omar, Madiah Binti | Vehicular Communications · 2026 · vol. 60, pp. 101043<br>article | [Catalog source](https://doi.org/10.1016/j.vehcom.2026.101043)<br>DOI: [10.1016/j.vehcom.2026.101043](https://doi.org/10.1016/j.vehcom.2026.101043) | —<br>related review |
| `taher2026`<br>**Cited [34]** | **PAIR: A Hybrid A* with PPO Path Planner for Multi-UAV Navigation in 2-D Dynamic Urban MEC Environments**<br>Taher, Bahaa Hussein and Luo, Juan and Qiao, Ying and Sayegh, Hussein Ridha | Drones · 2026 · vol. 10, no. 1, pp. 58<br>article | [Catalog source](https://www.mdpi.com/2504-446x/10/1/58)<br>[Current publication/source](https://doi.org/10.3390/drones10010058)<br>DOI: [10.3390/drones10010058](https://doi.org/10.3390/drones10010058) | A05<br>resource evidence |
| `u2uplus2026`<br>**Cited [55]** | **U2UData+: A Scalable Swarm UAVs Autonomous Flight Dataset for Embodied Long-horizon Tasks**<br>Feng, Tongtong and Wang, Xin and Han, Feilin and Zhang, Leping and Zhu, Wenwu | Proceedings of the AAAI Conference on Artificial Intelligence · 2026 · vol. 40, no. 3, pp. 1792–1800<br>article | [Catalog source](https://doi.org/10.1609/aaai.v40i3.37158)<br>DOI: [10.1609/aaai.v40i3.37158](https://doi.org/10.1609/aaai.v40i3.37158) | B05<br>resource evidence |
| `multiuavplat2026`<br>**Cited [39]** | **MultiUAV-Plat: An LLM-Oriented Platform, Benchmark and Framework for Multi-UAV Collaborative Task Planning**<br>Zhang, Sheng and Li, Qinglin and Zang, Yuechao and Huang, Xueqin and Fu, Yijia and Zhu, Cheng | arXiv:2606.31073 · 2026<br>misc | [Catalog source](https://doi.org/10.48550/arXiv.2606.31073)<br>DOI: [10.48550/arXiv.2606.31073](https://doi.org/10.48550/arXiv.2606.31073) | A06<br>resource evidence |
| `miluv2026`<br>**Cited [9]** | **MILUV: A Multi-UAV Indoor Localization dataset with UWB and Vision**<br>Shalaby, Mohammed Ayman and Dahdah, Nicholas and Ahmed, Syed Shabbir and Cossette, Charles Champagne and Le Ny, Jerome and Forbes, James Richard | The International Journal of Robotics Research · 2026 · vol. 45, no. 11, pp. 1627–1647<br>article | [Catalog source](https://pmc.ncbi.nlm.nih.gov/articles/PMC13552925/)<br>[Current publication/source](https://doi.org/10.1177/02783649251405898)<br>DOI: [10.1177/02783649251405898](https://doi.org/10.1177/02783649251405898) | C04<br>resource evidence |
| `sarenv2026`<br>**Cited [38]** | **SAREnv v1.0**<br>Bullock, Steve and Reid, Sid and Watson, Matthew and Richards, Arthur and Gr\ontved, Kasper Andreas R\omer and Jarabo-Peñas, Alejandro and Rolland, Edouard George Alain and Christensen, Anders Lyhnne | University of Bristol · 2026<br>misc | [Catalog source](https://doi.org/10.5523/bris.2k50yyk57qlrj27r4abckbrsfr)<br>DOI: [10.5523/bris.2k50yyk57qlrj27r4abckbrsfr](https://doi.org/10.5523/bris.2k50yyk57qlrj27r4abckbrsfr) | A04<br>resource evidence |
| `zheng2026`<br>**Cited [40]** | **A hierarchical dual-stream POMDP–IPSO framework for multi-UAV cooperative inspection scheduling and control**<br>Zheng, Zijie and Zhang, Zhijun | Discover Computing · 2026 · vol. 29, pp. 750<br>article | [Catalog source](https://link.springer.com/article/10.1007/s10791-026-10675-z)<br>[Current publication/source](https://doi.org/10.1007/s10791-026-10675-z)<br>DOI: [10.1007/s10791-026-10675-z](https://doi.org/10.1007/s10791-026-10675-z) | A07<br>resource evidence |
| `swarmsteward2026`<br>**Cited [35]** | **Swarm-Steward Benchmark Data: Feature RAG, Swarm Scalability, and LLM Model Evaluation Artifacts**<br>Jarabo-Peñas, Alejandro and Bravo Arrabal, Juan and Rolland, Edouard and Christensen, Anders Lyhne | Zenodo, version v2 · 2026<br>misc | [Catalog source](https://doi.org/10.5281/zenodo.19737360)<br>DOI: [10.5281/zenodo.19737360](https://doi.org/10.5281/zenodo.19737360) | A08<br>resource evidence |
| `fusiontrack2026`<br>**Cited [56]** | **FusionTrack: Collaborative Multi-Object Tracking with Arbitrary Multi-UAV**<br>Li, Xiaohe and Li, Pengfei and Zhang, Kaixin and Li, Jiahao and Fan, Zide | Computer Vision – ECCV 2026 · 2026, pp. 604–622<br>inproceedings | [Catalog source](https://arxiv.org/abs/2505.18727)<br>Author preprint DOI: [10.48550/arXiv.2505.18727](https://doi.org/10.48550/arXiv.2505.18727) | B06<br>resource evidence |
| `aircop2026`<br>**Cited [57]** | **AirCopBench: A Benchmark for Multi-drone Collaborative Embodied Perception and Reasoning**<br>Zha, Jirong and Fan, Yuxuan and Zhang, Tianyu and Chen, Geng and Chen, Yingfeng and Gao, Chen and Chen, Xinlei | Proceedings of the AAAI Conference on Artificial Intelligence · 2026 · vol. 40, no. 2, pp. 1507–1515<br>article | [Catalog source](https://doi.org/10.1609/aaai.v40i2.37126)<br>DOI: [10.1609/aaai.v40i2.37126](https://doi.org/10.1609/aaai.v40i2.37126) | B07<br>resource evidence |
| `v2u2026`<br>**Cited [58]** | **V2U4Real: A Real-world Large-scale Dataset for Vehicle-to-UAV Cooperative Perception**<br>Li, Weijia and Xiang, Haoen and Wang, Tianxu and Wu, Shuaibing and Xia, Qiming and Wang, Cheng and Wen, Chenglu | IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR) · 2026, pp. 4728–4737<br>inproceedings | [Catalog source](https://openaccess.thecvf.com/content/CVPR2026/papers/Li_V2U4Real_A_Real-world_Large-scale_Dataset_for_Vehicle-to-UAV_Cooperative_Perception_CVPR_2026_paper.pdf)<br>Author preprint DOI: [10.48550/arXiv.2603.25275](https://doi.org/10.48550/arXiv.2603.25275) | B08<br>resource evidence |
| `msrs2026`<br>**Cited [67]** | **MSRS-SLAM: A real-time multi-UAV dense mapping system for efficient low-altitude remote sensing**<br>Du, Bing and Liao, Xiaohan and Yue, Huanyin and Zhang, Yuyu and Ye, Huping and Liu, Jianli | International Journal of Applied Earth Observation and Geoinformation · 2026 · vol. 151, pp. 105387<br>article | [Catalog source](https://doi.org/10.1016/j.jag.2026.105387)<br>DOI: [10.1016/j.jag.2026.105387](https://doi.org/10.1016/j.jag.2026.105387) | C05<br>resource evidence |
| `hercules2026`<br>**Cited [65]** | **HERCULES: An Open-Source Simulation Framework for Heterogeneous Multi-Robot SLAM, Collaborative Perception, and Exploration**<br>Garimella, Sandilya Sai and Butterfield, Daniel Chase and Wilson, Sean and Gan, Lu | arXiv:2606.22756 · 2026<br>misc | [Catalog source](https://doi.org/10.48550/arXiv.2606.22756)<br>DOI: [10.48550/arXiv.2606.22756](https://doi.org/10.48550/arXiv.2606.22756) | C06<br>resource evidence |
| `herculesdata2026`<br>**Catalog only — not cited** | **HERCULES heterogeneous multi-robot SLAM dataset**<br>Georgia Institute of Technology LUNAR Lab | Hugging Face data repository · 2026<br>dataset/repository | [Catalog source](https://huggingface.co/datasets/GeorgiaTech/HERCULES) | C06<br>resource evidence |
| `fanet2026`<br>**Cited [68]** | **FANET Dataset: UAV Communication Scenarios in NS-3.40**<br>Moussaoui, Ali and Lakhlef, Hicham | Zenodo, version 2 · 2026<br>misc | [Catalog source](https://doi.org/10.5281/zenodo.19373220)<br>DOI: [10.5281/zenodo.19373220](https://doi.org/10.5281/zenodo.19373220) | C07<br>resource evidence |
| `fanetpaper2026`<br>**Catalog only — not cited** | **FANET Dataset: UAV Communication Scenarios in NS-3.40**<br>Moussaoui, Ali and Lakhlef, Hicham | Jordanian Journal of Computers and Information Technology · 2026<br>journal article | [Catalog source](https://doi.org/10.5455/jjcit.71-1769200515)<br>DOI: [10.5455/jjcit.71-1769200515](https://doi.org/10.5455/jjcit.71-1769200515) | C07<br>resource evidence |
| `yuan2026`<br>**Cited [49]** | **Hierarchical reinforcement learning with cohesion-aware adaptive planning for large-scale multi-UAV coverage**<br>Yuan, Hu and Wang, Qiang and Cui, Lijie and Xu, Ziling and Li, Qi and Yan, Shengkai | Information Sciences · 2026 · vol. 753, pp. 123660<br>article | [Catalog source](https://doi.org/10.1016/j.ins.2026.123660)<br>DOI: [10.1016/j.ins.2026.123660](https://doi.org/10.1016/j.ins.2026.123660) | —<br>method context |
| `swarmfield2026`<br>**Cited [36]** | **Swarm-Steward SAR Perception-to-Response Artifacts: AerialPerson-YOLO26l, Dataset Splits, and Field Evaluation Data**<br>Jarabo-Peñas, Alejandro and Bravo-Arrabal, Juan and Serón Barba, Javier and Lin-Yang, Da-Hui and Pastor, Francisco and Ladig, Robert and Fernández-Lozano, Juan Jesús and García-Cerezo, Alfonso and Christensen, Anders Lyhne | Zenodo, version v1 · 2026<br>misc | [Catalog source](https://doi.org/10.5281/zenodo.20643214)<br>DOI: [10.5281/zenodo.20643214](https://doi.org/10.5281/zenodo.20643214) | A09<br>resource evidence |
| `griffin2026`<br>**Cited [59]** | **Griffin: Aerial-Ground Cooperative Detection and Tracking Dataset and Benchmark**<br>Wang, Jiahao and Cao, Xiangyu and Zhong, Jiaru and Zhang, Yuner and Han, Zeyu and Yu, Haibao and Zhang, Chuang and He, Lei and Xu, Shaobing and Wang, Jianqiang | Proceedings of the AAAI Conference on Artificial Intelligence · 2026 · vol. 40, no. 12, pp. 9867–9875<br>article | [Catalog source](https://dblp.org/rec/conf/aaai/WangCZZHYZHXW26)<br>[Current publication/source](https://doi.org/10.1609/aaai.v40i12.37951)<br>DOI: [10.1609/aaai.v40i12.37951](https://doi.org/10.1609/aaai.v40i12.37951) | B09<br>resource evidence |
| `mudai_paper2026`<br>**Cited [24]** | **Beyond coverage path planning: Can UAV swarms perfect scattered regions inspections?**<br>Gkelios, Socratis and Apostolidis, Savvas D. and Kapoutsis, Pavlos Ch. and Kosmatopoulos, Elias B. and Kapoutsis, Athanasios Ch. | Robotics and Autonomous Systems · 2026 · vol. 197, pp. 105297<br>article | [Catalog source](https://doi.org/10.1016/j.robot.2025.105297)<br>DOI: [10.1016/j.robot.2025.105297](https://doi.org/10.1016/j.robot.2025.105297) | A10<br>algorithm with data and code |
| `coresense2026`<br>**Cited [28]** | **CoreSense Inspection Testbed ROSbag Dataset**<br>García Patiño Lenza, Guillermo | Zenodo, dataset · 2026<br>misc | [Catalog source](https://zenodo.org/records/23243295)<br>[Current publication/source](https://doi.org/10.5281/zenodo.23243295)<br>DOI: [10.5281/zenodo.23243295](https://doi.org/10.5281/zenodo.23243295) | A11<br>field dataset |
| `ros2caric2026`<br>**Cited [26]** | **Coordinated aerial inspection of infrastructure with heterogeneous drones**<br>Folorunsho, Samuel and Hayner, Christopher and Di Cairano, Stefano and Vinod, Abraham P. | IFAC World Congress · 2026<br>inproceedings | [Catalog source](https://shadow.merl.com/research/downloads/ros2_caric)<br>[Current publication/source](https://shadow.merl.com/publications/docs/TR2026-101.pdf) | A15<br>benchmark implementation |
| `poc2_2026`<br>**Cited [62]** | **PoC2 - Environmental Supporting Human Workers in Harvesting: real-world 9-UAV validation**<br>Ingeniarius, Lda | Zenodo, dataset · 2026<br>misc | [Catalog source](https://zenodo.org/records/20378479)<br>[Current publication/source](https://doi.org/10.5281/zenodo.20378479)<br>DOI: [10.5281/zenodo.20378479](https://doi.org/10.5281/zenodo.20378479) | C08<br>integrated field data |
| `fanetartifact2026`<br>**Cited [70]** | **FANET UAV Simulation Artifact**<br>Erkalkan, Ercan | Zenodo, software and dataset · 2026<br>misc | [Catalog source](https://zenodo.org/records/20369732)<br>[Current publication/source](https://doi.org/10.5281/zenodo.20369732)<br>DOI: [10.5281/zenodo.20369732](https://doi.org/10.5281/zenodo.20369732) | C11<br>network replay and trace generation |
| `fanetsim2026`<br>**Cited [71]** | **Heterogeneous Network Simulation for Return-Visit-Aware FANET Routing**<br>Erkalkan, Ercan | Zenodo, software · 2026<br>misc | [Catalog source](https://zenodo.org/records/19999071)<br>[Current publication/source](https://doi.org/10.5281/zenodo.19999071)<br>DOI: [10.5281/zenodo.19999071](https://doi.org/10.5281/zenodo.19999071) | C11<br>companion implementation |
| `mvdrp2026`<br>**Cited [72]** | **MVDRP-instances**<br>Anonymous | Zenodo, dataset · 2026<br>misc | [Catalog source](https://zenodo.org/records/22784576)<br>[Current publication/source](https://doi.org/10.5281/zenodo.22784576)<br>DOI: [10.5281/zenodo.22784576](https://doi.org/10.5281/zenodo.22784576) | D01<br>routing instances |
| `mdrpp2026`<br>**Cited [73]** | **MDRP-P Benchmark Dataset for Multi-Objective Drone Routing Problems**<br>Ercan Cömert, Serap and Kir, Sena | Mendeley Data, dataset · 2026<br>misc | [Catalog source](https://data.mendeley.com/datasets/ygxgwrfmvp/1)<br>[Current publication/source](https://doi.org/10.17632/ygxgwrfmvp.1)<br>DOI: [10.17632/ygxgwrfmvp.1](https://doi.org/10.17632/ygxgwrfmvp.1) | D02<br>routing instances |
| `pickup2026`<br>**Cited [74]** | **Benchmark Instances for the Multi-Visit Drone Pickup and Delivery Routing Problem with Time Windows, Release Dates, and Drone Resupply**<br>Liang, Shuang | Mendeley Data, dataset · 2026<br>misc | [Catalog source](https://data.mendeley.com/datasets/2przkb88h2/1)<br>[Current publication/source](https://doi.org/10.17632/2przkb88h2.1)<br>DOI: [10.17632/2przkb88h2.1](https://doi.org/10.17632/2przkb88h2.1) | D03<br>routing instances |
| `mujocodrones2026`<br>**Cited [76]** | **MuJoCo-Drones-Gym: A GPU-Accelerated Multi-Drone Simulator for Control and Reinforcement Learning**<br>Tayal, Manan | arXiv preprint 2606.08039 · 2026<br>misc | [Catalog source](https://arxiv.org/abs/2606.08039)<br>[Current publication/source](https://doi.org/10.48550/arXiv.2606.08039)<br>DOI: [10.48550/arXiv.2606.08039](https://doi.org/10.48550/arXiv.2606.08039) | E02<br>simulation software |
| `esarbench2026`<br>**Cited [78]** | **ESARBench: A Benchmark for Agentic UAV Embodied Search and Rescue**<br>Zhang, Daoxuan and Chen, Ping and Zhou, Jianyi and Yang, Shuo | arXiv preprint 2605.01371 · 2026<br>misc | [Catalog source](https://arxiv.org/abs/2605.01371)<br>[Current publication/source](https://doi.org/10.48550/arXiv.2605.01371)<br>DOI: [10.48550/arXiv.2605.01371](https://doi.org/10.48550/arXiv.2605.01371) | E04<br>adjacent benchmark |
| `unicamp2026`<br>**Catalog only — not cited** | **Unicamp-UAV: An open dataset for human detection in UAV imagery**<br>Not extracted | ISPRS Journal of Photogrammetry and Remote Sensing · 2026<br>journal article | [Catalog source](https://doi.org/10.1016/j.isprsjprs.2025.10.026)<br>DOI: [10.1016/j.isprsjprs.2025.10.026](https://doi.org/10.1016/j.isprsjprs.2025.10.026) | E10<br>adjacent perception data |
| `d2cp2026`<br>**Catalog only — not cited** | **D2CP: An Online Multi-Region Coverage Path Planning Method for Multiple UAVs Based on Divide-and-Conquer Strategy**<br>Zang, Y.; Zhu, X.; Zhang, Q.; Liu, Q.; Zhang, X.; Zhu, C. | IEEE International Conference on Control and Automation · 2026<br>conference paper | [Catalog source](https://ieeexplore.ieee.org/document/11618062/)<br>DOI: [10.1109/ICCA69928.2026.11618062](https://doi.org/10.1109/ICCA69928.2026.11618062) | —<br>method-only |
| `acopriority2026`<br>**Catalog only — not cited** | **Coverage path planning for multiple UAVs in prioritized regions using ant colony optimization**<br>Cho, Sung Won; Lee, Jae Hyeok; Park, Youngrok; Zhou, Yanjie; Lee, Wonhee; Lee, Chulung | Soft Computing · 2026<br>journal article | [Catalog source](https://link.springer.com/article/10.1007/s00500-025-11020-0)<br>DOI: [10.1007/s00500-025-11020-0](https://doi.org/10.1007/s00500-025-11020-0) | —<br>method-only |
| `rescuemappo2026`<br>**Catalog only — not cited** | **A Multi-Agent Deep Reinforcement Learning Approach with Communication Resource Optimisation for Cooperative UAV Swarm Perception and Multi-Target Detection in Emergency Rescue**<br>Yuan, Xinxin; Li, Taoyong; Xie, Tong; Xiao, Nan | Applied Sciences · 2026<br>journal article | [Catalog source](https://www.mdpi.com/2076-3417/16/12/6086)<br>DOI: [10.3390/app16126086](https://doi.org/10.3390/app16126086) | —<br>method-only |
| `agicoop2026`<br>**Catalog only — not cited** | **AGI-Coop: A Real-World Air-Ground-Infrastructure Cooperative Perception Dataset**<br>Zhu, Tianheng; Bai, Yumeng; Wang, Zhenhao; Olaniyi, Ismaila A.; Yang, Zichong; Peng, Juntong; Bandaru, Vamsi K.; Romero, Mario A.; Zhu, Jiayu; Li, Wangzhi; Han, Gengyue; Li, Yongkang; Wang, Yilin; Jung, Jinha; Tarko, Andrew; Wang, Ziran; Feng, Yiheng | arXiv · 2026<br>preprint | [Catalog source](https://arxiv.org/abs/2612.06581)<br>DOI: [10.48550/arXiv.2612.06581](https://doi.org/10.48550/arXiv.2612.06581) | —<br>watchlist |
| `swarm4d2026`<br>**Catalog only — not cited** | **Diffusion-based 4D Trajectory Prediction and Distributed Control for UAV Swarms**<br>Li, Tianshun; Lu, Hongliang; Li, Haoang; Zheng, Xinhu | arXiv · 2026<br>preprint | [Catalog source](https://arxiv.org/abs/2606.31197)<br>DOI: [10.48550/arXiv.2606.31197](https://doi.org/10.48550/arXiv.2606.31197) | —<br>watchlist |
| `caricreview2026`<br>**Cited [27]** | **Cooperative Aerial Robot Inspection Challenge: A Benchmark for Heterogeneous Multi-Uncrewed-Aerial-Vehicle Planning and Lessons Learned**<br>Cao, Muqing and Nguyen, Thien-Minh and Yuan, Shenghai and Anastasiou, Andreas and Zacharia, Angelos and Papaioannou, Savvas and Kolios, Panayiotis and Panayiotou, Christos G. and Polycarpou, Marios M. and Xu, Xinhang and Zhang, Mingjie and Gao, Fei and Zhou, Boyu and Chen, Ben M. and Xie, Lihua | IEEE Robotics & Automation Magazine · 2026 · vol. 33, no. 2, pp. 125–136<br>article | [Catalog source](https://ieeexplore.ieee.org/abstract/document/11079769)<br>[Current publication/source](https://doi.org/10.1109/MRA.2025.3584341)<br>DOI: [10.1109/MRA.2025.3584341](https://doi.org/10.1109/MRA.2025.3584341) | A14;A15<br>lineage/context |

### 6.4 Additional contextual references (17)

| Reference / key | Title / authors | Publication details | Primary source |
| --- | --- | --- | --- |
| [1] `lanca2026search` | **Probabilistic Modeling and Control for Multi-UAV Search Over Uneven Terrain**<br>Lanča, Luka and Jakac, Karlo and Ivić, Stefan | IEEE Transactions on Robotics · 2026 · vol. 42 · pp. 418–438 | [10.1109/TRO.2025.3645884](https://doi.org/10.1109/TRO.2025.3645884) |
| [2] `calvo2025dynamic` | **Heterogeneous Multirobot Task Allocation for Long-Endurance Missions in Dynamic Scenarios**<br>Álvaro Calvo and Jesús Capitán | IEEE Transactions on Robotics · 2025 · vol. 41 · pp. 6494–6513 | [10.1109/TRO.2025.3626651](https://doi.org/10.1109/TRO.2025.3626651) |
| [3] `bi2026urge` | **URGE: Efficient Decentralized Multirobot Exploration Guided by Unknown Regions Under Limited Communication**<br>Bi, Qingchen and Zhang, Xuebo and Zhang, Shiyong and Dong, Qianli and Yuan, Jing | IEEE Transactions on Robotics · 2026 · vol. 42 · pp. 3028–3047 | [10.1109/TRO.2026.3714659](https://doi.org/10.1109/TRO.2026.3714659) |
| [4] `abideen2026mrta` | **Multi-robot task assignment: A survey of algorithmic approaches, challenges, and future directions**<br>Abideen, Syed Zain Ul and Ullah, Inam and Bai, Xiaoshan and Zhang, Weidong and Li, Jianqiang and Ge, Shuzhi Sam | Computer Science Review · 2026 · vol. 61 · pp. 100968 | [10.1016/j.cosrev.2026.100968](https://doi.org/10.1016/j.cosrev.2026.100968) |
| [6] `du2025swarm` | **A Survey on Autonomous and Intelligent Swarms of Uncrewed Aerial Vehicles (UAVs)**<br>Du, Zhenpeng and Luo, Chunbo and Min, Geyong and Wu, Jia and Luo, Cai and Pu, Jian and Li, Shuai | IEEE Transactions on Intelligent Transportation Systems · 2025 · vol. 26 · pp. 14477–14500 | [10.1109/TITS.2025.3569500](https://doi.org/10.1109/TITS.2025.3569500) |
| [7] `yanmaz2024dynamic` | **Dynamic Multi-UAV Path Planning for Multi-Target Search and Connectivity**<br>Yanmaz, Evşen and Balanji, Hamid Majidi and Güven, İslam | IEEE Transactions on Vehicular Technology · 2024 · vol. 73 · pp. 10516–10528 | [10.1109/TVT.2024.3363840](https://doi.org/10.1109/TVT.2024.3363840) |
| [8] `racer2023` | **RACER: Rapid Collaborative Exploration With a Decentralized Multi-UAV System**<br>Zhou, Boyu and Xu, Hao and Shen, Shaojie | IEEE Transactions on Robotics · 2023 · vol. 39 · pp. 1816–1835 | [10.1109/TRO.2023.3236945](https://doi.org/10.1109/TRO.2023.3236945) |
| [15] `iqbal2025erx` | **Applications of UAVs and AI in civil engineering: a systematic review of current uses and future directions in road construction**<br>Iqbal, Muhammad Hammad and Bachan, Naveen and Khan, Muhammad Abdullah and Subhani, Mehmood Mushtaq | Engineering Research Express · 2025 · vol. 7 · pp. 042102 | [10.1088/2631-8695/ae223c](https://doi.org/10.1088/2631-8695/ae223c) |
| [16] `ishak2026erx` | **Recent advances in deep learning for aircraft surface defect detection: a comprehensive survey**<br>Ishak, Farzana and Awad, Mamoun and Awwad, Falah | Engineering Research Express · 2026 · vol. 8 · pp. 162201 | [10.1088/2631-8695/ae94ed](https://doi.org/10.1088/2631-8695/ae94ed) |
| [17] `hu2026erx` | **Autonomous vision-based UAV localization and optimization-based path planning in GPS-denied environments: a review**<br>Hu, Zhanhao and Butt, Muhammad Zohaib and Nasir, Nazri and Salleh, Mohd Badrul | Engineering Research Express · 2026 · vol. 8 · pp. 012201 | [10.1088/2631-8695/ae305b](https://doi.org/10.1088/2631-8695/ae305b) |
| [18] `szczepanski2026erx` | **Artificial potential fields revisited: advances, limitations, and hybrid solutions in modern robotics**<br>Szczepanski, Rafal | Engineering Research Express · 2026 · vol. 8 · pp. 122203 | [10.1088/2631-8695/ae73e7](https://doi.org/10.1088/2631-8695/ae73e7) |
| [19] `jia2026erx` | **UAV logistics path planning in complex constrained environments based on the VT-ITD3 algorithm**<br>Jia, Yunfei and Yu, Cong and Hou, Fei and Zhang, Yuhan | Engineering Research Express · 2026 · vol. 8 · pp. 065202 | [10.1088/2631-8695/ae4dab](https://doi.org/10.1088/2631-8695/ae4dab) |
| [20] `zhai2026erx` | **A multi-strategy improved osprey optimization algorithm for 3D UAV path planning**<br>Zhai, Yahong and Zhang, Yifei and Xi, Mao and Xu, Longyan and Hang, Xingtong | Engineering Research Express · 2026 · vol. 8 · pp. 095217 | [10.1088/2631-8695/ae638d](https://doi.org/10.1088/2631-8695/ae638d) |
| [21] `li2026erx` | **Cooperative payload transportation formation of multirotor UAVs under tension equilibrium**<br>Li, Liya and Fang, Delong and Qi, Guoyuan and Xu, Lin | Engineering Research Express · 2026 · vol. 8 · pp. 095228 | [10.1088/2631-8695/ae641a](https://doi.org/10.1088/2631-8695/ae641a) |
| [31] `datsko2024energy` | **Energy-Aware Multi-UAV Coverage Mission Planning With Optimal Speed of Flight**<br>Datsko, Denys and Nekovář, František and Penička, Robert and Saska, Martin | IEEE Robotics and Automation Letters · 2024 · vol. 9 · pp. 2893–2900 | [10.1109/LRA.2024.3358581](https://doi.org/10.1109/LRA.2024.3358581) |
| [45] `cao2026graph` | **Multi-UAV Coverage Path Planning Based on Balanced Graph Partitioning**<br>Cao, Mengfan and Yang, Zaiyue and Miao, Haoyu | IEEE Robotics and Automation Letters · 2026 · vol. 11 · pp. 4409–4416 | [10.1109/LRA.2026.3665069](https://doi.org/10.1109/LRA.2026.3665069) |
| [51] `luo2026reconfig` | **Real-Time Path-Reconfigurable Coverage Planning for Multi-UAV Missions Over Disjoint Areas**<br>Luo, Cai and Guo, Jintao and Liu, Zixuan and Liu, Lei and Luo, Chunbo | IEEE Robotics and Automation Letters · 2026 · vol. 11 · pp. 1226–1233 | [10.1109/LRA.2025.3641039](https://doi.org/10.1109/LRA.2025.3641039) |

## 7. Methods and literature evidence matrix (60 original records)

This matrix describes the original catalog method/evidence records. Current reference numbers link cited records to Section 6; uncited records remain available for provenance. The contextual bibliography in Section 6.4 provides additional engineering and methodological background, not additional benchmark resources.

| Citation key / source | Method family | Linked resource(s) | Artifact route | Evidence / review role |
| --- | --- | --- | --- | --- |
| [sun2026](https://doi.org/10.7641/CTA.2024.40006)<br>**Cited [12]** | Related method/review | — | — | See original paper snapshot; not re-extracted for all records.<br>Role: related review |
| [rahman2025](https://doi.org/10.3390/drones9040263)<br>**Catalog only — not cited** | Related method/review | — | — | See original paper snapshot; not re-extracted for all records.<br>Role: related review |
| [li2026survey](https://doi.org/10.3390/drones10010011)<br>**Catalog only — not cited** | Related method/review | — | — | See original paper snapshot; not re-extracted for all records.<br>Role: related review |
| [ghauri2024](https://doi.org/10.3390/jsan13050047)<br>**Catalog only — not cited** | Related method/review | — | — | See original paper snapshot; not re-extracted for all records.<br>Role: related review |
| [alqefari2025](https://doi.org/10.3390/drones9010075)<br>**Catalog only — not cited** | Related method/review | — | — | See original paper snapshot; not re-extracted for all records.<br>Role: related review |
| [zhang2026survey](https://doi.org/10.1016/j.jiixd.2026.08.005)<br>**Cited [13]** | Related method/review | — | — | See original paper snapshot; not re-extracted for all records.<br>Role: related review |
| [ejaz2026](https://doi.org/10.1016/j.vehcom.2026.101043)<br>**Cited [14]** | Related method/review | — | — | See original paper snapshot; not re-extracted for all records.<br>Role: related review |
| [guven2024](https://doi.org/10.1016/j.adhoc.2024.103520)<br>**Cited [46]** | Related method/review | — | — | See original paper snapshot; not re-extracted for all records.<br>Role: method context |
| [kumari2025](https://doi.org/10.1016/j.adhoc.2025.103966)<br>**Cited [47]** | Related method/review | — | — | See original paper snapshot; not re-extracted for all records.<br>Role: method context |
| [soar2024](https://arxiv.org/abs/2409.02738)<br>**Cited [30]** | Resource-linked study | A01 | https://github.com/Robotics-STAR-Lab/SOAR | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [uav3d2024](https://papers.nips.cc/paper_files/paper/2024/hash/643ea9b3843bd8f525ad8801437a2022-Abstract-Datasets_and_Benchmarks_Track.html)<br>**Cited [52]** | Resource-linked study | B01 | https://github.com/huiyegit/UAV3D | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [u2udata2024](https://doi.org/10.1145/3664647.3681151)<br>**Cited [53]** | Resource-linked study | B02 | https://github.com/fengtt42/U2UData | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [song2025alloc](https://www.mdpi.com/2504-446x/9/8/530)<br>**Cited [32]** | Resource-linked study | A03 | https://github.com/YunzeSong/Multi-UAVs-Task-Allocation-Algorithms | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [sarenv2025paper](https://research-information.bris.ac.uk/en/publications/sarenv-an-open-source-dataset-and-benchmark-tool-for-informed-wil/)<br>**Cited [29]** | Resource-linked study | A04 | https://github.com/namurproject/SAREnv | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [m3ot2025](https://www.nature.com/articles/s41597-025-06204-0)<br>**Cited [10]** | Resource-linked study | B03 | https://doi.org/10.6084/m9.figshare.28308887.v1 | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [taher2026](https://www.mdpi.com/2504-446x/10/1/58)<br>**Cited [34]** | Resource-linked study | A05 | https://doi.org/10.6084/m9.figshare.30787730 | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [u2uplus2026](https://doi.org/10.1609/aaai.v40i3.37158)<br>**Cited [55]** | Resource-linked study | B05 | https://huggingface.co/datasets/fengtt42/U2UData-2 | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [multiuavplat2026](https://doi.org/10.48550/arXiv.2606.31073)<br>**Cited [39]** | Resource-linked study | A06 | https://github.com/zhangsheng93/MultiUAV-Plat | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [miluv2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13552925/)<br>**Cited [9]** | Resource-linked study | C04 | https://github.com/decargroup/miluv | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [zheng2026](https://link.springer.com/article/10.1007/s10791-026-10675-z)<br>**Cited [40]** | Resource-linked study | A07 | https://github.com/Zhengzijie/POMDP-IPSO | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [salinas2025](https://doi.org/10.1109/ICAR65334.2025.11338748)<br>**Catalog only — not cited** | Related method/review | — | — | See original paper snapshot; not re-extracted for all records.<br>Role: method context |
| [shang2025](https://doi.org/10.1016/j.phycom.2025.102898)<br>**Cited [43]** | Related method/review | — | — | See original paper snapshot; not re-extracted for all records.<br>Role: method context |
| [cao2025](https://doi.org/10.1093/jcde/qwaf031)<br>**Cited [44]** | Related method/review | — | — | See original paper snapshot; not re-extracted for all records.<br>Role: method context |
| [agc2025](https://papers.neurips.cc/paper_files/paper/2025/hash/910ac01a3e5c5e7e67d64f23c0e1a740-Abstract-Datasets_and_Benchmarks_Track.html)<br>**Cited [54]** | Resource-linked study | B04 | https://github.com/AGC-Drive/AGC-Drive | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [fusiontrack2026](https://arxiv.org/abs/2505.18727)<br>**Cited [56]** | Resource-linked study | B06 | https://github.com/acs-coder/FusionTrack | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [aircop2026](https://doi.org/10.1609/aaai.v40i2.37126)<br>**Cited [57]** | Resource-linked study | B07 | https://github.com/zhajirong/AirCopBench | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [v2u2026](https://openaccess.thecvf.com/content/CVPR2026/papers/Li_V2U4Real_A_Real-world_Large-scale_Dataset_for_Vehicle-to-UAV_Cooperative_Perception_CVPR_2026_paper.pdf)<br>**Cited [58]** | Resource-linked study | B08 | https://github.com/VjiaLi/V2U4Real | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [uwbcluster2025](https://doi.org/10.1038/s41597-025-04808-0)<br>**Cited [60]** | Resource-linked study | C01 | https://doi.org/10.6084/m9.figshare.28121846 | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [forestry2025](https://doi.org/10.3390/drones9020080)<br>**Cited [63]** | Resource-linked study | C02 | https://zenodo.org/records/14701641 | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [uavids2025](https://doi.org/10.1109/CNS66487.2025.11194990)<br>**Cited [66]** | Resource-linked study | C03 | https://zenodo.org/records/15336998 | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [msrs2026](https://doi.org/10.1016/j.jag.2026.105387)<br>**Cited [67]** | Resource-linked study | C05 | https://github.com/Truck-runmarathon/CAS_MSRS_Dataset | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [hercules2026](https://doi.org/10.48550/arXiv.2606.22756)<br>**Cited [65]** | Resource-linked study | C06 | https://github.com/lunarlab-gatech/HERCULES | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [fanetpaper2026](https://doi.org/10.5455/jjcit.71-1769200515)<br>**Catalog only — not cited** | Resource-linked study | C07 | https://zenodo.org/records/19373220 | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [chen2025](https://doi.org/10.1109/JSEN.2025.3580995)<br>**Cited [48]** | Related method/review | — | — | See original paper snapshot; not re-extracted for all records.<br>Role: method context |
| [yuan2026](https://doi.org/10.1016/j.ins.2026.123660)<br>**Cited [49]** | Related method/review | — | — | See original paper snapshot; not re-extracted for all records.<br>Role: method context |
| [griffin2026](https://dblp.org/rec/conf/aaai/WangCZZHYZHXW26)<br>**Cited [59]** | Resource-linked study | B09 | https://github.com/wang-jh18-SVM/Griffin | See original paper snapshot; not re-extracted for all records.<br>Role: resource evidence |
| [mudai_paper2026](https://doi.org/10.1016/j.robot.2025.105297)<br>**Cited [24]** | Region partition and inspection | A10 | https://github.com/soc12/mUDAI | Simulation and real-world experiments; final March 2026<br>Role: algorithm with data and code |
| [gvpmrep2024](https://arxiv.org/abs/2408.05808)<br>**Cited [41]** | Distributed graph partition | A12 | https://github.com/NKU-MobFly-Robotics/GVP-MREP | Exploration and communication comparison<br>Role: planner code |
| [terraplan2025](https://arxiv.org/abs/2507.17519)<br>**Cited [42]** | Terrain-aware DARP expansion | A13 | https://github.com/konskara/TerraPlan | Simulation and DJI flight; paper does not establish fleet size<br>Role: planner code |
| [caricbaseline2024](https://arxiv.org/abs/2403.01225)<br>**Cited [25]** | Rule-based voxel exploration and task allocation | A14 | https://github.com/ntu-aris/caric_baseline | Challenge baseline; original benchmark predates 2024<br>Role: planner code |
| [ros2caric2026](https://shadow.merl.com/research/downloads/ros2_caric)<br>**Cited [26]** | Hierarchical task assignment and sequential convex optimization | A15 | https://github.com/merlresearch/ros2_caric | Comparison across two scenarios<br>Role: benchmark implementation |
| [ucdnet2024](https://ieeexplore.ieee.org/document/10802930/)<br>**Cited [5]** | Feature fusion | B10 | https://github.com/Smarome/UCDNet | 3D detection comparison; final volume 63 (2025), online/preprint 2024<br>Role: cooperative perception data and code |
| [omnidrones2024](https://ieeexplore.ieee.org/document/10409589/)<br>**Cited [75]** | RL and control | E01 | https://github.com/btx0424/OmniDrones | Drone models, sensor modes and >10 tasks<br>Role: simulation software |
| [mujocodrones2026](https://arxiv.org/abs/2606.08039)<br>**Cited [76]** | Multi-agent RL and control | E02 | https://github.com/tau-intelligence/MuJoCo-drones-gym | Seven listed environments in repository<br>Role: simulation software |
| [aerialgym2025](https://arxiv.org/abs/2503.01471)<br>**Cited [77]** | Parallel RL and control | E03 | https://github.com/ntnu-arl/aerial_gym_simulator | Modular multirotor navigation simulation<br>Role: simulation software |
| [esarbench2026](https://arxiv.org/abs/2605.01371)<br>**Cited [78]** | Agentic mission reasoning | E04 | https://4amgodvzx.github.io/ESAR.github.io | 600 tasks in 4 environments<br>Role: adjacent benchmark |
| [osprey2024](https://dynamic.robots.ox.ac.uk/datasets/oxford-osprey/)<br>**Cited [79]** | Mapping and next-best-view | E05 | https://dynamic.robots.ox.ac.uk/datasets/oxford-osprey/ | 3 industrial sites<br>Role: single-aircraft dataset |
| [uavscenes2025](https://openaccess.thecvf.com/content/ICCV2025/papers/Wang_UAVScenes_A_Multi-Modal_Dataset_for_UAVs_ICCV_2025_paper.pdf)<br>**Catalog only — not cited** | Semantic perception and localization | E08 | https://github.com/sijieaaa/UAVScenes | Derived from MARS-LVIG<br>Role: single-aircraft dataset |
| [unicamp2026](https://doi.org/10.1016/j.isprsjprs.2025.10.026)<br>**Catalog only — not cited** | Person detection | E10 | https://github.com/SimoesDP/Unicamp-UAV-Dataset | 6500 images, 58555 labeled instances; final January 2026; full author list not extracted<br>Role: adjacent perception data |
| [d2cp2026](https://ieeexplore.ieee.org/document/11618062/)<br>**Catalog only — not cited** | Dynamic partition and replanning | — | — | DJI Phantom 4 Pro and Matrice 300 RTK experiments; open archive not established<br>Role: method-only |
| [replanning2024](https://doi.org/10.1002/rob.22342)<br>**Cited [11]** | Distributed-centralized heuristic replanning | — | — | In-flight reassignment on unexpected events; public data not established<br>Role: method-only |
| [windcpp2025](https://doi.org/10.1016/j.cor.2024.106822)<br>**Catalog only — not cited** | Mixed-integer optimization | — | — | Rectangular grid search areas and wind; exact bounds<br>Role: method-only |
| [dqncoverage2025](https://www.mdpi.com/2076-3417/15/20/11211)<br>**Catalog only — not cited** | Deep Q-learning | — | — | Coverage planning; quantitative results not extracted<br>Role: method-only |
| [fdsac2024](https://doi.org/10.1016/j.neucom.2024.127904)<br>**Cited [50]** | Distributed discrete soft actor–critic | — | — | Dynamic coverage under communication constraints<br>Role: method-only |
| [voronoiattention2024](https://www.mdpi.com/2076-3417/14/17/7844)<br>**Catalog only — not cited** | Voronoi plus attention | — | — | Area coverage track planning<br>Role: method-only |
| [acopriority2026](https://link.springer.com/article/10.1007/s00500-025-11020-0)<br>**Catalog only — not cited** | Priority region allocation and ACO | — | — | Maritime SAR regional priorities<br>Role: method-only |
| [rescuemappo2026](https://www.mdpi.com/2076-3417/16/12/6086)<br>**Catalog only — not cited** | MAPPO with communication budget | — | — | Simulation; recall, efficiency and messaging cost<br>Role: method-only |
| [agicoop2026](https://arxiv.org/abs/2612.06581)<br>**Catalog only — not cited** | Air-ground-infrastructure fusion | — | — | Sample advertised; full release not established<br>Role: watchlist |
| [swarm4d2026](https://arxiv.org/abs/2606.31197)<br>**Catalog only — not cited** | Diffusion trajectory prediction and distributed NMPC | — | — | Six scenarios described; public artifact link not established<br>Role: watchlist |
| [caricreview2026](https://ieeexplore.ieee.org/abstract/document/11079769)<br>**Cited [27]** | Benchmark comparison | A14;A15 | https://github.com/ntu-aris/caric_baseline; https://github.com/merlresearch/ros2_caric | 2023 contest and 2024 workshop; not a new resource<br>Role: lineage/context |

## 8. GitHub repository register (33 normalized repositories)

Repository URLs were normalized to owner/repository pairs. Candidate and exclusion records (screening IDs beginning with S) are included; this is not a count of 33 released datasets. No live GitHub API crawl was performed for this snapshot. Stars, forks, open issues, creation/push dates, archive status, branch, and SPDX license are **not queried** rather than zero or assumed public. Repository popularity and latest push date do not prove data availability or novelty.


| Repository | Associated resource / screening IDs | Documented roles | Source URL(s) | Metadata status |
| --- | --- | --- | --- | --- |
| [acs-coder/FusionTrack](https://github.com/acs-coder/FusionTrack) | B06 | code / executable scenarios; code access | [https://github.com/acs-coder/FusionTrack](https://github.com/acs-coder/FusionTrack) | not queried |
| [AGC-Drive/AGC-Drive](https://github.com/AGC-Drive/AGC-Drive) | B04 | code / executable scenarios; code access; data / benchmark; data / benchmark access | [https://github.com/AGC-Drive/AGC-Drive](https://github.com/AGC-Drive/AGC-Drive) | not queried |
| [amirhebeish/multi-uav-formation-flight](https://github.com/amirhebeish/multi-uav-formation-flight) | S21 | candidate data/project; candidate documentation | [https://github.com/amirhebeish/multi-uav-formation-flight](https://github.com/amirhebeish/multi-uav-formation-flight) | not queried |
| [btx0424/OmniDrones](https://github.com/btx0424/OmniDrones) | E01; S16 | candidate data/project; code access | [https://github.com/btx0424/OmniDrones](https://github.com/btx0424/OmniDrones) | not queried |
| [BUAA-LAINS-LAB/BTS](https://github.com/BUAA-LAINS-LAB/BTS) | S02 | candidate documentation | [https://github.com/BUAA-LAINS-LAB/BTS](https://github.com/BUAA-LAINS-LAB/BTS) | not queried |
| [CoreSenseEU/aerostack2](https://github.com/CoreSenseEU/aerostack2) | A11 | project / companion source | [https://github.com/CoreSenseEU/aerostack2](https://github.com/CoreSenseEU/aerostack2) | not queried |
| [CoreSenseEU/tb2_project](https://github.com/CoreSenseEU/tb2_project) | A11 | code access | [https://github.com/CoreSenseEU/tb2_project](https://github.com/CoreSenseEU/tb2_project) | not queried |
| [decargroup/miluv](https://github.com/decargroup/miluv) | C04 | code / executable scenarios; code access | [https://github.com/decargroup/miluv](https://github.com/decargroup/miluv) | not queried |
| [ErcanErkalkan/Simulation](https://github.com/ErcanErkalkan/Simulation) | C11 | code access | [https://github.com/ErcanErkalkan/Simulation/tree/v0.1.0](https://github.com/ErcanErkalkan/Simulation/tree/v0.1.0) | not queried |
| [fengtt42/U2UData](https://github.com/fengtt42/U2UData) | B02 | code / executable scenarios; code access; data / benchmark; data / benchmark access | [https://github.com/fengtt42/U2UData](https://github.com/fengtt42/U2UData) | not queried |
| [huiyegit/UAV3D](https://github.com/huiyegit/UAV3D) | B01 | code / executable scenarios; code access | [https://github.com/huiyegit/UAV3D](https://github.com/huiyegit/UAV3D) | not queried |
| [konskara/TerraPlan](https://github.com/konskara/TerraPlan) | A13 | code access | [https://github.com/konskara/TerraPlan](https://github.com/konskara/TerraPlan) | not queried |
| [lunarlab-gatech/HERCULES](https://github.com/lunarlab-gatech/HERCULES) | C06 | code / executable scenarios; code access | [https://github.com/lunarlab-gatech/HERCULES](https://github.com/lunarlab-gatech/HERCULES) | not queried |
| [merlresearch/ros2_caric](https://github.com/merlresearch/ros2_caric) | A15 | code access | [https://github.com/merlresearch/ros2_caric](https://github.com/merlresearch/ros2_caric) | not queried |
| [namurproject/SAREnv](https://github.com/namurproject/SAREnv) | A04 | code / executable scenarios; code access | [https://github.com/namurproject/SAREnv](https://github.com/namurproject/SAREnv) | not queried |
| [NKU-MobFly-Robotics/GVP-MREP](https://github.com/NKU-MobFly-Robotics/GVP-MREP) | A12 | code access | [https://github.com/NKU-MobFly-Robotics/GVP-MREP](https://github.com/NKU-MobFly-Robotics/GVP-MREP) | not queried |
| [ntnu-arl/aerial_gym_simulator](https://github.com/ntnu-arl/aerial_gym_simulator) | E03 | code access | [https://github.com/ntnu-arl/aerial_gym_simulator](https://github.com/ntnu-arl/aerial_gym_simulator) | not queried |
| [ntu-aris/caric_baseline](https://github.com/ntu-aris/caric_baseline) | A14 | code access | [https://github.com/ntu-aris/caric_baseline](https://github.com/ntu-aris/caric_baseline) | not queried |
| [reso1/LS-MCPP](https://github.com/reso1/LS-MCPP) | S10 | candidate data/project | [https://github.com/reso1/LS-MCPP](https://github.com/reso1/LS-MCPP) | not queried |
| [Robotics-STAR-Lab/SOAR](https://github.com/Robotics-STAR-Lab/SOAR) | A01 | code / executable scenarios; code access | [https://github.com/Robotics-STAR-Lab/SOAR](https://github.com/Robotics-STAR-Lab/SOAR) | not queried |
| [savvas-ap/mCPP-optimized-DARP](https://github.com/savvas-ap/mCPP-optimized-DARP) | S22 | candidate data/project; candidate documentation | [https://github.com/savvas-ap/mCPP-optimized-DARP](https://github.com/savvas-ap/mCPP-optimized-DARP) | not queried |
| [sijieaaa/UAVScenes](https://github.com/sijieaaa/UAVScenes) | E08; S07; S14 | candidate data/project; candidate documentation; code access; primary source | [https://github.com/sijieaaa/UAVScenes](https://github.com/sijieaaa/UAVScenes) | not queried |
| [SimoesDP/Unicamp-UAV-Dataset](https://github.com/SimoesDP/Unicamp-UAV-Dataset) | E10 | data / benchmark access | [https://github.com/SimoesDP/Unicamp-UAV-Dataset](https://github.com/SimoesDP/Unicamp-UAV-Dataset) | not queried |
| [Smarome/UCDNet](https://github.com/Smarome/UCDNet) | B10 | code access; data / benchmark access | [https://github.com/Smarome/UCDNet](https://github.com/Smarome/UCDNet) | not queried |
| [soc12/mUDAI](https://github.com/soc12/mUDAI) | A10 | code access | [https://github.com/soc12/mUDAI](https://github.com/soc12/mUDAI) | not queried |
| [tau-intelligence/MuJoCo-drones-gym](https://github.com/tau-intelligence/MuJoCo-drones-gym) | E02 | code access; scale evidence | [https://github.com/tau-intelligence/MuJoCo-drones-gym](https://github.com/tau-intelligence/MuJoCo-drones-gym) | not queried |
| [Truck-runmarathon/CAS_MSRS_Dataset](https://github.com/Truck-runmarathon/CAS_MSRS_Dataset) | C05 | data / benchmark; data / benchmark access | [https://github.com/Truck-runmarathon/CAS_MSRS_Dataset](https://github.com/Truck-runmarathon/CAS_MSRS_Dataset) | not queried |
| [VjiaLi/V2U4Real](https://github.com/VjiaLi/V2U4Real) | B08 | code / executable scenarios; code access; data / benchmark; data / benchmark access | [https://github.com/VjiaLi/V2U4Real](https://github.com/VjiaLi/V2U4Real) | not queried |
| [wang-jh18-SVM/Griffin](https://github.com/wang-jh18-SVM/Griffin) | B09 | code / executable scenarios; code access | [https://github.com/wang-jh18-SVM/Griffin](https://github.com/wang-jh18-SVM/Griffin) | not queried |
| [YunzeSong/Multi-UAVs-Task-Allocation-Algorithms](https://github.com/YunzeSong/Multi-UAVs-Task-Allocation-Algorithms) | A03 | code / executable scenarios; code access | [https://github.com/YunzeSong/Multi-UAVs-Task-Allocation-Algorithms](https://github.com/YunzeSong/Multi-UAVs-Task-Allocation-Algorithms) | not queried |
| [zhajirong/AirCopBench](https://github.com/zhajirong/AirCopBench) | B07 | code / executable scenarios; code access | [https://github.com/zhajirong/AirCopBench](https://github.com/zhajirong/AirCopBench) | not queried |
| [zhangsheng93/MultiUAV-Plat](https://github.com/zhangsheng93/MultiUAV-Plat) | A06 | code / executable scenarios; code access; data / benchmark; data / benchmark access | [https://github.com/zhangsheng93/MultiUAV-Plat](https://github.com/zhangsheng93/MultiUAV-Plat) | not queried |
| [Zhengzijie/POMDP-IPSO](https://github.com/Zhengzijie/POMDP-IPSO) | A07 | code / executable scenarios; code access; data / benchmark; data / benchmark access | [https://github.com/Zhengzijie/POMDP-IPSO](https://github.com/Zhengzijie/POMDP-IPSO) | not queried |


## 9. Original catalog URL register (200 unique exact URLs; 490 associations)

Each exact URL in the 24 December catalog snapshot is listed once below, with its domain, associated owners, roles and evidence. Distinct DOI, landing page, repository and data links for the same work can coexist. Candidate/exclusion routes remain labeled by screening ID. Old associations, including those of superseded studies or preprints, are preserved as historical documentation, not current citation recommendations. The list does not establish successful HTTP retrieval or perpetual availability. Additional reference links for the revised manuscript are separated in Section 9.3; they are excluded from the 200/490 snapshot statistics.


### 9.1 URL distribution by domain


| Domain | Unique URLs |
| --- | --- |
| doi.org | 84 |
| github.com | 33 |
| zenodo.org | 23 |
| arxiv.org | 10 |
| huggingface.co | 7 |
| www.mdpi.com | 5 |
| ieeexplore.ieee.org | 4 |
| data.mendeley.com | 2 |
| datasetcatalog.nlm.nih.gov | 2 |
| link.springer.com | 2 |
| openaccess.thecvf.com | 2 |
| research-information.bris.ac.uk | 2 |
| 4amgodvzx.github.io | 1 |
| agc-drive.github.io | 1 |
| benchmark-radar.org | 1 |
| data.bris.ac.uk | 1 |
| dblp.org | 1 |
| decargroup.github.io | 1 |
| dynamic.robots.ox.ac.uk | 1 |
| embodiedcity.github.io | 1 |
| fengtt42.github.io | 1 |
| huiyegit.github.io | 1 |
| lunarlab-gatech.github.io | 1 |
| ntu-aris.github.io | 1 |
| papers.neurips.cc | 1 |
| papers.nips.cc | 1 |
| pengyu-team.github.io | 1 |
| pmc.ncbi.nlm.nih.gov | 1 |
| purr.purdue.edu | 1 |
| robotic-esp.com | 1 |
| shadow.merl.com | 1 |
| siheng-chen.github.io | 1 |
| sysu-star.github.io | 1 |
| www.nature.com | 1 |
| www.sciencedirect.com | 1 |
| zhangsheng93.github.io | 1 |


### 9.2 All unique URLs and their original associations

Each association identifies the resource, citation key or screening decision, its role and evidence status. Evidence notes are retained by association (identical notes may be grouped to avoid repeating text).


#### URLs 1–50


| URL ID | Exact URL | Domain | Associations | Owner — role / evidence notes |
| --- | --- | --- | --- | --- |
| U001 | [https://4amgodvzx.github.io/ESAR.github.io](https://4amgodvzx.github.io/ESAR.github.io) | 4amgodvzx.github.io | 2 | E04 — data / benchmark access; E04 — project / companion source<br>Evidence: paper_documented; Single-agent capability; no verified multi-UAV coordination, resource files not downloaded. |
| U002 | [https://agc-drive.github.io/](https://agc-drive.github.io/) | agc-drive.github.io | 2 | B04 — project / companion source; B04 — project / catalog<br>Evidence: landing_retrieved; Final paper: 350 scenes, 80k LiDAR, 360k images; repository lists LiDAR-only download, PNG coming soon, radar processing. Preprint counts differ. |
| U003 | [https://arxiv.org/abs/2403.01225](https://arxiv.org/abs/2403.01225) | arxiv.org | 2 | A14 — primary source<br>Evidence: documentary source; Not a new 2024 raw dataset; original benchmark not recounted.<br>caricbaseline2024 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; planner code |
| U004 | [https://arxiv.org/abs/2408.05808](https://arxiv.org/abs/2408.05808) | arxiv.org | 2 | A12 — primary source<br>Evidence: documentary source; Algorithm implementation; separate raw flight dataset not established.<br>gvpmrep2024 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; planner code |
| U005 | [https://arxiv.org/abs/2409.02738](https://arxiv.org/abs/2409.02738) | arxiv.org | 5 | A01 — primary source<br>Evidence: documentary source; Planner and scenario examples; no separate sensor dataset counted.<br>soar2024 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>A01 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>soar2024 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test.<br>soar2024 — reported outcome<br>Evidence: source-reported comparison; Four UAVs; two simulated reconstruction scenes |
| U006 | [https://arxiv.org/abs/2503.01471](https://arxiv.org/abs/2503.01471) | arxiv.org | 2 | E03 — primary source<br>Evidence: documentary source; Parallel environments do not imply interacting drone fleets.<br>aerialgym2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; simulation software |
| U007 | [https://arxiv.org/abs/2505.18727](https://arxiv.org/abs/2505.18727) | arxiv.org | 4 | B06 — primary source<br>Evidence: documentary source; ECCV 2026; paper text via arXiv; count released annotated subset.<br>fusiontrack2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>B06 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>fusiontrack2026 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U008 | [https://arxiv.org/abs/2507.17519](https://arxiv.org/abs/2507.17519) | arxiv.org | 2 | A13 — primary source<br>Evidence: documentary source; Preprint and code; do not infer raw datasets or multi-UAV field fleet size.<br>terraplan2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; planner code |
| U009 | [https://arxiv.org/abs/2605.01371](https://arxiv.org/abs/2605.01371) | arxiv.org | 3 | E04 — primary source<br>Evidence: documentary source; Single-agent capability; no verified multi-UAV coordination, resource files not downloaded.<br>esarbench2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; adjacent benchmark<br>E04 — scale evidence<br>Evidence: source-reported quantity; Individual-UAV rescue tasks, paper-reported |
| U010 | [https://arxiv.org/abs/2606.08039](https://arxiv.org/abs/2606.08039) | arxiv.org | 2 | E02 — primary source<br>Evidence: documentary source; Preprint; no standardized area coverage benchmark established.<br>mujocodrones2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; simulation software |
| U011 | [https://arxiv.org/abs/2606.31197](https://arxiv.org/abs/2606.31197) | arxiv.org | 2 | swarm4d2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; watchlist<br>S12 — candidate documentation<br>Evidence: screening only; watchlist |
| U012 | [https://arxiv.org/abs/2612.06581](https://arxiv.org/abs/2612.06581) | arxiv.org | 3 | agicoop2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; watchlist<br>S03 — candidate documentation<br>Evidence: screening only; pending<br>S11 — candidate documentation<br>Evidence: screening only; watchlist |
| U013 | [https://benchmark-radar.org/records/datacite/10.6084/m9.figshare.35289340.v1/](https://benchmark-radar.org/records/datacite/10.6084/m9.figshare.35289340.v1/) | benchmark-radar.org | 1 | S01 — candidate documentation<br>Evidence: screening only; pending |
| U014 | [https://data.bris.ac.uk/data/en_GB/dataset/2k50yyk57qlrj27r4abckbrsfr](https://data.bris.ac.uk/data/en_GB/dataset/2k50yyk57qlrj27r4abckbrsfr) | data.bris.ac.uk | 2 | A04 — data / benchmark access; A04 — data / benchmark<br>Evidence: landing_retrieved; 2026 archive, primary 2025 paper; archive indexed by university. |
| U015 | [https://data.mendeley.com/datasets/2przkb88h2/1](https://data.mendeley.com/datasets/2przkb88h2/1) | data.mendeley.com | 4 | D03 — primary source<br>Evidence: documentary source; Routing constraint transfer only; not proof of cooperative aerial sensing.<br>D03 — data / benchmark access<br>Evidence: archive_listed; Routing constraint transfer only; not proof of cooperative aerial sensing.<br>pickup2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; routing instances<br>D03 — scale evidence<br>Evidence: source-reported quantity; Small-instance archive |
| U016 | [https://data.mendeley.com/datasets/ygxgwrfmvp/1](https://data.mendeley.com/datasets/ygxgwrfmvp/1) | data.mendeley.com | 4 | D02 — primary source<br>Evidence: documentary source; Not coverage footprints or actual drone telemetry; benchmark generation lineage.<br>D02 — data / benchmark access<br>Evidence: archive_listed; Not coverage footprints or actual drone telemetry; benchmark generation lineage.<br>mdrpp2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; routing instances<br>D02 — scale evidence<br>Evidence: source-reported quantity; MDRP.rar archive |
| U017 | [https://datasetcatalog.nlm.nih.gov/dataset?q=0001204085](https://datasetcatalog.nlm.nih.gov/dataset?q=0001204085) | datasetcatalog.nlm.nih.gov | 2 | B03 — project / companion source; B03 — project / catalog<br>Evidence: primary_record_indexed; NLM confirms Figshare deposit and license; direct DOI retrieval unsuccessful. |
| U018 | [https://datasetcatalog.nlm.nih.gov/dataset?q=0001989943](https://datasetcatalog.nlm.nih.gov/dataset?q=0001989943) | datasetcatalog.nlm.nih.gov | 3 | E09 — primary source<br>Evidence: documentary source; Primary DOI indexed but direct retrieval not established; no mission trajectories.<br>airesq2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; adjacent SAR imagery<br>E09 — scale evidence<br>Evidence: source-reported quantity; NLM-indexed AIResQ benchmark |
| U019 | [https://dblp.org/rec/conf/aaai/WangCZZHYZHXW26](https://dblp.org/rec/conf/aaai/WangCZZHYZHXW26) | dblp.org | 4 | B09 — primary source<br>Evidence: documentary source; 2025 v1 deposit and 2026 final AAAI publication; heterogeneous setting.<br>griffin2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>B09 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>griffin2026 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U020 | [https://decargroup.github.io/miluv/](https://decargroup.github.io/miluv/) | decargroup.github.io | 2 | C04 — project / companion source; C04 — project / catalog<br>Evidence: landing_retrieved; NLM indexes 2025 deposit; final article and devkit confirm link. |
| U021 | [https://doi.org/10.1002/rob.22342](https://doi.org/10.1002/rob.22342) | doi.org | 2 | replanning2024 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; method-only<br>replanning2024 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U022 | [https://doi.org/10.1007/s00500-025-11020-0](https://doi.org/10.1007/s00500-025-11020-0) | doi.org | 1 | acopriority2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U023 | [https://doi.org/10.1007/s10791-026-10675-z](https://doi.org/10.1007/s10791-026-10675-z) | doi.org | 1 | zheng2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U024 | [https://doi.org/10.1016/j.adhoc.2024.103520](https://doi.org/10.1016/j.adhoc.2024.103520) | doi.org | 3 | guven2024 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; method context<br>guven2024 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>guven2024 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U025 | [https://doi.org/10.1016/j.adhoc.2025.103966](https://doi.org/10.1016/j.adhoc.2025.103966) | doi.org | 3 | kumari2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; method context<br>kumari2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>kumari2025 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U026 | [https://doi.org/10.1016/j.cja.2025.103558](https://doi.org/10.1016/j.cja.2025.103558) | doi.org | 1 | S04 — candidate documentation<br>Evidence: screening only; pending |
| U027 | [https://doi.org/10.1016/j.cor.2024.106822](https://doi.org/10.1016/j.cor.2024.106822) | doi.org | 2 | windcpp2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; method-only<br>windcpp2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U028 | [https://doi.org/10.1016/j.ins.2026.123660](https://doi.org/10.1016/j.ins.2026.123660) | doi.org | 3 | yuan2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; method context<br>yuan2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>yuan2026 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U029 | [https://doi.org/10.1016/j.isprsjprs.2025.10.026](https://doi.org/10.1016/j.isprsjprs.2025.10.026) | doi.org | 3 | E10 — primary source<br>Evidence: documentary source; Human detection supports sensing module but not coverage.<br>unicamp2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; adjacent perception data<br>unicamp2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U030 | [https://doi.org/10.1016/j.jag.2026.105387](https://doi.org/10.1016/j.jag.2026.105387) | doi.org | 6 | C05 — primary source<br>Evidence: documentary source; GitHub data landing links Baidu Netdisk; not algorithm code release.<br>msrs2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>msrs2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>C05 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>msrs2026 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test.<br>msrs2026 — reported outcome<br>Evidence: source-reported comparison; Four real-world mapping datasets |
| U031 | [https://doi.org/10.1016/j.jiixd.2026.08.005](https://doi.org/10.1016/j.jiixd.2026.08.005) | doi.org | 3 | zhang2026survey — literature / dataset record<br>Evidence: bibliographic or deposit evidence; related review<br>zhang2026survey — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>zhang2026survey — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U032 | [https://doi.org/10.1016/j.neucom.2024.127904](https://doi.org/10.1016/j.neucom.2024.127904) | doi.org | 2 | fdsac2024 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; method-only<br>fdsac2024 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U033 | [https://doi.org/10.1016/j.phycom.2025.102898](https://doi.org/10.1016/j.phycom.2025.102898) | doi.org | 3 | shang2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; method context<br>shang2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>shang2025 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U034 | [https://doi.org/10.1016/j.robot.2025.105297](https://doi.org/10.1016/j.robot.2025.105297) | doi.org | 3 | A10 — project / companion source<br>Evidence: archive_listed; Images and maps are not necessarily a complete synchronized multi-agent trajectory log.<br>mudai_paper2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; algorithm with data and code<br>mudai_paper2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U035 | [https://doi.org/10.1016/j.vehcom.2026.101043](https://doi.org/10.1016/j.vehcom.2026.101043) | doi.org | 3 | ejaz2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; related review<br>ejaz2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>ejaz2026 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U036 | [https://doi.org/10.1038/s41597-025-04808-0](https://doi.org/10.1038/s41597-025-04808-0) | doi.org | 5 | C01 — primary source<br>Evidence: documentary source; Figshare landing resolves; prescribed formations and UWB measurements.<br>uwbcluster2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>uwbcluster2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>C01 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>uwbcluster2025 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U037 | [https://doi.org/10.1038/s41597-025-06204-0](https://doi.org/10.1038/s41597-025-06204-0) | doi.org | 1 | m3ot2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U038 | [https://doi.org/10.1093/jcde/qwaf031](https://doi.org/10.1093/jcde/qwaf031) | doi.org | 3 | cao2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; method context<br>cao2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>cao2025 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U039 | [https://doi.org/10.1109/CNS66487.2025.11194990](https://doi.org/10.1109/CNS66487.2025.11194990) | doi.org | 5 | C03 — primary source<br>Evidence: documentary source; Record indexed; direct open unsuccessful; network component only.<br>uavids2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>uavids2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>C03 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>uavids2025 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U040 | [https://doi.org/10.1109/ICAR65334.2025.11338748](https://doi.org/10.1109/ICAR65334.2025.11338748) | doi.org | 3 | salinas2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; method context<br>salinas2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>salinas2025 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U041 | [https://doi.org/10.1109/ICCA69928.2026.11618062](https://doi.org/10.1109/ICCA69928.2026.11618062) | doi.org | 1 | d2cp2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U042 | [https://doi.org/10.1109/IROS58592.2024.10801613](https://doi.org/10.1109/IROS58592.2024.10801613) | doi.org | 2 | A12 — project / companion source<br>Evidence: repository_documented; Algorithm implementation; separate raw flight dataset not established.<br>gvpmrep2024 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U043 | [https://doi.org/10.1109/JSEN.2025.3580995](https://doi.org/10.1109/JSEN.2025.3580995) | doi.org | 3 | chen2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; method context<br>chen2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>chen2025 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U044 | [https://doi.org/10.1109/LRA.2024.3356168](https://doi.org/10.1109/LRA.2024.3356168) | doi.org | 1 | omnidrones2024 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U045 | [https://doi.org/10.1109/TGRS.2024.3517594](https://doi.org/10.1109/TGRS.2024.3517594) | doi.org | 1 | ucdnet2024 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U046 | [https://doi.org/10.1145/3664647.3681151](https://doi.org/10.1145/3664647.3681151) | doi.org | 5 | B02 — primary source<br>Evidence: documentary source; Data download instructions; predecessor of U2UData+.<br>u2udata2024 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>u2udata2024 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>B02 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>u2udata2024 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U047 | [https://doi.org/10.1177/02783649251405898](https://doi.org/10.1177/02783649251405898) | doi.org | 1 | miluv2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U048 | [https://doi.org/10.1609/aaai.v40i12.37951](https://doi.org/10.1609/aaai.v40i12.37951) | doi.org | 1 | griffin2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U049 | [https://doi.org/10.1609/aaai.v40i2.37126](https://doi.org/10.1609/aaai.v40i2.37126) | doi.org | 6 | B07 — primary source<br>Evidence: documentary source; Repository lists June 2026 correction. VQA is not coverage.<br>aircop2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>aircop2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>B07 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>aircop2026 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test.<br>aircop2026 — reported outcome<br>Evidence: source-reported comparison; 40 multimodal language models |
| U050 | [https://doi.org/10.1609/aaai.v40i3.37158](https://doi.org/10.1609/aaai.v40i3.37158) | doi.org | 5 | B05 — primary source<br>Evidence: documentary source; 2026 final paper, 2025 preprint; extends U2UData. Code link not separately verified.<br>u2uplus2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>u2uplus2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>B05 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>u2uplus2026 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |


#### URLs 51–100


| URL ID | Exact URL | Domain | Associations | Owner — role / evidence notes |
| --- | --- | --- | --- | --- |
| U051 | [https://doi.org/10.17632/2przkb88h2.1](https://doi.org/10.17632/2przkb88h2.1) | doi.org | 1 | pickup2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U052 | [https://doi.org/10.17632/ygxgwrfmvp.1](https://doi.org/10.17632/ygxgwrfmvp.1) | doi.org | 1 | mdrpp2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U053 | [https://doi.org/10.25452/figshare.plus.28386041.v1](https://doi.org/10.25452/figshare.plus.28386041.v1) | doi.org | 5 | C04 — data / benchmark access; C04 — data / benchmark<br>Evidence: landing_retrieved; NLM indexes 2025 deposit; final article and devkit confirm link.<br>miluvdata2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>miluvdata2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>miluvdata2025 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U054 | [https://doi.org/10.3390/app14177844](https://doi.org/10.3390/app14177844) | doi.org | 1 | voronoiattention2024 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U055 | [https://doi.org/10.3390/app152011211](https://doi.org/10.3390/app152011211) | doi.org | 1 | dqncoverage2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U056 | [https://doi.org/10.3390/app16126086](https://doi.org/10.3390/app16126086) | doi.org | 1 | rescuemappo2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U057 | [https://doi.org/10.3390/drones10010011](https://doi.org/10.3390/drones10010011) | doi.org | 3 | li2026survey — literature / dataset record<br>Evidence: bibliographic or deposit evidence; related review<br>li2026survey — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>li2026survey — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U058 | [https://doi.org/10.3390/drones10010058](https://doi.org/10.3390/drones10010058) | doi.org | 1 | taher2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U059 | [https://doi.org/10.3390/drones9010075](https://doi.org/10.3390/drones9010075) | doi.org | 3 | alqefari2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; related review<br>alqefari2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>alqefari2025 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U060 | [https://doi.org/10.3390/drones9020080](https://doi.org/10.3390/drones9020080) | doi.org | 5 | C02 — primary source<br>Evidence: documentary source; Indexed Zenodo record describes collaborative forest mapping; direct retrieval limited.<br>forestry2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>forestry2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>C02 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>forestry2025 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U061 | [https://doi.org/10.3390/drones9040263](https://doi.org/10.3390/drones9040263) | doi.org | 3 | rahman2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; related review<br>rahman2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>rahman2025 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U062 | [https://doi.org/10.3390/drones9080530](https://doi.org/10.3390/drones9080530) | doi.org | 1 | song2025alloc — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U063 | [https://doi.org/10.3390/drones9090628](https://doi.org/10.3390/drones9090628) | doi.org | 1 | sarenv2025paper — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U064 | [https://doi.org/10.3390/jsan13050047](https://doi.org/10.3390/jsan13050047) | doi.org | 3 | ghauri2024 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; related review<br>ghauri2024 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>ghauri2024 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U065 | [https://doi.org/10.48550/arXiv.2403.01225](https://doi.org/10.48550/arXiv.2403.01225) | doi.org | 1 | caricbaseline2024 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U066 | [https://doi.org/10.48550/arXiv.2503.01471](https://doi.org/10.48550/arXiv.2503.01471) | doi.org | 1 | aerialgym2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U067 | [https://doi.org/10.48550/arXiv.2507.17519](https://doi.org/10.48550/arXiv.2507.17519) | doi.org | 1 | terraplan2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U068 | [https://doi.org/10.48550/arXiv.2605.01371](https://doi.org/10.48550/arXiv.2605.01371) | doi.org | 1 | esarbench2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U069 | [https://doi.org/10.48550/arXiv.2606.08039](https://doi.org/10.48550/arXiv.2606.08039) | doi.org | 1 | mujocodrones2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U070 | [https://doi.org/10.48550/arXiv.2606.22756](https://doi.org/10.48550/arXiv.2606.22756) | doi.org | 5 | C06 — primary source<br>Evidence: documentary source; Preprint; active mixed aerial-ground simulator and generated benchmark.<br>hercules2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>hercules2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>C06 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>hercules2026 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U071 | [https://doi.org/10.48550/arXiv.2606.31073](https://doi.org/10.48550/arXiv.2606.31073) | doi.org | 6 | A06 — primary source<br>Evidence: documentary source; Preprint; benchmark via GitHub release assets.<br>multiuavplat2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>multiuavplat2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>A06 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>multiuavplat2026 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test.<br>multiuavplat2026 — reported outcome<br>Evidence: source-reported comparison; 75 sessions; 1,500 tasks |
| U072 | [https://doi.org/10.48550/arXiv.2606.31197](https://doi.org/10.48550/arXiv.2606.31197) | doi.org | 1 | swarm4d2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U073 | [https://doi.org/10.48550/arXiv.2612.06581](https://doi.org/10.48550/arXiv.2612.06581) | doi.org | 1 | agicoop2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U074 | [https://doi.org/10.52202/079017-1760](https://doi.org/10.52202/079017-1760) | doi.org | 1 | uav3d2024 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U075 | [https://doi.org/10.52202/085713-3358](https://doi.org/10.52202/085713-3358) | doi.org | 1 | agc2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U076 | [https://doi.org/10.5281/zenodo.13692267](https://doi.org/10.5281/zenodo.13692267) | doi.org | 1 | fanghets2024 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U077 | [https://doi.org/10.5281/zenodo.13768604](https://doi.org/10.5281/zenodo.13768604) | doi.org | 1 | uvdar2024 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U078 | [https://doi.org/10.5281/zenodo.13866483](https://doi.org/10.5281/zenodo.13866483) | doi.org | 1 | mudai_data2024 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U079 | [https://doi.org/10.5281/zenodo.14701641](https://doi.org/10.5281/zenodo.14701641) | doi.org | 3 | forestrydata2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>forestrydata2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>forestrydata2025 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U080 | [https://doi.org/10.5281/zenodo.14796964](https://doi.org/10.5281/zenodo.14796964) | doi.org | 1 | pastel2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U081 | [https://doi.org/10.5281/zenodo.14979685](https://doi.org/10.5281/zenodo.14979685) | doi.org | 1 | grapeslam2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U082 | [https://doi.org/10.5281/zenodo.15853476](https://doi.org/10.5281/zenodo.15853476) | doi.org | 1 | bsbtrain2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U083 | [https://doi.org/10.5281/zenodo.16038089](https://doi.org/10.5281/zenodo.16038089) | doi.org | 5 | A02 — primary source<br>Evidence: documentary source; ROI and planned waypoints, not measured trajectories.<br>roi2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>roi2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>A02 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>roi2025 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U084 | [https://doi.org/10.5281/zenodo.16299533](https://doi.org/10.5281/zenodo.16299533) | doi.org | 1 | bsbtest2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U085 | [https://doi.org/10.5281/zenodo.16743975](https://doi.org/10.5281/zenodo.16743975) | doi.org | 1 | msuav2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U086 | [https://doi.org/10.5281/zenodo.16992976](https://doi.org/10.5281/zenodo.16992976) | doi.org | 1 | idf2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U087 | [https://doi.org/10.5281/zenodo.17405074](https://doi.org/10.5281/zenodo.17405074) | doi.org | 2 | E09 — data / benchmark access<br>Evidence: primary_record_indexed; Primary DOI indexed but direct retrieval not established; no mission trajectories.<br>airesq2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U088 | [https://doi.org/10.5281/zenodo.17903051](https://doi.org/10.5281/zenodo.17903051) | doi.org | 1 | pantheon2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U089 | [https://doi.org/10.5281/zenodo.19373220](https://doi.org/10.5281/zenodo.19373220) | doi.org | 5 | C07 — primary source<br>Evidence: documentary source; Version 2 network traces; mission coupling needed.<br>fanet2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>fanet2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>C07 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>fanet2026 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U090 | [https://doi.org/10.5281/zenodo.19677071](https://doi.org/10.5281/zenodo.19677071) | doi.org | 1 | msuavpaper2025 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U091 | [https://doi.org/10.5281/zenodo.19737360](https://doi.org/10.5281/zenodo.19737360) | doi.org | 5 | A08 — primary source<br>Evidence: documentary source; Simulated high-level coordination, not physical 500-UAV fleet.<br>swarmsteward2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>swarmsteward2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>A08 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>swarmsteward2026 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U092 | [https://doi.org/10.5281/zenodo.19999071](https://doi.org/10.5281/zenodo.19999071) | doi.org | 1 | fanetsim2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U093 | [https://doi.org/10.5281/zenodo.20369732](https://doi.org/10.5281/zenodo.20369732) | doi.org | 1 | fanetartifact2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U094 | [https://doi.org/10.5281/zenodo.20378479](https://doi.org/10.5281/zenodo.20378479) | doi.org | 1 | poc2_2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U095 | [https://doi.org/10.5281/zenodo.20643214](https://doi.org/10.5281/zenodo.20643214) | doi.org | 5 | A09 — primary source<br>Evidence: documentary source; 2026 v1; twelve outdoor runs; source training images not redistributed; separate field extension; indexed Zenodo record lists files.<br>swarmfield2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>swarmfield2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>A09 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>swarmfield2026 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U096 | [https://doi.org/10.5281/zenodo.22784576](https://doi.org/10.5281/zenodo.22784576) | doi.org | 1 | mvdrp2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U097 | [https://doi.org/10.5281/zenodo.23243295](https://doi.org/10.5281/zenodo.23243295) | doi.org | 1 | coresense2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test. |
| U098 | [https://doi.org/10.5455/jjcit.71-1769200515](https://doi.org/10.5455/jjcit.71-1769200515) | doi.org | 3 | fanetpaper2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>fanetpaper2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>fanetpaper2026 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U099 | [https://doi.org/10.5523/bris.2k50yyk57qlrj27r4abckbrsfr](https://doi.org/10.5523/bris.2k50yyk57qlrj27r4abckbrsfr) | doi.org | 3 | sarenv2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>sarenv2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>sarenv2026 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U100 | [https://doi.org/10.6084/m9.figshare.28121846](https://doi.org/10.6084/m9.figshare.28121846) | doi.org | 2 | C01 — data / benchmark access; C01 — data / benchmark<br>Evidence: landing_retrieved; Figshare landing resolves; prescribed formations and UWB measurements. |


#### URLs 101–150


| URL ID | Exact URL | Domain | Associations | Owner — role / evidence notes |
| --- | --- | --- | --- | --- |
| U101 | [https://doi.org/10.6084/m9.figshare.28308887.v1](https://doi.org/10.6084/m9.figshare.28308887.v1) | doi.org | 2 | B03 — data / benchmark access; B03 — data / benchmark<br>Evidence: primary_record_indexed; NLM confirms Figshare deposit and license; direct DOI retrieval unsuccessful. |
| U102 | [https://doi.org/10.6084/m9.figshare.30787730](https://doi.org/10.6084/m9.figshare.30787730) | doi.org | 2 | A05 — data / benchmark access; A05 — data / benchmark<br>Evidence: publisher_documented; Publisher names Figshare DOI; direct landing retrieval unsuccessful; extra scripts on request. |
| U103 | [https://doi.org/10.6084/m9.figshare.35289340.v1](https://doi.org/10.6084/m9.figshare.35289340.v1) | doi.org | 1 | S01 — candidate data/project<br>Evidence: screening only; pending |
| U104 | [https://doi.org/10.7641/CTA.2024.40006](https://doi.org/10.7641/CTA.2024.40006) | doi.org | 3 | sun2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; related review<br>sun2026 — DOI identifier<br>Evidence: identifier recorded; Not a live resolver test.<br>sun2026 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U105 | [https://dynamic.robots.ox.ac.uk/datasets/oxford-osprey/](https://dynamic.robots.ox.ac.uk/datasets/oxford-osprey/) | dynamic.robots.ox.ac.uk | 4 | E05 — primary source<br>Evidence: documentary source; Multi-session is not multi-UAV; use for geometry and SLAM calibration.<br>E05 — data / benchmark access<br>Evidence: repository_documented; Multi-session is not multi-UAV; use for geometry and SLAM calibration.<br>osprey2024 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; single-aircraft dataset<br>E05 — scale evidence<br>Evidence: source-reported quantity; Single aircraft multi-session surveys |
| U106 | [https://embodiedcity.github.io/AirCopBench/](https://embodiedcity.github.io/AirCopBench/) | embodiedcity.github.io | 2 | B07 — project / companion source; B07 — project / catalog<br>Evidence: landing_retrieved; Repository lists June 2026 correction. VQA is not coverage. |
| U107 | [https://fengtt42.github.io/U2UData-2/](https://fengtt42.github.io/U2UData-2/) | fengtt42.github.io | 2 | B05 — project / companion source; B05 — project / catalog<br>Evidence: landing_retrieved; 2026 final paper, 2025 preprint; extends U2UData. Code link not separately verified. |
| U108 | [https://github.com/AGC-Drive/AGC-Drive](https://github.com/AGC-Drive/AGC-Drive) | github.com | 4 | B04 — data / benchmark access; B04 — code access; B04 — data / benchmark; B04 — code / executable scenarios<br>Evidence: landing_retrieved; Final paper: 350 scenes, 80k LiDAR, 360k images; repository lists LiDAR-only download, PNG coming soon, radar processing. Preprint counts differ. |
| U109 | [https://github.com/BUAA-LAINS-LAB/BTS](https://github.com/BUAA-LAINS-LAB/BTS) | github.com | 1 | S02 — candidate documentation<br>Evidence: screening only; pending |
| U110 | [https://github.com/CoreSenseEU/aerostack2](https://github.com/CoreSenseEU/aerostack2) | github.com | 1 | A11 — project / companion source<br>Evidence: archive_listed; Replay cannot establish a new planner's causal performance without execution; indoor testbed. |
| U111 | [https://github.com/CoreSenseEU/tb2_project](https://github.com/CoreSenseEU/tb2_project) | github.com | 1 | A11 — code access<br>Evidence: archive_listed; Replay cannot establish a new planner's causal performance without execution; indoor testbed. |
| U112 | [https://github.com/ErcanErkalkan/Simulation/tree/v0.1.0](https://github.com/ErcanErkalkan/Simulation/tree/v0.1.0) | github.com | 1 | C11 — code access<br>Evidence: archive_listed; Not independent physical swarm data; routing simulation needs planner integration. |
| U113 | [https://github.com/NKU-MobFly-Robotics/GVP-MREP](https://github.com/NKU-MobFly-Robotics/GVP-MREP) | github.com | 1 | A12 — code access<br>Evidence: repository_documented; Algorithm implementation; separate raw flight dataset not established. |
| U114 | [https://github.com/Robotics-STAR-Lab/SOAR](https://github.com/Robotics-STAR-Lab/SOAR) | github.com | 2 | A01 — code access; A01 — code / executable scenarios<br>Evidence: landing_retrieved; Planner and scenario examples; no separate sensor dataset counted. |
| U115 | [https://github.com/SimoesDP/Unicamp-UAV-Dataset](https://github.com/SimoesDP/Unicamp-UAV-Dataset) | github.com | 1 | E10 — data / benchmark access<br>Evidence: paper_documented; Human detection supports sensing module but not coverage. |
| U116 | [https://github.com/Smarome/UCDNet](https://github.com/Smarome/UCDNet) | github.com | 2 | B10 — data / benchmark access; B10 — code access<br>Evidence: repository_documented; Dataset route via project; older comparison CoPerception-UAV not recounted; no coverage metric. |
| U117 | [https://github.com/Truck-runmarathon/CAS_MSRS_Dataset](https://github.com/Truck-runmarathon/CAS_MSRS_Dataset) | github.com | 2 | C05 — data / benchmark access; C05 — data / benchmark<br>Evidence: landing_retrieved; GitHub data landing links Baidu Netdisk; not algorithm code release. |
| U118 | [https://github.com/VjiaLi/V2U4Real](https://github.com/VjiaLi/V2U4Real) | github.com | 4 | B08 — data / benchmark access; B08 — code access; B08 — data / benchmark; B08 — code / executable scenarios<br>Evidence: landing_retrieved; README reports July 2026 links; archive completeness not tested. |
| U119 | [https://github.com/YunzeSong/Multi-UAVs-Task-Allocation-Algorithms](https://github.com/YunzeSong/Multi-UAVs-Task-Allocation-Algorithms) | github.com | 2 | A03 — code access; A03 — code / executable scenarios<br>Evidence: publisher_documented; Paper explicitly names implementation; direct repository retrieval unsuccessful. |
| U120 | [https://github.com/Zhengzijie/POMDP-IPSO](https://github.com/Zhengzijie/POMDP-IPSO) | github.com | 4 | A07 — data / benchmark access; A07 — code access; A07 — data / benchmark; A07 — code / executable scenarios<br>Evidence: landing_retrieved; Public synthetic data and run results; operational coordinates, original simulator, checkpoints and field logs restricted. |
| U121 | [https://github.com/acs-coder/FusionTrack](https://github.com/acs-coder/FusionTrack) | github.com | 2 | B06 — code access; B06 — code / executable scenarios<br>Evidence: landing_retrieved; ECCV 2026; paper text via arXiv; count released annotated subset. |
| U122 | [https://github.com/amirhebeish/multi-uav-formation-flight](https://github.com/amirhebeish/multi-uav-formation-flight) | github.com | 2 | S21 — candidate data/project; S21 — candidate documentation<br>Evidence: screening only; excluded |
| U123 | [https://github.com/btx0424/OmniDrones](https://github.com/btx0424/OmniDrones) | github.com | 2 | E01 — code access<br>Evidence: repository_documented; Publication-in-window software, not a newly released 2024 dataset; coverage task must be supplied.<br>S16 — candidate data/project<br>Evidence: screening only; adjacent_only |
| U124 | [https://github.com/decargroup/miluv](https://github.com/decargroup/miluv) | github.com | 2 | C04 — code access; C04 — code / executable scenarios<br>Evidence: landing_retrieved; NLM indexes 2025 deposit; final article and devkit confirm link. |
| U125 | [https://github.com/fengtt42/U2UData](https://github.com/fengtt42/U2UData) | github.com | 4 | B02 — data / benchmark access; B02 — code access; B02 — data / benchmark; B02 — code / executable scenarios<br>Evidence: landing_retrieved; Data download instructions; predecessor of U2UData+. |
| U126 | [https://github.com/huiyegit/UAV3D](https://github.com/huiyegit/UAV3D) | github.com | 2 | B01 — code access; B01 — code / executable scenarios<br>Evidence: landing_retrieved; Project provides cloud-download links; archive contents not checked. |
| U127 | [https://github.com/konskara/TerraPlan](https://github.com/konskara/TerraPlan) | github.com | 1 | A13 — code access<br>Evidence: paper_documented; Preprint and code; do not infer raw datasets or multi-UAV field fleet size. |
| U128 | [https://github.com/lunarlab-gatech/HERCULES](https://github.com/lunarlab-gatech/HERCULES) | github.com | 2 | C06 — code access; C06 — code / executable scenarios<br>Evidence: landing_retrieved; Preprint; active mixed aerial-ground simulator and generated benchmark. |
| U129 | [https://github.com/merlresearch/ros2_caric](https://github.com/merlresearch/ros2_caric) | github.com | 1 | A15 — code access<br>Evidence: repository_documented; Not a separate new flight dataset; original scenario lineage retained. |
| U130 | [https://github.com/namurproject/SAREnv](https://github.com/namurproject/SAREnv) | github.com | 2 | A04 — code access; A04 — code / executable scenarios<br>Evidence: landing_retrieved; 2026 archive, primary 2025 paper; archive indexed by university. |
| U131 | [https://github.com/ntnu-arl/aerial_gym_simulator](https://github.com/ntnu-arl/aerial_gym_simulator) | github.com | 1 | E03 — code access<br>Evidence: paper_documented; Parallel environments do not imply interacting drone fleets. |
| U132 | [https://github.com/ntu-aris/caric_baseline](https://github.com/ntu-aris/caric_baseline) | github.com | 1 | A14 — code access<br>Evidence: paper_documented; Not a new 2024 raw dataset; original benchmark not recounted. |
| U133 | [https://github.com/reso1/LS-MCPP](https://github.com/reso1/LS-MCPP) | github.com | 1 | S10 — candidate data/project<br>Evidence: screening only; excluded |
| U134 | [https://github.com/savvas-ap/mCPP-optimized-DARP](https://github.com/savvas-ap/mCPP-optimized-DARP) | github.com | 2 | S22 — candidate data/project; S22 — candidate documentation<br>Evidence: screening only; excluded |
| U135 | [https://github.com/sijieaaa/UAVScenes](https://github.com/sijieaaa/UAVScenes) | github.com | 5 | E08 — primary source<br>Evidence: documentary source; Not a new cooperative dataset; maintain split provenance.<br>E08 — code access<br>Evidence: repository_documented; Not a new cooperative dataset; maintain split provenance.<br>S07 — candidate data/project<br>Evidence: screening only; excluded<br>S14 — candidate data/project; S14 — candidate documentation<br>Evidence: screening only; adjacent_only |
| U136 | [https://github.com/soc12/mUDAI](https://github.com/soc12/mUDAI) | github.com | 1 | A10 — code access<br>Evidence: archive_listed; Images and maps are not necessarily a complete synchronized multi-agent trajectory log. |
| U137 | [https://github.com/tau-intelligence/MuJoCo-drones-gym](https://github.com/tau-intelligence/MuJoCo-drones-gym) | github.com | 2 | E02 — code access<br>Evidence: repository_documented; Preprint; no standardized area coverage benchmark established.<br>E02 — scale evidence<br>Evidence: source-reported quantity; Repository describes seven task environments |
| U138 | [https://github.com/wang-jh18-SVM/Griffin](https://github.com/wang-jh18-SVM/Griffin) | github.com | 2 | B09 — code access; B09 — code / executable scenarios<br>Evidence: landing_retrieved; 2025 v1 deposit and 2026 final AAAI publication; heterogeneous setting. |
| U139 | [https://github.com/zhajirong/AirCopBench](https://github.com/zhajirong/AirCopBench) | github.com | 2 | B07 — code access; B07 — code / executable scenarios<br>Evidence: landing_retrieved; Repository lists June 2026 correction. VQA is not coverage. |
| U140 | [https://github.com/zhangsheng93/MultiUAV-Plat](https://github.com/zhangsheng93/MultiUAV-Plat) | github.com | 4 | A06 — data / benchmark access; A06 — code access; A06 — data / benchmark; A06 — code / executable scenarios<br>Evidence: landing_retrieved; Preprint; benchmark via GitHub release assets. |
| U141 | [https://huggingface.co/datasets/EasonFan/AirCopBench/tree/main](https://huggingface.co/datasets/EasonFan/AirCopBench/tree/main) | huggingface.co | 2 | B07 — data / benchmark access; B07 — data / benchmark<br>Evidence: landing_retrieved; Repository lists June 2026 correction. VQA is not coverage. |
| U142 | [https://huggingface.co/datasets/GeorgiaTech/HERCULES](https://huggingface.co/datasets/GeorgiaTech/HERCULES) | huggingface.co | 4 | C06 — data / benchmark access; C06 — data / benchmark<br>Evidence: landing_retrieved; Preprint; active mixed aerial-ground simulator and generated benchmark.<br>herculesdata2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>herculesdata2026 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U143 | [https://huggingface.co/datasets/fengtt42/U2UData-2](https://huggingface.co/datasets/fengtt42/U2UData-2) | huggingface.co | 2 | B05 — data / benchmark access; B05 — data / benchmark<br>Evidence: landing_retrieved; 2026 final paper, 2025 preprint; extends U2UData. Code link not separately verified. |
| U144 | [https://huggingface.co/datasets/liuzh594/CoSwarm](https://huggingface.co/datasets/liuzh594/CoSwarm) | huggingface.co | 1 | S02 — candidate data/project<br>Evidence: screening only; pending |
| U145 | [https://huggingface.co/datasets/seanlxh123/FusionTrack](https://huggingface.co/datasets/seanlxh123/FusionTrack) | huggingface.co | 2 | B06 — data / benchmark access; B06 — data / benchmark<br>Evidence: landing_retrieved; ECCV 2026; paper text via arXiv; count released annotated subset. |
| U146 | [https://huggingface.co/datasets/sijieaaa/UAVScenes](https://huggingface.co/datasets/sijieaaa/UAVScenes) | huggingface.co | 1 | E08 — data / benchmark access<br>Evidence: repository_documented; Not a new cooperative dataset; maintain split provenance. |
| U147 | [https://huggingface.co/datasets/wjh-svm/Griffin](https://huggingface.co/datasets/wjh-svm/Griffin) | huggingface.co | 2 | B09 — data / benchmark access; B09 — data / benchmark<br>Evidence: landing_retrieved; 2025 v1 deposit and 2026 final AAAI publication; heterogeneous setting. |
| U148 | [https://huiyegit.github.io/UAV3D_Benchmark/](https://huiyegit.github.io/UAV3D_Benchmark/) | huiyegit.github.io | 4 | B01 — data / benchmark access; B01 — project / companion source; B01 — data / benchmark; B01 — project / catalog<br>Evidence: landing_retrieved; Project provides cloud-download links; archive contents not checked. |
| U149 | [https://ieeexplore.ieee.org/abstract/document/11079769](https://ieeexplore.ieee.org/abstract/document/11079769) | ieeexplore.ieee.org | 3 | caricreview2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; lineage/context<br>S05 — candidate documentation<br>Evidence: screening only; excluded<br>S13 — candidate documentation<br>Evidence: screening only; legacy_context |
| U150 | [https://ieeexplore.ieee.org/document/10409589/](https://ieeexplore.ieee.org/document/10409589/) | ieeexplore.ieee.org | 4 | E01 — primary source<br>Evidence: documentary source; Publication-in-window software, not a newly released 2024 dataset; coverage task must be supplied.<br>omnidrones2024 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; simulation software<br>S16 — candidate documentation<br>Evidence: screening only; adjacent_only<br>E01 — scale evidence<br>Evidence: source-reported quantity; Published platform capability |


#### URLs 151–200


| URL ID | Exact URL | Domain | Associations | Owner — role / evidence notes |
| --- | --- | --- | --- | --- |
| U151 | [https://ieeexplore.ieee.org/document/10802930/](https://ieeexplore.ieee.org/document/10802930/) | ieeexplore.ieee.org | 3 | B10 — primary source<br>Evidence: documentary source; Dataset route via project; older comparison CoPerception-UAV not recounted; no coverage metric.<br>ucdnet2024 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; cooperative perception data and code<br>ucdnet2024 — reported outcome<br>Evidence: source-reported comparison; AeroCollab3D and CoPerception-UAVs, respective detection experiments |
| U152 | [https://ieeexplore.ieee.org/document/11618062/](https://ieeexplore.ieee.org/document/11618062/) | ieeexplore.ieee.org | 1 | d2cp2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; method-only |
| U153 | [https://link.springer.com/article/10.1007/s00500-025-11020-0](https://link.springer.com/article/10.1007/s00500-025-11020-0) | link.springer.com | 1 | acopriority2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; method-only |
| U154 | [https://link.springer.com/article/10.1007/s10791-026-10675-z](https://link.springer.com/article/10.1007/s10791-026-10675-z) | link.springer.com | 5 | A07 — primary source<br>Evidence: documentary source; Public synthetic data and run results; operational coordinates, original simulator, checkpoints and field logs restricted.<br>zheng2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>A07 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>zheng2026 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test.<br>zheng2026 — reported outcome<br>Evidence: source-reported comparison; Reconstructed scheduling and controller benchmark |
| U155 | [https://lunarlab-gatech.github.io/HERCULES-website](https://lunarlab-gatech.github.io/HERCULES-website) | lunarlab-gatech.github.io | 2 | C06 — project / companion source; C06 — project / catalog<br>Evidence: landing_retrieved; Preprint; active mixed aerial-ground simulator and generated benchmark. |
| U156 | [https://ntu-aris.github.io/caric](https://ntu-aris.github.io/caric) | ntu-aris.github.io | 2 | S05 — candidate data/project<br>Evidence: screening only; excluded<br>S13 — candidate data/project<br>Evidence: screening only; legacy_context |
| U157 | [https://openaccess.thecvf.com/content/CVPR2026/papers/Li_V2U4Real_A_Real-world_Large-scale_Dataset_for_Vehicle-to-UAV_Cooperative_Perception_CVPR_2026_paper.pdf](https://openaccess.thecvf.com/content/CVPR2026/papers/Li_V2U4Real_A_Real-world_Large-scale_Dataset_for_Vehicle-to-UAV_Cooperative_Perception_CVPR_2026_paper.pdf) | openaccess.thecvf.com | 4 | B08 — primary source<br>Evidence: documentary source; README reports July 2026 links; archive completeness not tested.<br>v2u2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>B08 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>v2u2026 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U158 | [https://openaccess.thecvf.com/content/ICCV2025/papers/Wang_UAVScenes_A_Multi-Modal_Dataset_for_UAVs_ICCV_2025_paper.pdf](https://openaccess.thecvf.com/content/ICCV2025/papers/Wang_UAVScenes_A_Multi-Modal_Dataset_for_UAVs_ICCV_2025_paper.pdf) | openaccess.thecvf.com | 1 | uavscenes2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; single-aircraft dataset |
| U159 | [https://papers.neurips.cc/paper_files/paper/2025/hash/910ac01a3e5c5e7e67d64f23c0e1a740-Abstract-Datasets_and_Benchmarks_Track.html](https://papers.neurips.cc/paper_files/paper/2025/hash/910ac01a3e5c5e7e67d64f23c0e1a740-Abstract-Datasets_and_Benchmarks_Track.html) | papers.neurips.cc | 4 | B04 — primary source<br>Evidence: documentary source; Final paper: 350 scenes, 80k LiDAR, 360k images; repository lists LiDAR-only download, PNG coming soon, radar processing. Preprint counts differ.<br>agc2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>B04 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>agc2025 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U160 | [https://papers.nips.cc/paper_files/paper/2024/hash/643ea9b3843bd8f525ad8801437a2022-Abstract-Datasets_and_Benchmarks_Track.html](https://papers.nips.cc/paper_files/paper/2024/hash/643ea9b3843bd8f525ad8801437a2022-Abstract-Datasets_and_Benchmarks_Track.html) | papers.nips.cc | 4 | B01 — primary source<br>Evidence: documentary source; Project provides cloud-download links; archive contents not checked.<br>uav3d2024 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>B01 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>uav3d2024 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U161 | [https://pengyu-team.github.io/S3E/](https://pengyu-team.github.io/S3E/) | pengyu-team.github.io | 1 | S08 — candidate data/project<br>Evidence: screening only; excluded |
| U162 | [https://pmc.ncbi.nlm.nih.gov/articles/PMC13552925/](https://pmc.ncbi.nlm.nih.gov/articles/PMC13552925/) | pmc.ncbi.nlm.nih.gov | 4 | C04 — primary source<br>Evidence: documentary source; NLM indexes 2025 deposit; final article and devkit confirm link.<br>miluv2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>C04 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>miluv2026 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U163 | [https://purr.purdue.edu/projects/cooperativepercep](https://purr.purdue.edu/projects/cooperativepercep) | purr.purdue.edu | 2 | S03 — candidate data/project<br>Evidence: screening only; pending<br>S11 — candidate data/project<br>Evidence: screening only; watchlist |
| U164 | [https://research-information.bris.ac.uk/en/datasets/sarenv-v10/](https://research-information.bris.ac.uk/en/datasets/sarenv-v10/) | research-information.bris.ac.uk | 2 | A04 — project / companion source; A04 — project / catalog<br>Evidence: landing_retrieved; 2026 archive, primary 2025 paper; archive indexed by university. |
| U165 | [https://research-information.bris.ac.uk/en/publications/sarenv-an-open-source-dataset-and-benchmark-tool-for-informed-wil/](https://research-information.bris.ac.uk/en/publications/sarenv-an-open-source-dataset-and-benchmark-tool-for-informed-wil/) | research-information.bris.ac.uk | 4 | A04 — primary source<br>Evidence: documentary source; 2026 archive, primary 2025 paper; archive indexed by university.<br>sarenv2025paper — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>A04 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>sarenv2025paper — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U166 | [https://robotic-esp.com/datasets/osprey/](https://robotic-esp.com/datasets/osprey/) | robotic-esp.com | 1 | E05 — project / companion source<br>Evidence: repository_documented; Multi-session is not multi-UAV; use for geometry and SLAM calibration. |
| U167 | [https://shadow.merl.com/research/downloads/ros2_caric](https://shadow.merl.com/research/downloads/ros2_caric) | shadow.merl.com | 3 | A15 — primary source<br>Evidence: documentary source; Not a separate new flight dataset; original scenario lineage retained.<br>ros2caric2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; benchmark implementation<br>A15 — scale evidence<br>Evidence: source-reported quantity; Inspection evaluation described by MERL |
| U168 | [https://siheng-chen.github.io/dataset/coperception-uav/](https://siheng-chen.github.io/dataset/coperception-uav/) | siheng-chen.github.io | 1 | S06 — candidate data/project<br>Evidence: screening only; excluded |
| U169 | [https://sysu-star.github.io/SOAR](https://sysu-star.github.io/SOAR) | sysu-star.github.io | 2 | A01 — project / companion source; A01 — project / catalog<br>Evidence: landing_retrieved; Planner and scenario examples; no separate sensor dataset counted. |
| U170 | [https://www.mdpi.com/2076-3417/14/17/7844](https://www.mdpi.com/2076-3417/14/17/7844) | www.mdpi.com | 1 | voronoiattention2024 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; method-only |
| U171 | [https://www.mdpi.com/2076-3417/15/20/11211](https://www.mdpi.com/2076-3417/15/20/11211) | www.mdpi.com | 1 | dqncoverage2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; method-only |
| U172 | [https://www.mdpi.com/2076-3417/16/12/6086](https://www.mdpi.com/2076-3417/16/12/6086) | www.mdpi.com | 2 | rescuemappo2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; method-only<br>rescuemappo2026 — reported outcome<br>Evidence: source-reported comparison; Simulated emergency-rescue mission, Grid Search comparison |
| U173 | [https://www.mdpi.com/2504-446x/10/1/58](https://www.mdpi.com/2504-446x/10/1/58) | www.mdpi.com | 5 | A05 — primary source<br>Evidence: documentary source; Publisher names Figshare DOI; direct landing retrieval unsuccessful; extra scripts on request.<br>taher2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>A05 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>taher2026 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test.<br>taher2026 — reported outcome<br>Evidence: source-reported comparison; Nine simulated navigation cases; nine UAVs |
| U174 | [https://www.mdpi.com/2504-446x/9/8/530](https://www.mdpi.com/2504-446x/9/8/530) | www.mdpi.com | 4 | A03 — primary source<br>Evidence: documentary source; Paper explicitly names implementation; direct repository retrieval unsuccessful.<br>song2025alloc — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>A03 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>song2025alloc — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test. |
| U175 | [https://www.nature.com/articles/s41597-025-06204-0](https://www.nature.com/articles/s41597-025-06204-0) | www.nature.com | 5 | B03 — primary source<br>Evidence: documentary source; NLM confirms Figshare deposit and license; direct DOI retrieval unsuccessful.<br>m3ot2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; resource evidence<br>B03 — primary reference<br>Evidence: bibliographic / primary documentation; Primary article, preprint, DOI, or repository record.<br>m3ot2025 — literature reference<br>Evidence: bibliographic / primary documentation; DOI or known source URL; not individual HTTP status test.<br>m3ot2025 — reported outcome<br>Evidence: source-reported comparison; ByteTrack; validation data from two UAVs |
| U176 | [https://www.sciencedirect.com/science/article/pii/S0924271625004149](https://www.sciencedirect.com/science/article/pii/S0924271625004149) | www.sciencedirect.com | 1 | E10 — scale evidence<br>Evidence: source-reported quantity; Dataset images; paper reported |
| U177 | [https://zenodo.org/records/13692267](https://zenodo.org/records/13692267) | zenodo.org | 4 | C10 — primary source<br>Evidence: documentary source; Network-only defensive assessment; no realized coverage or flight geometry.<br>C10 — data / benchmark access<br>Evidence: archive_listed; Network-only defensive assessment; no realized coverage or flight geometry.<br>fanghets2024 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; network reliability data<br>C10 — scale evidence<br>Evidence: source-reported quantity; Listed multi-part network simulation files |
| U178 | [https://zenodo.org/records/13768604](https://zenodo.org/records/13768604) | zenodo.org | 4 | C09 — primary source<br>Evidence: documentary source; Relative sensing, not area coverage; check data and software terms separately.<br>C09 — data / benchmark access<br>Evidence: archive_listed; Relative sensing, not area coverage; check data and software terms separately.<br>uvdar2024 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; cooperative localization<br>C09 — scale evidence<br>Evidence: source-reported quantity; Indoor F450 measurements |
| U179 | [https://zenodo.org/records/13866483](https://zenodo.org/records/13866483) | zenodo.org | 4 | A10 — primary source<br>Evidence: documentary source; Images and maps are not necessarily a complete synchronized multi-agent trajectory log.<br>A10 — data / benchmark access<br>Evidence: archive_listed; Images and maps are not necessarily a complete synchronized multi-agent trajectory log.<br>mudai_data2024 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; field dataset<br>A10 — scale evidence<br>Evidence: source-reported quantity; mUDAI dataset v1 compressed archive |
| U180 | [https://zenodo.org/records/14658376](https://zenodo.org/records/14658376) | zenodo.org | 1 | S20 — candidate documentation<br>Evidence: screening only; merged_family |
| U181 | [https://zenodo.org/records/14701641](https://zenodo.org/records/14701641) | zenodo.org | 2 | C02 — data / benchmark access; C02 — data / benchmark<br>Evidence: primary_record_indexed; Indexed Zenodo record describes collaborative forest mapping; direct retrieval limited. |
| U182 | [https://zenodo.org/records/14796964](https://zenodo.org/records/14796964) | zenodo.org | 7 | E07 — primary source<br>Evidence: documentary source; Multiple sensors do not mean multiple agents.<br>E07 — data / benchmark access<br>Evidence: archive_listed; Multiple sensors do not mean multiple agents.<br>pastel2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; single-aircraft dataset<br>S09 — candidate data/project<br>Evidence: screening only; excluded<br>S15 — candidate data/project; S15 — candidate documentation<br>Evidence: screening only; adjacent_only<br>E07 — scale evidence<br>Evidence: source-reported quantity; Three sensors on one robot |
| U183 | [https://zenodo.org/records/14979685](https://zenodo.org/records/14979685) | zenodo.org | 5 | E06 — primary source<br>Evidence: documentary source; Manual single-UAV imagery; no cooperative trajectories.<br>E06 — data / benchmark access<br>Evidence: archive_listed; Manual single-UAV imagery; no cooperative trajectories.<br>grapeslam2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; single-aircraft dataset<br>S20 — candidate data/project<br>Evidence: screening only; merged_family<br>E06 — scale evidence<br>Evidence: source-reported quantity; Individual RGB flights |
| U184 | [https://zenodo.org/records/15336998](https://zenodo.org/records/15336998) | zenodo.org | 2 | C03 — data / benchmark access; C03 — data / benchmark<br>Evidence: primary_record_indexed; Record indexed; direct open unsuccessful; network component only. |
| U185 | [https://zenodo.org/records/15853476](https://zenodo.org/records/15853476) | zenodo.org | 5 | E13 — primary source<br>Evidence: documentary source; Not necessarily fresh captures; not evidence of interacting UAV planners.<br>E13 — data / benchmark access<br>Evidence: archive_listed; Not necessarily fresh captures; not evidence of interacting UAV planners.<br>bsbtrain2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; adjacent tracking training<br>S17 — candidate data/project<br>Evidence: screening only; merged_family<br>E13 — scale evidence<br>Evidence: source-reported quantity; Publicly released source videos curated for training |
| U186 | [https://zenodo.org/records/16038089](https://zenodo.org/records/16038089) | zenodo.org | 2 | A02 — data / benchmark access; A02 — data / benchmark<br>Evidence: landing_retrieved; ROI and planned waypoints, not measured trajectories. |
| U187 | [https://zenodo.org/records/16299533](https://zenodo.org/records/16299533) | zenodo.org | 3 | E13 — project / companion source<br>Evidence: archive_listed; Not necessarily fresh captures; not evidence of interacting UAV planners.<br>bsbtest2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; adjacent tracking testing<br>S17 — candidate documentation<br>Evidence: screening only; merged_family |
| U188 | [https://zenodo.org/records/16743975](https://zenodo.org/records/16743975) | zenodo.org | 5 | E12 — primary source<br>Evidence: documentary source; Check overlap, original licenses and splits; not multi-agent trajectories.<br>E12 — data / benchmark access<br>Evidence: archive_listed; Check overlap, original licenses and splits; not multi-agent trajectories.<br>msuav2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; curated sensing dataset<br>S19 — candidate data/project<br>Evidence: screening only; merged_family<br>E12 — scale evidence<br>Evidence: source-reported quantity; Curated image count; may share original sources |
| U189 | [https://zenodo.org/records/16992976](https://zenodo.org/records/16992976) | zenodo.org | 4 | E11 — primary source<br>Evidence: documentary source; Not 240 simultaneous aircraft; suitable for dynamics/energy modeling only.<br>E11 — data / benchmark access<br>Evidence: archive_listed; Not 240 simultaneous aircraft; suitable for dynamics/energy modeling only.<br>idf2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; single-aircraft calibration data<br>E11 — scale evidence<br>Evidence: source-reported quantity; Sequential fixed-wing telemetry runs |
| U190 | [https://zenodo.org/records/17903051](https://zenodo.org/records/17903051) | zenodo.org | 3 | A16 — primary source<br>Evidence: documentary source; Outputs only; unobserved regions excluded; no full counterfactual planner evaluation.<br>A16 — data / benchmark access<br>Evidence: archive_listed; Outputs only; unobserved regions excluded; no full counterfactual planner evaluation.<br>pantheon2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; scenario output data |
| U191 | [https://zenodo.org/records/19373220](https://zenodo.org/records/19373220) | zenodo.org | 2 | C07 — data / benchmark access; C07 — data / benchmark<br>Evidence: landing_retrieved; Version 2 network traces; mission coupling needed. |
| U192 | [https://zenodo.org/records/19677071](https://zenodo.org/records/19677071) | zenodo.org | 3 | E12 — project / companion source<br>Evidence: archive_listed; Check overlap, original licenses and splits; not multi-agent trajectories.<br>msuavpaper2025 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; related documentation<br>S19 — candidate documentation<br>Evidence: screening only; merged_family |
| U193 | [https://zenodo.org/records/19737360](https://zenodo.org/records/19737360) | zenodo.org | 2 | A08 — data / benchmark access; A08 — data / benchmark<br>Evidence: landing_retrieved; Simulated high-level coordination, not physical 500-UAV fleet. |
| U194 | [https://zenodo.org/records/19999071](https://zenodo.org/records/19999071) | zenodo.org | 3 | C11 — project / companion source<br>Evidence: archive_listed; Not independent physical swarm data; routing simulation needs planner integration.<br>fanetsim2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; companion implementation<br>S18 — candidate documentation<br>Evidence: screening only; merged_family |
| U195 | [https://zenodo.org/records/20369732](https://zenodo.org/records/20369732) | zenodo.org | 5 | C11 — primary source<br>Evidence: documentary source; Not independent physical swarm data; routing simulation needs planner integration.<br>C11 — data / benchmark access<br>Evidence: archive_listed; Not independent physical swarm data; routing simulation needs planner integration.<br>fanetartifact2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; network replay and trace generation<br>S18 — candidate data/project<br>Evidence: screening only; merged_family<br>C11 — scale evidence<br>Evidence: source-reported quantity; FANET simulation artifact ZIP, not all related files |
| U196 | [https://zenodo.org/records/20378479](https://zenodo.org/records/20378479) | zenodo.org | 4 | C08 — primary source<br>Evidence: documentary source; No benchmark mission denominator established; separate archive from 2025 proof of concept.<br>C08 — data / benchmark access<br>Evidence: archive_listed; No benchmark mission denominator established; separate archive from 2025 proof of concept.<br>poc2_2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; integrated field data<br>C08 — scale evidence<br>Evidence: source-reported quantity; Real forest deployment |
| U197 | [https://zenodo.org/records/20643214](https://zenodo.org/records/20643214) | zenodo.org | 2 | A09 — data / benchmark access; A09 — data / benchmark<br>Evidence: primary_record_indexed; 2026 v1; twelve outdoor runs; source training images not redistributed; separate field extension; indexed Zenodo record lists files. |
| U198 | [https://zenodo.org/records/22784576](https://zenodo.org/records/22784576) | zenodo.org | 4 | D01 — primary source<br>Evidence: documentary source; Heterogeneous logistics task, not area-sensing coverage; anonymous authorship.<br>D01 — data / benchmark access<br>Evidence: archive_listed; Heterogeneous logistics task, not area-sensing coverage; anonymous authorship.<br>mvdrp2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; routing instances<br>D01 — scale evidence<br>Evidence: source-reported quantity; Vessel-drone collaborative routing benchmark |
| U199 | [https://zenodo.org/records/23243295](https://zenodo.org/records/23243295) | zenodo.org | 4 | A11 — primary source<br>Evidence: documentary source; Replay cannot establish a new planner's causal performance without execution; indoor testbed.<br>A11 — data / benchmark access<br>Evidence: archive_listed; Replay cannot establish a new planner's causal performance without execution; indoor testbed.<br>coresense2026 — literature / dataset record<br>Evidence: bibliographic or deposit evidence; field dataset<br>A11 — scale evidence<br>Evidence: source-reported quantity; Real inspection testbed |
| U200 | [https://zhangsheng93.github.io/multiuavweb/](https://zhangsheng93.github.io/multiuavweb/) | zhangsheng93.github.io | 2 | A06 — project / companion source; A06 — project / catalog<br>Evidence: landing_retrieved; Preprint; benchmark via GitHub release assets. |



### 9.3 Publication and reference links outside the original catalog

These links identify current publications and contextual references. They are not included in the original 200 URLs and 490 associations, and do not add benchmark resources.

| Reference / citation key | Link | Role |
| --- | --- | --- |
| [1] `lanca2026search` | [https://doi.org/10.1109/TRO.2025.3645884](https://doi.org/10.1109/TRO.2025.3645884) | primary publication or source |
| [2] `calvo2025dynamic` | [https://doi.org/10.1109/TRO.2025.3626651](https://doi.org/10.1109/TRO.2025.3626651) | primary publication or source |
| [3] `bi2026urge` | [https://doi.org/10.1109/TRO.2026.3714659](https://doi.org/10.1109/TRO.2026.3714659) | primary publication or source |
| [4] `abideen2026mrta` | [https://doi.org/10.1016/j.cosrev.2026.100968](https://doi.org/10.1016/j.cosrev.2026.100968) | primary publication or source |
| [6] `du2025swarm` | [https://doi.org/10.1109/TITS.2025.3569500](https://doi.org/10.1109/TITS.2025.3569500) | primary publication or source |
| [7] `yanmaz2024dynamic` | [https://doi.org/10.1109/TVT.2024.3363840](https://doi.org/10.1109/TVT.2024.3363840) | primary publication or source |
| [8] `racer2023` | [https://doi.org/10.1109/TRO.2023.3236945](https://doi.org/10.1109/TRO.2023.3236945) | primary publication or source |
| [15] `iqbal2025erx` | [https://doi.org/10.1088/2631-8695/ae223c](https://doi.org/10.1088/2631-8695/ae223c) | primary publication or source |
| [16] `ishak2026erx` | [https://doi.org/10.1088/2631-8695/ae94ed](https://doi.org/10.1088/2631-8695/ae94ed) | primary publication or source |
| [17] `hu2026erx` | [https://doi.org/10.1088/2631-8695/ae305b](https://doi.org/10.1088/2631-8695/ae305b) | primary publication or source |
| [18] `szczepanski2026erx` | [https://doi.org/10.1088/2631-8695/ae73e7](https://doi.org/10.1088/2631-8695/ae73e7) | primary publication or source |
| [19] `jia2026erx` | [https://doi.org/10.1088/2631-8695/ae4dab](https://doi.org/10.1088/2631-8695/ae4dab) | primary publication or source |
| [20] `zhai2026erx` | [https://doi.org/10.1088/2631-8695/ae638d](https://doi.org/10.1088/2631-8695/ae638d) | primary publication or source |
| [21] `li2026erx` | [https://doi.org/10.1088/2631-8695/ae641a](https://doi.org/10.1088/2631-8695/ae641a) | primary publication or source |
| [25] `caricbaseline2024` | [https://doi.org/10.1109/ICCA62789.2024.10591842](https://doi.org/10.1109/ICCA62789.2024.10591842) | primary publication or source |
| [26] `ros2caric2026` | [https://shadow.merl.com/publications/docs/TR2026-101.pdf](https://shadow.merl.com/publications/docs/TR2026-101.pdf) | primary publication or source |
| [27] `caricreview2026` | [https://doi.org/10.1109/MRA.2025.3584341](https://doi.org/10.1109/MRA.2025.3584341) | primary publication or source |
| [30] `soar2024` | [https://doi.org/10.1109/IROS58592.2024.10801474](https://doi.org/10.1109/IROS58592.2024.10801474) | primary publication or source |
| [31] `datsko2024energy` | [https://doi.org/10.1109/LRA.2024.3358581](https://doi.org/10.1109/LRA.2024.3358581) | primary publication or source |
| [42] `terraplan2025` | [https://doi.org/10.1109/MED64031.2025.11073484](https://doi.org/10.1109/MED64031.2025.11073484) | primary publication or source |
| [45] `cao2026graph` | [https://doi.org/10.1109/LRA.2026.3665069](https://doi.org/10.1109/LRA.2026.3665069) | primary publication or source |
| [51] `luo2026reconfig` | [https://doi.org/10.1109/LRA.2025.3641039](https://doi.org/10.1109/LRA.2025.3641039) | primary publication or source |
| [56] `fusiontrack2026` | [https://doi.org/10.48550/arXiv.2505.18727](https://doi.org/10.48550/arXiv.2505.18727) | author preprint DOI |
| [58] `v2u2026` | [https://doi.org/10.48550/arXiv.2603.25275](https://doi.org/10.48550/arXiv.2603.25275) | author preprint DOI |
| [77] `aerialgym2025` | [https://doi.org/10.1109/LRA.2025.3548507](https://doi.org/10.1109/LRA.2025.3548507) | primary publication or source |
| [79] `osprey2024` | [https://doi.org/10.1109/TFR.2024.3432031](https://doi.org/10.1109/TFR.2024.3432031) | primary publication or source |

## 10. Complete original screening log (22 decisions)

The unit is a screening decision, not necessarily a unique candidate. Excluded, pending, watchlist, related-family and adjacent-only decisions are retained; their links do not automatically establish released or eligible resources.


| Decision | Count |
| --- | --- |
| adjacent_only | 3 |
| excluded | 8 |
| legacy_context | 1 |
| merged_family | 4 |
| pending | 4 |
| watchlist | 2 |


| ID / resource | Source year | Decision | Reason | Data/project and documentation | Provenance |
| --- | --- | --- | --- | --- | --- |
| **S01** Urban benchmark for cooperative multi-UAV task planning | 2026 | pending | DataCite-derived index describes scenarios, dated 14 Dec 2026; primary Figshare landing could not be retrieved. | [Data / project](https://doi.org/10.6084/m9.figshare.35289340.v1) · [Documentation](https://benchmark-radar.org/records/datacite/10.6084/m9.figshare.35289340.v1/) | Initial inventory |
| **S02** CoSwarm / BTS | unconfirmed | pending | Dataset and code pages visible; paper citation placeholder and primary publication/release year not established. | [Data / project](https://huggingface.co/datasets/liuzh594/CoSwarm) · [Documentation](https://github.com/BUAA-LAINS-LAB/BTS) | Initial inventory |
| **S03** AGI-Coop | 2026 | pending | Preprint announces sample dataset; full release not established. | [Data / project](https://purr.purdue.edu/projects/cooperativepercep) · [Documentation](https://arxiv.org/abs/2612.06581) | Initial inventory |
| **S04** AIRMOT | 2025 | pending | Paper reports air-to-air tracking dataset; usable public data URL not established. | [Documentation](https://doi.org/10.1016/j.cja.2025.103558) | Initial inventory |
| **S05** CARIC | 2026 | excluded | Final publication 2026, but challenge ran in 2023; new benchmark release within window not established. | [Data / project](https://ntu-aris.github.io/caric) · [Documentation](https://ieeexplore.ieee.org/abstract/document/11079769) | Initial inventory |
| **S06** CoPerception-UAV | pre-2024 | excluded | Older underlying resource; not recounted from later citations. | [Data / project](https://siheng-chen.github.io/dataset/coperception-uav/) | Initial inventory |
| **S07** UAVScenes | 2025 | excluded | Single-platform semantic benchmark based on MARS-LVIG. | [Data / project](https://github.com/sijieaaa/UAVScenes) | Initial inventory |
| **S08** S3E | 2024 | excluded | Ground-only collaborative SLAM. | [Data / project](https://pengyu-team.github.io/S3E/) | Initial inventory |
| **S09** PASTEL | 2025 | excluded | Multiple LiDAR sensors on an aerial robot, not multi-agent. | [Data / project](https://zenodo.org/records/14796964) | Initial inventory |
| **S10** LS-MCPP | 2024/2025 | excluded | Graph/grid multi-robot coverage; aerial mission/sensing model not established. | [Data / project](https://github.com/reso1/LS-MCPP) | Initial inventory |
| **S11** AGI-Coop | 2026 | watchlist | Preprint reports two UAVs and 54k synchronized frames, 3.6M boxes; sample advertised only; full data access unverified. | [Data / project](https://purr.purdue.edu/projects/cooperativepercep) · [Documentation](https://arxiv.org/abs/2612.06581) | Extension |
| **S12** 4D swarm trajectory prediction | 2026 | watchlist | Six trajectory scenarios reported; repository or downloadable artifact not established. | [Documentation](https://arxiv.org/abs/2606.31197) | Extension |
| **S13** CARIC original benchmark | 2026 | legacy_context | Original event 2023; 2026 lessons paper is recent but not a new benchmark. Count new ROS2 implementation and 2024 method, not original dataset. | [Data / project](https://ntu-aris.github.io/caric) · [Documentation](https://ieeexplore.ieee.org/abstract/document/11079769) | Extension |
| **S14** UAVScenes | 2025 | adjacent_only | Single-aircraft dataset included in E08 for transfer research, never counted as cooperative. | [Data / project](https://github.com/sijieaaa/UAVScenes) · [Documentation](https://github.com/sijieaaa/UAVScenes) | Extension |
| **S15** PASTEL | 2025 | adjacent_only | Multiple LiDARs on one aircraft; E07, not a multi-UAV flight. | [Data / project](https://zenodo.org/records/14796964) · [Documentation](https://zenodo.org/records/14796964) | Extension |
| **S16** OmniDrones | 2024 | adjacent_only | 2024 journal article; initial release in 2023; software platform only, not new data. | [Data / project](https://github.com/btx0424/OmniDrones) · [Documentation](https://ieeexplore.ieee.org/document/10409589/) | Extension |
| **S17** Beyond Strong Baseline train/test | 2025 | merged_family | Joint train and test deposits are one curated benchmark family; no claim of new multi-agent trajectories. | [Data / project](https://zenodo.org/records/15853476) · [Documentation](https://zenodo.org/records/16299533) | Extension |
| **S18** FANET artifact plus companion simulation | 2026 | merged_family | Same contributor and closely related scopes; grouped into one entry until independence established. | [Data / project](https://zenodo.org/records/20369732) · [Documentation](https://zenodo.org/records/19999071) | Extension |
| **S19** msuav500k deposits | 2025 | merged_family | Dataset and documentation counted once; source imagery may overlap other collections. | [Data / project](https://zenodo.org/records/16743975) · [Documentation](https://zenodo.org/records/19677071) | Extension |
| **S20** GrapeSLAM versions | 2025 | merged_family | Use v2, do not count previous v1 as separate dataset. | [Data / project](https://zenodo.org/records/14979685) · [Documentation](https://zenodo.org/records/14658376) | Extension |
| **S21** Multi-UAV formation flight coursework | 2026 | excluded | Coursework repository not yet a published research benchmark; excluded from catalog count. | [Data / project](https://github.com/amirhebeish/multi-uav-formation-flight) · [Documentation](https://github.com/amirhebeish/multi-uav-formation-flight) | Extension |
| **S22** MCPP optimized DARP | pre-2024 | excluded | Older original software; do not count solely due to later citations. | [Data / project](https://github.com/savvas-ap/mCPP-optimized-DARP) · [Documentation](https://github.com/savvas-ap/mCPP-optimized-DARP) | Extension |



### 10.1 Catalog records and current bibliography

The 23 uncited source records are retained in Section 6 and the downloadable index. Citation selection is separate from resource screening and does not imply that an omitted reference is invalid.

## 11. Search and screening methodology


**Period:** 1 January 2024 to 24 December 2026. Include dated publications or dated releases. A publication about older software is identified as such; no older underlying dataset is recounted merely because it was cited later. Deposit/year and final paper/year are distinguished.

### 11.1 Sources consulted
Publisher and proceedings landing records (IEEE Xplore, ACM, CVF, AAAI, NeurIPS, Elsevier, Springer, Wiley, MDPI), arXiv, primary data repositories (Zenodo, Figshare, Mendeley Data, Bristol Research Data, institutional websites), NLM Dataset Catalog, GitHub and Hugging Face project/dataset documentation. Specific URLs and roles are in the register. Search was web-index assisted, not a full licensed bibliographic database export or a crawl of all GitHub. No global search hit count is asserted.

Representative search phrases used:
- multi UAV cooperative coverage path planning benchmark dataset GitHub 2024 2025 2026
- multi drone coverage exploration path planning dataset GitHub 2024 2025
- multi UAV field experiment data repository coverage path planning 2025 2026 Zenodo figshare
- multi drone mapping exploration dataset 2024 2025 multi UAV SLAM dataset GitHub cooperative
- multi-agent aerial robot benchmark 2024 2025 2026 navigation multi UAV GitHub simulator
- multi UAV coverage path planning benchmark scenario instances dataset 2024 2025 2026 Mendeley
- UAV swarm real flight trajectories autonomous multi UAV motion dataset Zenodo
- FANET simulation artifact and communication benchmarks 2024–2026
- Targeted searches by dataset name/DOI/deposit ID, including CoreSense, PoC2, mUDAI, UVDAR, CARIC, AeroCollab3D, MVDRP, MDRP-P, ESARBench, Osprey, GrapeSLAM, PASTEL, UAVScenes, IDF_DS and AIResQ.

### 11.2 Decisions
1. Record primary source, artifact type, agent configuration, reported release, publication/deposit year.
2. A–C includes multi-UAV mission/perception/component evidence, mixed air-ground systems, or directly relevant task planners. A contains mission-related static/evaluable artifacts, not all executable.
3. D–E capture transferable routing problems, control simulators and single-UAV sensing separately. They do not substantiate multi-UAV performance.
4. Record paper-only methods separately. Unconfirmed data access is never claimed as available. AGI-Coop full corpus and 4D swarm dataset stay on watchlist.
5. Merge versions, train/test sets, and companion records except where distinct artifact scope is documented. Related algorithms/implementations can be separate resources, not independent datasets.
6. Preserve original paper decisions as historical provenance; the revised article explicitly incorporates extension classifications.
7. Archive contents and code not independently executed or downloaded. Documentary evidence and source-reported values only. Missing licenses and other metadata remain unknown.

This is a **curated expanded resource review**, not a PRISMA systematic review or exhaustive cross-platform search. Counts refer to supplied catalog only. To update, propose a candidate with source evidence, record new verified entries directly in the relevant tables.


### 11.3 GitHub-specific search and normalization

Search by publication titles, dataset names, DOI/deposit identifiers and repository owner/name. Normalize GitHub paths to owner/repository pairs, preserving role and provenance. For a future dated update, optionally query the [GitHub REST repository metadata API](https://docs.github.com/en/rest/repos/repos) and [repository search API](https://docs.github.com/en/rest/search/search); record query, retrieval date, filters, candidate decisions, errors and rate limits. These two links are methodological references, not part of the 200-URL evidence register. No live API crawl or dynamic metadata collection was performed for this snapshot. The citation revision does not enlarge the original resource-search window or imply that the entire web has been systematically searched.


## 12. Proposed benchmark and reproducibility protocol


This protocol is a research design recommendation, not a new experiment or a claim that the listed resources implement every measure.

| Evaluation dimension | Required inputs | Measure and definition | Appropriate resources | Critical caveat |
|---|---|---|---|---|
| Area coverage | Accessible ROI, realized positions, time-aligned valid sensing footprints | C(t) = area(union of valid footprints intersect ROI)/area(ROI) | A02, A04, A10, A11, A12 | A02 provides planned waypoints; distinguish planned/realized |
| Inspection quality | ROI surface or target set, view and resolution threshold, accepted observations | Valid inspected surface / accessible surface; target completion | A01, A10, A13–A15 | Geometry and camera visibility must be identical |
| Allocation | Task manifest, eligibility, assignment, deadlines | Completed tasks / eligible tasks; maximum load; makespan | A03, A06, A07, A11, D01 | Fixed task definition and budget; not area coverage |
| Adaptivity | Time-stamped disturbances; initial and updated tasks; recovery events | Replan compute time; event-to-reassignment latency; completion after event | A03, A06, A11, A15 | Replanning time is not recovery time; only A11 has documented fault-triggered reassignment logs among these examples |
| Revisit | Weighted cells and time-stamped valid observations | Time since last valid observation, e.g. 95th percentile | A04, A06 | Unvisited cells censored or penalized explicitly |
| Motion safety | Executed trajectories, geometry and min distance | Collision count, minimum separation, flight-envelope breaches | A05, A12, A15, E01, E02 | Same agent count, geometry and time |
| Network reliability | Packet timestamps, route and received data; flight conditions | Delivery ratio, delay p95, connectivity fraction and longest outage | C07, C10, C11, A12 | Classification accuracy is not packet success |
| Estimation | Calibrated reference poses and clock alignment | Absolute/relative trajectory error (RMSE) | C01, C04, C09, E05–E07 | Report alignment, reference and units |
| Perception | Labeled observations, common evaluation split | AP/mAP, recall, ID consistency under identical protocol | B01–B10, E09, E10 | Different categories and box conventions not comparable |
| Energy | Time, electrical power or calibrated dynamics | Integrated energy per mission (Wh); energy per valid area | E11, D02 | Model vs measured energy distinguished |
| Computation | Identical hardware, simulator, seed and pipeline | Wall time, solve time, peak memory, step time | A03, A06, A12, E01–E03 | Simulator speed is not planner real-time capability |
| Workload/overlap | Per-UAV observation footprints or assigned tasks | Duplicate observed area / union area; workload spread | A10, A11, A15 | Define overlap counting and required repeated observations |

### 12.1 Illustrative software-test configuration

For a proposed coverage/adaptation test, use A11 CoreSense logs to identify a documented assignment-change event and expected observation/mission indicators, and A15 ROS 2 CARIC for a separate executable inspection scenario with dynamic task discovery. Specify the scenario, fleet, sensor conditions, task acceptance criterion, event timing, plan revisions and test oracle before execution. Compare task completion, inspection quality, reassignment latency and failures only under matched test conditions; recovery latency requires an explicitly implemented disturbance scenario. The catalog does not establish interoperability or a completed joint experiment.

### 12.2 Minimal experiment manifest
Record resource ID/version, URL, archive checksum if actually downloaded, license, ROI, coordinate frame, timestamps, calibration, fleet size/types, sensing footprint, communication model, uncertainty, disturbances, execution environment/software commit, policy seed, horizon, task and success criteria, hardware and compute budget. Save planned and realized paths separately. Recorded dataset replay cannot produce counterfactual flight outcomes; use validated interactive environments to assess alternative plans.

Run algorithms on the same task manifest and constraints; report all seeds, median/IQR or mean/SD, failures, timeouts and denominator. For perception, evaluate on same annotation set and split. For routing, compare route cost and feasibility rather than area coverage. Aggregate only commensurate units. Treat overlapping families as correlated (U2UData and U2UData+, CARIC versions, curated multispectral images).



## 13. Repository files, reproduction and citation

All catalog tables and source links are visible on this page. The machine-readable files provide the same evidence for filtering and reproduction.

| Directory or file | Contents |
| --- | --- |
| [data/](data/) | Resource catalog, evidence classifications, benchmark matrix, source and URL indexes, screening records, published quantities and comparisons, and the current bibliography. |
| [analysis/](analysis/) | Catalog statistics, task/access cross-classification, and figures (PDF and PNG). |
| [docs/](docs/) | Data dictionary, search protocol, benchmark protocol, catalog analysis and bibliographic metadata. |
| [scripts/](scripts/) | Reproduction and consistency-checking scripts. |
| [CITATION.cff](CITATION.cff) | Citation metadata. |

Reproduce the catalog analysis from the repository root:

```bash
python -m pip install -r requirements.txt
python scripts/review_counts.py > analysis/review_counts.json
python scripts/joint_task_access.py
python scripts/make_figure1.py
python scripts/make_figure2.py
python scripts/validate_repository.py
```

The numerical outputs summarize documented catalog metadata, not independent flight or simulator experiments. Access routes may change; review the source providers' releases and licenses before use. Third-party datasets and software are not redistributed here.

Cite the review once published, the catalog using [CITATION.cff](CITATION.cff), and each primary dataset/software record used in subsequent research. Report the catalog evidence cutoff, resource IDs and source release versions when reproducing comparisons. To propose corrections or additions, include the source URL or DOI, release date, agent configuration, task evidence and limitations. No blanket third-party license is implied.
