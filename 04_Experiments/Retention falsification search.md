# Numerical experiment: targeted falsification of the Jeffreys retention conjecture

**Question.** Can any admissible finite-state device beat J_h/4 ≤ G(rh)·b (question A in the [conjecture module](../03_Theory/Nonlinear%20retention%20conjecture.md))? This is tested away from the weak-coupling and short-delay regimes where the bound is already understood. A secondary question is whether driven devices beat passive ones at finite coupling (question C).

**Status.** This is floating-point optimization evidence, not a proof. It was run on 29 November 2026 on the MIT Engaging cluster: a 96-task Slurm array, then follow-up phases of 205, 40 and 2 tasks. Model, units (r = θ = 1) and accounting are exactly the frozen specification.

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
- *Mechanism of the driven winners* (corrected after the Codex audit below). The parameters are stored in `data/retention_falsification/`. With the ring oriented i → i+1, the cycle affinities for (X = +1, X = −1) are (−14.83, +7.69) at rh = 0.5 and (+12.85, −12.99) at rh = 1. The two input values therefore drive the ring in opposite directions. The conditional joint edge currents almost cancel edge by edge, leaving a small constant net ring current. On the occupied arc of the ring, the present-input posterior m₀ runs as a broad monotone ramp from about +0.94 to −0.95. Low-occupancy states, with probabilities near 10⁻⁴ to 10⁻⁵, bridge the ends of the ramp. The device behaves like a fuel-driven counter steered by the input, with a low-occupancy return path. It is not a clock-type delay line.

## What this shows and does not show

- **A.** The search found no counterexample across these families and regimes. The evidence is stronger than before away from weak coupling, but only for devices with at most 12 states, plus lumped homogeneous arrays. Larger general devices, non-normal delay lines with many stages, and singular limits remain untested.
- **Audit (Codex, 29 November, independent implementation).**
  - *Confirmed.* The two driven R values reproduce: 0.5583396355 and 0.4388979667, with G(rh) = 0.78741 and 0.62143. The devices are admissible, and b equals the full joint Schnakenberg entropy production, including the signal-edge part.
  - *Correction 1, soft penalty.* The work floor is soft. Both winners, and the passive records compared with them, sit at b ≈ 2.9995 rather than b ≥ 3.
  - *Correction 2, non-nested caps.* The bounded families are not nested. Passive log-rates reach about ±20 because energies and barriers are capped separately, while driven log-rates are capped at ±10. Each family can therefore reach devices the other cannot, a bias that could act in either direction.
  - *Correction 3.* Optimization ranking does not prove a separation, even at equal state count.
- **C (historical result, withdrawn by the cap-free recheck on 29 November).** Earlier evidence that passive optimality fails *at fixed state count* is consistent across masks and sizes in this search, but it is not a proof. With the audit's caveats, it is evidence, not an established separation. Whether it fails over passive devices of *every* size is not established. At two points the best driven 12-state device beat every passive device found, including large homogeneous arrays. The passive supremum over all sizes is unknown, and heterogeneous passive arrays and larger general passive chains were run as phase 3 (below). A sound statement of a driven advantage needs either a proof of a passive upper bound at finite coupling or an explicit infinite-size argument.
- **Correction (29 Nov, late).** Not confirmed. The passive families here capped |E| ≤ 10, an energy span of 20 k_BT. Tree-supported passive devices, and a cyclic passive family without that cap, reach certified R = 0.558478789 (8 states) and 0.581239243 (12 states) at (0.5, 3), and 0.439145 at (1, 3). These are at or above every driven value. The driven 12-state ring is effectively a passive chain: pruning its cycle-closing edge, which carries 3·10⁻⁶ of its traffic, leaves R unchanged. See [passive versus driven](../03_Theory/Passive%20versus%20driven%20separation.md).
- **Historical interpretation (withdrawn as evidence by the later cap-free recheck).** If confirmed, this would be a resource trade-off: fuel substitutes for state count, that is, for hardware size, in temporal memory. That matches the review's "resource-dependent architecture" theme, but it is a numerical observation, not a theorem.

## Phases 3–4: larger passive devices and an exact work floor

**Phase 3 (40 runs).** Free passive rings with 16, 24 and 32 states and driven rings with 16 and 24 states were run with 6 starts and 90 minutes each. Two-population passive bit arrays (`retention_hetero_array.py`) were run with up to 36 bits, lumped to the count pair.

| rh, b ≈ 3 | passive ring 16 / 24 / 32 | two-population array, best | driven ring 16 / 24 |
| --- | ---: | ---: | ---: |
| 0.5 | 0.5235 / 0.4964 / 0.4837 | 0.5041 (6+30 bits) | 0.5431 / 0.5431 |
| 1 | 0.3515 / 0.3897 / 0.3484 | 0.4116 (6+30 bits) | 0.4455 / 0.4390 |

- *Heterogeneous arrays.* The two-population optima converge to equal rates and couplings, so heterogeneity gave no gain.
- *Optimizer limit.* Values for the larger rings fall with size in both modes. The optimizer therefore degrades as dimension grows, and large-n values are lower bounds on what those families can reach.

**Phase 4: hard work floor (SLSQP, `retention_polish.py`).** The top four passive and top four driven candidates at each point were re-optimized with b ≥ 3 enforced exactly.

| rh | best passive, b = 3 | best driven, b = 3 |
| --- | ---: | ---: |
| 0.5 | 0.5224 (6-state ladder) | 0.5585 (ring 12; ladder 12, cascade 10 and ring 10 give 0.5584–0.5585) |
| 1 | 0.3924 (10-state cascade) | 0.4391 (ring 12) |

Four different driven graphs converge to the same value at rh = 0.5, so the driven optimum there looks well defined.

**Overall at (rh, b) = (0.5, 3) and (1, 3).**
- *Driven.* 0.5585 and 0.4455; the second is a 16-state ring at b ≈ 2.9996.
- *Best passive found in any family.* 0.5235 and 0.413; the second is the 64-bit array.
- *Gaps.* About 7% and 8%.
- *Status.* The gaps are numerically robust to the soft-floor and search-effort issues identified in the audit. They are not proved: no passive upper bound at finite coupling is known, and the passive search space with more than 16 states is poorly explored.

## Next steps suggested by these results

1. *Explain the driven winner.* Reduce it to a few-parameter family, for example a ring counter steered by the input with a fast return arc. Then find out whether its advantage persists, grows or vanishes as the state count grows.
2. *A passive upper bound at finite coupling.* Even a non-sharp bound below 0.5585 at (0.5, 3) would prove that C fails. This is the cleanest route to a rigorous statement.
3. *Question A in larger devices.* Use structured families with few parameters, so that size does not defeat the optimizer.
