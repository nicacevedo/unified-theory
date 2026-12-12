# Numerical experiment: work-limited temporal change detection

**Question.** For the comparison target Y = X_tX_{t−h}, what change-detection capacity D_h = Var(E[Y|Z])/(1−ρ²) can finite devices reach at work b, and which architectures reach it? The theory, definitions and interpretation are in the [change-detection module](../03_Theory/Temporal%20change%20detection.md).

**Status.** Floating-point optimization evidence, not proof. It was run on 29 November 2026 on the MIT Engaging cluster, as 192 one-CPU array tasks on `mit_normal` and `mit_preemptable` (phase 1), then 96 tasks (phase 2). Model, units (r = θ = 1) and accounting are the frozen specification. b is the total stationary entropy production, equal to the device medium entropy flow.

## Method

- **Script.** [`change_detection_search.py`](change_detection_search.py); the Slurm wrapper is [`slurm/change_detection.sbatch`](slurm/change_detection.sbatch).
- **Statistics.** The joint law P(X_{t−h}, X_t, Z_t) comes from the stationary law of the joint generator and expm(Qh). The self-tests (`check` mode) check four things:
  - the symmetric direct bit has D = 0;
  - exact lumping of identical bits;
  - a brute-force path sum;
  - the prior independence of Y from each endpoint.
  Codex's two-state closed form agrees with the generator computation to 10⁻¹⁵.
- **Families.**
  - Two-state devices.
  - Complete graphs (3–6 states), rings (4–8), 2×L ladders (6–8) and sensor×memory cascades (4–8), each passive or driven (as in the [retention search](Retention%20falsification%20search.md)).
  - Lumped arrays of identical symmetric direct bits (N = 2–32).
  - Two-bit and two-population fast+slow arrays (up to 8+8 bits, 81 lumped states).
- **Grid.** h ∈ {0.5, 1, 2, 4}. Two goals:
  - maximize D under b ≤ B, for B ∈ {0.01, …, 10}, using a soft penalty followed by SLSQP with a hard constraint;
  - maximize D/b with no budget.
- **Optimizer.** Six L-BFGS-B starts with basin hopping, 300 s per configuration.
- **Coverage.** 1120 configurations; 1114 finished. Six were lost to preemption and rerun in phase 2.
- **Data.** Compact records are in `data/change_detection/phase1_summary.jsonl`. Device matrices are kept for the ratio-optimal and b = 10 records.

## Phase 1 results

Best D found by architecture class:

| h | class | D at b ≤ 0.01 | 0.1 | 1 | 3 | 10 | best D/b (at b*) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 0.5 | two-state | 0.0009 | 0.0085 | 0.0488 | 0.0569 | 0.0570 | 0.0904 (b* → 0) |
| | general graphs, 3–8 states | 0.0012 | 0.0121 | 0.1270 | 0.3516 | 0.5446 | 0.1271 (ladder, driven, 8 states, b* = 1.6) |
| | symmetric arrays and fast+slow arrays | 0.000007 | 0.0007 | 0.0476 | 0.2122 | 0.5323 | 0.0709 (two-bit comparator, b* = 2.8) |
| 1 | two-state | 0.0010 | 0.0097 | 0.0486 | 0.0532 | 0.0532 | 0.1053 (b* → 0) |
| | general graphs | 0.0012 | 0.0125 | 0.1293 | 0.3212 | 0.4362 | 0.1280 (ladder, passive, 6 states, b* = 0.71) |
| | arrays | 0.000011 | 0.0010 | 0.0519 | 0.2108 | 0.4655 | 0.0703 (8+8 array, b* = 3.1) |
| 2 | two-state | 0.0007 | 0.0065 | 0.0255 | 0.0263 | 0.0263 | 0.0729 (b* → 0) |
| | general graphs | 0.0010 | 0.0099 | 0.0921 | 0.2276 | 0.2713 | 0.1043 (ladder, driven, 8 states, b* = 4·10⁻⁴) |
| | arrays | 0.000011 | 0.0010 | 0.0469 | 0.1553 | 0.3121 | 0.0561 (8+8 array, b* = 2.4) |
| 4 | two-state | 0.0002 | 0.0013 | 0.0034 | 0.0034 | 0.0034 | 0.0159 (b* → 0) |
| | general graphs | 0.0006 | 0.0061 | 0.0506 | 0.0964 | 0.0991 | 0.0631 (ladder, driven, 8 states, b* = 4·10⁻⁴) |
| | arrays | 0.000006 | 0.0006 | 0.0260 | 0.0826 | 0.1337 | 0.0290 (8+8 array, b* = 1.9) |

