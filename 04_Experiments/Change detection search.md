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
- *Passive versus driven.* Passive and driven values coincide for two states (every two-state device is passive), and are close for general graphs at low work. At b = 10 and h = 0.5, an 8-state driven ring (0.545) beats the 8-state passive ring (0.465) and the 81-state passive fast+slow array (0.532). This is one observation, not a separation.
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
