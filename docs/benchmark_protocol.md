# Suggested benchmark and reproducibility protocol

This protocol is a research design recommendation, not a new experiment or a claim that the listed resources implement every measure.

| Evaluation dimension | Required inputs | Measure and definition | Appropriate resources | Critical caveat |
|---|---|---|---|---|
| Area coverage | Accessible ROI, realized positions, time-aligned valid sensing footprints | C(t) = area(union of valid footprints intersect ROI)/area(ROI) | A02, A04, A10, A11, A12 | A02 provides planned waypoints; distinguish planned/realized |
| Inspection quality | ROI surface or target set, view and resolution threshold, accepted observations | Valid inspected surface / accessible surface; target completion | A01, A10, A13–A15 | Geometry and camera visibility must be identical |
| Allocation | Task manifest, eligibility, assignment, deadlines | Completed tasks / eligible tasks; maximum load; makespan | A03, A06, A07, A11, D01 | Fixed task definition and budget; not area coverage |
| Adaptivity | Time-stamped disturbances; initial and updated tasks; recovery events | Replan compute time; disturbance-to-recovery latency; completion after event | A03, A06, A11, A15 | Replanning time is not recovery time |
| Revisit | Weighted cells and time-stamped valid observations | Time since last valid observation, e.g. 95th percentile | A04, A06 | Unvisited cells censored or penalized explicitly |
| Motion safety | Executed trajectories, geometry and min distance | Collision count, minimum separation, flight-envelope breaches | A05, A12, A15, E01, E02 | Same agent count, geometry and time |
| Network reliability | Packet timestamps, route and received data; flight conditions | Delivery ratio, delay p95, connectivity fraction and longest outage | C07, C10, C11, A12 | Classification accuracy is not packet success |
| Estimation | Calibrated reference poses and clock alignment | Absolute/relative trajectory error (RMSE) | C01, C04, C09, E05–E07 | Report alignment, reference and units |
| Perception | Labeled observations, common evaluation split | AP/mAP, recall, ID consistency under identical protocol | B01–B10, E09, E10 | Different categories and box conventions not comparable |
| Energy | Time, electrical power or calibrated dynamics | Integrated energy per mission (Wh); energy per valid area | E11, D02 | Model vs measured energy distinguished |
| Computation | Identical hardware, simulator, seed and pipeline | Wall time, solve time, peak memory, step time | A03, A06, A12, E01–E03 | Simulator speed is not planner real-time capability |
| Workload/overlap | Per-UAV observation footprints or assigned tasks | Duplicate observed area / union area; workload spread | A10, A11, A15 | Define overlap counting and required repeated observations |

## Minimal experiment manifest
Record resource ID/version, URL, archive checksum if actually downloaded, license, ROI, coordinate frame, timestamps, calibration, fleet size/types, sensing footprint, communication model, uncertainty, disturbances, execution environment/software commit, policy seed, horizon, task and success criteria, hardware and compute budget. Save planned and realized paths separately. Recorded dataset replay cannot produce counterfactual flight outcomes; use validated interactive environments to assess alternative plans.

Run algorithms on the same task manifest and constraints; report all seeds, median/IQR or mean/SD, failures, timeouts and denominator. For perception, evaluate on same annotation set and split. For routing, compare route cost and feasibility rather than area coverage. Aggregate only commensurate units. Treat overlapping families as correlated (U2UData and U2UData+, CARIC versions, curated multispectral images).