**Observations.**
- *Weak coupling.* At small b, the symmetric weakly coupled designs (arrays, two-bit comparator) have D scaling like b². For example, at h = 1 they reach 1.1·10⁻⁵ at b = 0.01 and 1.0·10⁻³ at b = 0.1. At b = 0.01 they fall 100–170× below general devices, as the O(ε⁴) proposition predicts.
- *Low-work slope.* General devices keep D/b ≈ 0.10–0.12 (h ≤ 2) and ≈ 0.06 (h = 4) down to b ≈ 10⁻⁴. Two-state devices reach their supremum D/b as b → 0, and their values match Codex's independent sparse-family computation to 4 digits.
- *Passive versus driven (historical restricted-search ranking; withdrawn as evidence of a fuel advantage after the cap-free recheck).* Passive and driven values coincide for two states (every two-state device is passive), and are close for general graphs at low work. At b = 10 and h = 0.5, an 8-state driven ring (0.545) beats the 8-state passive ring (0.465) and the 81-state passive fast+slow array (0.532). This is one observation, not a separation.
- *High work.* The 81-state fast+slow arrays are best at h ≥ 1. Values still rise with size, so the high-work numbers are lower bounds for each family.
- *Optimizer quality.* Within a family, D is not always monotone in state count; for example the complete graph with 5 states at b = 10, h = 2 is below the one with 4. Large-n values are therefore lower bounds.

## Audit (Codex, 29 November, independent implementation)

The 44 top records (all general graphs with ≤ 12 states) were recomputed from scratch at 40 digits.
- *Reproduction.* Relative discrepancies are at most 1.35·10⁻¹¹ for b and 1.2·10⁻¹⁰ for D. The smallest joint stationary probability is 7.3·10⁻¹⁰.
- *Admissibility.* Support is reciprocal. Passive records satisfy x-wise detailed balance to 5·10⁻¹⁵ (spanning-tree cycle affinities).
- *Values.* Best D/b is 0.12706 (h = 0.5), 0.12801 (h = 1), 0.10427 (h = 2) and 0.06305 (h = 4). Two-state values from an independent differential-evolution search are 0.09040, 0.10532, 0.07287, 0.01590.
- *Corrections applied.*
  - The best h = 0.5 ratio is 0.127, not 0.128.
  - The h = 1 persistence detector is approximately, not exactly, symmetric, and its intermediate states have |m₀| up to 0.29.
  - A flip-reset timer is not a sufficient statistic (D_τ < 1).
  - One b = 10 record has b = 10.00023, slightly above its budget.
  - The audit sample contained no array records, so the weak-coupling comparison rests on the phase-1 data and the proposition, not on the audit.
- *Accounting.* The joint Schnakenberg sum splits into device edges plus signal edges (for example 0.340 + 0.373 at h = 1). At stationarity it equals the device medium entropy flow, 0.7125, which is the b used here.

## Phase 3: joint work–activity budgets (405 runs)

**Design.** D was maximized subject to b ≤ B and activity ≤ A, both enforced as hard constraints after the soft search.
- *Activity.* The mean total device jump rate, per correlation time.
- *Families.* Rings (4, 6, 8 states), an 8-state ladder, a 6-state cascade and a 5-state complete graph, each passive and driven; two-state devices; the two-bit comparator; and a 4+4 fast+slow array (25 lumped states).
- *Grid.* h ∈ {0.5, 1, 2}, B ∈ {0.1, 1, 10}, A ∈ {1, 10, 100}.
- *Optimizer.* 300 s per configuration on `mit_preemptable`.
- *Coverage and data.* All 405 configurations finished, and no record violates either budget by more than 1%. Data: `data/change_detection/phase3_activity.jsonl`, with device matrices kept for the best record in each cell.

Best D found:

| h | B | A = 1 | A = 10 | A = 100 | no activity cap (phase 1) |
| --- | --- | ---: | ---: | ---: | ---: |
| 0.5 | 1 | 0.106 (driven ring 8) | 0.125 | 0.126 | 0.127 |
| 0.5 | 10 | 0.363 (driven complete 5) | 0.535 (driven ladder 8) | 0.542 (driven ladder 8) | 0.545 (driven ring 8, activity 19) |
| 1 | 1 | 0.103 | 0.125 | 0.126 | 0.129 |
| 1 | 10 | 0.330 (driven ring 6) | 0.424 (driven ladder 8) | 0.432 (driven ladder 8) | 0.466 (8+8 array, activity 7000) |
| 2 | 1 | 0.083 | 0.092 | 0.092 | 0.092 |
| 2 | 10 | 0.234 (driven ring 8) | 0.255 (driven ring 8) | 0.255 (driven ladder 8) | 0.312 (8+8 array, activity 6200) |

At B = 0.1 the best values (0.0095–0.0125) are nearly independent of A.

