# Numerical experiment: targeted falsification of the Jeffreys retention conjecture

**Question.** Can any admissible finite-state device beat J_h/4 ≤ G(rh)·b (question A in the [conjecture module](../03_Theory/Nonlinear%20retention%20conjecture.md))? This is tested away from the weak-coupling and short-delay regimes where the bound is already understood. A secondary question is whether driven devices beat passive ones at finite coupling (question C).

**Status.** This is floating-point optimization evidence, not a proof. It was run on 29 November 2026 on the MIT Engaging cluster: a 96-task Slurm array, then a second phase of 205 tasks and a third phase of 40 tasks. Model, units (r = θ = 1) and accounting are exactly the frozen specification.

## Method

- **Script.** [`retention_falsification.py`](retention_falsification.py); the Slurm wrapper is in [`slurm/`](slurm/).
- **Device families.** Graph masks: complete graphs (3–8 states), rings (4–10), ladders, i.e. 2×L delay lines with rungs (4–10), sensor×memory cascades (4–8), and two-state devices.
- **Two modes per mask.**
  - *Passive.* x-dependent energies and x-dependent symmetric barriers, so signal-dependent kinetic barriers are allowed.
  - *Driven.* Every masked rate is free.
- **Grid.** rh ∈ {0.25, 0.5, 1, 2, 4} and work floors b_min ∈ {0.03, 0.3, 1, 3}, giving 820 configurations.
- **Optimizer.** It maximizes R = J_h/(4G(rh)b) under a soft b ≥ b_min penalty, using L-BFGS-B. There are six random starts with log-rate spreads of 1, 3 and 6, to seed metastable and rare-state designs, each followed by basin hopping.
- **Cross-check.** Statistics come from the joint generator: the stationary law by linear solve, P(Z_t | X_{t−h}) from expm(Qh), and b as the total Schnakenberg entropy production. On random devices of every family they agree with the independent standard-library implementation in `retention_jeffreys_check.py` to within 10⁻¹³.
- **High precision.** The 40 largest ratios were recomputed with mpmath at 50 digits (`verify` mode), using LU stationary solves and `mpmath.expm`.

## Results

**Phase 1: broad targeted search (820 configurations).** No ratio exceeded 1.

| rh | max R, b ≥ 0.03 | b ≥ 0.3 | b ≥ 1 | b ≥ 3 |
| --- | ---: | ---: | ---: | ---: |
| 0.25 | 0.9969 | 0.9698 | 0.8930 | 0.6819 |
| 0.5 | 0.9942 | 0.9450 | 0.8199 | 0.5570 |
| 1 | 0.9892 | 0.9052 | 0.7234 | 0.4201 |
| 2 | 0.9819 | 0.8462 | 0.6014 | 0.3213 |
| 4 | 0.9725 | 0.7954 | 0.5533 | 0.2609 |

(The maximum is over passive and driven devices and all families; the raw records are in `data/retention_falsification/phase1_summary.jsonl`.)

- *Where the near-equality sits.* The maximum falls monotonically with b at every delay, and with delay at every b ≥ 0.3. Near-equality occurs only at the smallest work, as the weak-coupling proposition predicts.
- *High precision.* The 40 largest ratios, all at b ≈ 0.03, recompute at 50 digits to at most 0.99686752. They differ from float64 by at most 6·10⁻¹³; the smallest stationary probability among them is 1.6·10⁻¹⁶.
- *Pitfall found.* In a separate two-state probe, the closed-form slow eigenvalue μ₀ = L+½−w cancelled catastrophically at rates near 10¹⁰⁰. This produced spurious ratios equal to 1/G(rh). The stable form μ₀ = Δ/(L+½+w) removes them. The generator-based script is not affected. Any reported ratio above 1 should be checked for this kind of cancellation before it is believed.