**Observations.**
- *Low and moderate work are activity-cheap.* At b ≤ 1, general devices with 5–8 states lose at most about 20% when the activity is capped at A = 1, and almost nothing at A = 10. Arrays depend heavily on activity: at B = 1, A = 1 they reach only 0.02–0.03.
- *High work is activity-hungry, and the ranking changes.* Without a cap, the best designs at h ≥ 1 are graded fast+slow arrays using thousands of jumps per correlation time. With A ≤ 100, compact 8-state graphs are best (h = 1: 0.432 against 0.412 for the 25-state array). With A = 1 the arrays fall to 0.14–0.30.
- *Driven versus passive (withdrawn 29 Nov, late: artefact of the passive energy cap; see [passive versus driven](../03_Theory/Passive%20versus%20driven%20separation.md)).* With b ≤ 1 they are equal within about 2%. At b = 10 the best driven device beats the best passive one in every cell, by 0.4–11%. The largest gap is at h = 2, A = 1 (0.234 against 0.210). This is optimization evidence at fixed state count, not a separation.
- *Caveat.* Optimizer quality limits every entry. The larger arrays from phase 1 (8+8 bits) were not rerun under activity caps.

## Phase 2: larger devices (202 runs)

**Design.**
- *Ratio goal (κ).* Complete graphs with 7–8 states and rings, ladders and cascades with 10–12 states, passive and driven.
- *Budget goal.* B ∈ {3, 10, 30}, for rings and ladders with 10–12 states and for lumped arrays: two populations of 16 bits (289 states), three populations of 4 bits (125 states), and an asymmetric 8+8 array.
- *Runs.* 1200 s per configuration on `mit_normal`. The six phase-1 configurations lost to preemption were rerun here.
- *Data.* `data/change_detection/phase2_scaling.jsonl`.

**κ saturates with state count.** The best D/b found is 0.1292 (h = 0.5, driven complete graph, 8 states), 0.1294 (h = 1), 0.1053 (h = 2) and 0.0652 (h = 4). These are within 0.002 of the 8-state values from phase 1, against an upper bound of 1.58–8.0 (§4a of the theory note).

**High-work capacity still grows with size.** Best D found:

| h | b ≤ 3 | b ≤ 10 | b ≤ 30 |
| --- | --- | --- | --- |
| 0.5 | 0.355 (driven ladder 10) | 0.592 (driven ladder 12, activity 25) | 0.697 (16+16 array, activity 14 000) |
| 1 | 0.337 (driven ladder 12) | 0.506 (driven ladder 12, activity 14) | 0.586 (16+16 array) |
| 2 | 0.239 (driven ladder 12) | 0.341 (16+16 array) | 0.386 (16+16 array) |
| 4 | 0.119 (driven ladder 12) | 0.162 (16+16 array) | 0.172 (16+16 array) |

- *Three populations do no better than two.* The 4+4+4 array equals the 8+8 array to four digits at b = 30, so a third timescale did not help in these runs.
- *Passive graphs do not use large budgets.* Passive 10–12-state rings and ladders settle at b ≈ 5–8 even when B = 10 or 30, so extra work does not help them at that size. Driven graphs of the same size keep improving.
- *Driven beats passive at fixed size and high work (withdrawn 29 Nov, late: the passive families capped the energy span at 20 k_BT. Cap-free passive devices match: certified 0.562341 vs 0.563767 at n = 8, and 0.6041 vs 0.6041 at n = 12, h = 0.5. See [passive versus driven](../03_Theory/Passive%20versus%20driven%20separation.md)).* At b ≤ 10 the driven 12-state ladder reaches D = 0.5923 (h = 0.5) and 0.5055 (h = 1). The best passive 10–12-state rings and ladders reach 0.4528 and 0.4472. At these two points the driven ladder also beats the best passive device found of any size: the 289-state array reaches 0.5418 and 0.4839, with activity of about 17 000 against 25 and 14. At h ≥ 2 and b = 10 the 289-state array is best. These are optimization results, not a separation; the passive supremum over all sizes is unknown.

**Audit of phase 2 (Codex, independent evaluator, 50 digits, 16 ring and ladder records at b ≤ 10).**
- *Reproduction.* Maximum relative discrepancies are 3·10⁻¹⁴ for b, 1.5·10⁻¹⁰ for D and 8·10⁻¹⁴ for activity. Passive records satisfy x-wise detailed balance to 5·10⁻¹⁵.
- *Driven ladder values.* Confirmed: D = 0.59233830 (b = 9.99999908, activity 25.3) and 0.50548046 (b = 9.99999868, activity 14.4).
- *Correction.* One driven 12-state ring record has b = 10.00025, slightly above its budget. It does not affect the ladder results.
- *Mechanism of the h = 0.5 driven ladder.* It acts as a fuel-driven timer.
  - Two long-lived "settled" states hold 74.7% of the probability, with m₀ ≈ ±0.998 and E[Y|z] ≈ 0.94.
  - After a signal flip, the stationary currents (about 0.17–0.21 on most edges) run a directed multistep path through intermediate states whose E[Y|z] is between −0.91 and 0.29 ("recent change") to the opposite settled state.
  - Fixed-x cycle affinities reach 11.8.
  - The audit confirms the timer interpretation qualitatively. It found that the stationary data do not establish a literal counter.
- *Not verified by the audit.* The 289-state array value was not recomputed.