**Phase 2a: driven optimization warm-started at the passive optima (60 runs).** Driven devices contain passive ones, so each (rh, b_min) was restarted from its three best passive optima with all rates free. The driven optimum rose by at most 0.011, at rh = 2, b ≥ 3, and typically by less than 0.002. Locally, the passive optima found in phase 1 are therefore nearly stationary under driving perturbations. *(This phase recorded only a triangle-based affinity diagnostic, which is blind on ring and ladder graphs. Whether the small gains used cycle driving was not determined.)*

**Phase 2b: equal-effort passive versus driven at high work (144 runs, 8 starts each, 25 minutes per run).** Six (rh, b) points were tested on ring, ladder and cascade graphs with 10–12 states and on 6-state complete graphs. The table gives the best R found.

| rh, b ≥ | best passive, ≤ 12 states (phases 1–2) | best driven, ≤ 12 states | identical-bit passive array, 64 bits |
| --- | ---: | ---: | ---: |
| 0.5, 3 | 0.521 | 0.558 | 0.505 |
| 1, 3 | 0.391 | 0.439 | 0.413 |
| 2, 1 | 0.611 | 0.615 | — |
| 2, 3 | 0.303 | 0.344 | 0.338 |
| 4, 1 | 0.546 | 0.575 | 0.547 |
| 4, 3 | 0.239 | 0.287 | 0.288 |

- *The array column.* It comes from `retention_array_baseline.py`: N identical direct bits, which lump exactly to an (N+1)-state passive birth–death chain, optimized over rate and coupling. Its values rise with N and are close to saturation by N = 64, for example 0.259, 0.279 and 0.288 at N = 16, 32 and 64 for rh = 4, b = 3.
- *Same graph and size.* Driven devices beat passive ones in nearly every case, and by large margins at b ≥ 3: for example 0.287 against 0.184 on a 12-state ring at rh = 4.
- *Larger passive devices.* At (rh, b) = (4, 3) and (2, 3), large homogeneous passive arrays match or exceed the best driven devices found. At (0.5, 3) and (1, 3), 12-state driven devices exceed every passive device found, including 64-bit (65-state) arrays. The driven values were confirmed at 50 digits: 0.5583396355 and 0.4388979667.
- *Mechanism of the driven winners.* The parameters are stored in `data/retention_falsification/`. Each input value drives the ring with a large cycle affinity of about 13–15 per cycle, in opposite directions for X = ±1, so the net ring current is close to zero. The posterior mean m₀(z) rises monotonically around the ring and resets through one fast, almost unoccupied transit state. The device acts like a fuel-driven counter whose direction is steered by the input. It is not a clock-type delay line.

## What this shows and does not show

- **A.** The search found no counterexample across these families and regimes. The evidence is stronger than before away from weak coupling, but only for devices with at most 12 states, plus lumped homogeneous arrays. Larger general devices, non-normal delay lines with many stages, and singular limits remain untested.
- **C.** Evidence that passive optimality fails *at fixed state count* is robust in this search. Whether it fails over passive devices of *every* size is not established. At two points the best driven 12-state device beat every passive device found, including large homogeneous arrays. The passive supremum over all sizes is unknown, and heterogeneous passive arrays and larger general passive chains were run as phase 3 (below). A sound statement of a driven advantage needs either a proof of a passive upper bound at finite coupling or an explicit infinite-size argument.
- **For the unified theory.** If confirmed, this would be a resource trade-off: fuel substitutes for state count, that is, for hardware size, in temporal memory. That matches the review's "resource-dependent architecture" theme, but it is a numerical observation, not a theorem.

## Phase 3 (larger passive devices; results pending at the time of writing)

Thirty runs compared free passive rings with 16–32 states and driven rings with 16–24 states at (rh, b) = (0.5, 3) and (1, 3), with 6 starts and 90 minutes each. Ten runs tested two-population heterogeneous passive bit arrays (`retention_hetero_array.py`, up to 36 bits). Results are recorded below once complete.
