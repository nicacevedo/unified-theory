# Theorem register: thermodynamic tracking and retention module

**Purpose.** This register gives one line per result, so that any result can be checked without reading the full notes. Each line states the result, its location, its status and who has checked it.

The model and notation are frozen in the [tracking-bound note](Thermodynamic%20tracking%20bound.md#model-class): an autonomous symmetric telegraph signal at rate r; a finite-state bipartite device with local detailed balance and one bath; b = W_tot/(rθ); A is the total device jump rate.

Created 28 November 2026 (late) during consolidation; it is updated as audits finish.

**Status labels.**
- *Established*: a standard known result, cited.
- *Proved*: a full argument appears in the repository.
- *Proved, audited*: the argument has also been reconstructed or refereed by an agent other than its author.
- *Leading order*: proved only as ε → 0 for each fixed device.
- *Conjecture*, *Refuted* and *Numerical*: as named.

No result is claimed as novel. Several are elementary consequences of known stochastic thermodynamics.

## Current-target tracking

| ID | Result | Where | Status | Checked by |
| --- | --- | --- | --- | --- |
| T1 | W_tot/θ = Q̇/θ ≥ l_Z = rE[m atanh m] ≥ rF(C), so C ≤ F⁻¹(b). Equality only at b = C = 0. The bound is a supremum, approached as γ → ∞ by a direct bit. | [hub](Thermodynamic%20tracking%20bound.md#theorem-current-target) | First step established (Horowitz–Esposito 2014; Barato–Hartich–Seifert 2014); rest proved, audited | Codex referee pass |
| T2 | Exact decomposition b = F(C) + Jensen gap + σ_Z/r. | hub | Proved (identity) | — |
| T3 | Future targets: C_future(u) = e^{−2ru}C, device by device, so the frontier is e^{−2ru}F⁻¹(b). | hub, corollaries | Proved; structure prior art (Becker, Mugler, ten Wolde 2015, SI S1–S2) | Codex referee pass |
| T4 | RC element: E[m atanh m] ≤ 2bq/(1+q) < b. | [restricted comparison](Restricted%20cross-substrate%20work%20comparison.md) | Proved | Codex (author); not separately audited |

## Activity and joint work–activity frontiers

| ID | Result | Where | Status | Checked by |
| --- | --- | --- | --- | --- |
| K1 | Kinetic bound rC ≤ Σ J\|Δm\| ≤ 2A (no thermodynamics). | [frontiers](Tracking%20and%20activity%20frontiers.md) | Proved | — |
| K2 | Joint bound b ≥ inf_v v[atanh(C/v) + atanh(rv/(2A))]. | frontiers | Proved, audited | Codex (author); independent Claude referee (no errors; wording fixed) |
| K3 | Attainment by a prepared gated memory (reducible). Interior points (all small-C points at fixed A) are not attainable by finite-rate irreducible devices, only approached by rare-gate families with mixing time Ω(1/δ); whether every near-frontier irreducible device mixes slowly is open. The gated frontier is the time-sharing convexification of the direct-bit frontier. | frontiers | Proved, audited | as K2 |
| K4 | Activity-only ceiling sup C = min(1, 2A/r); not attained at finite work. | frontiers | Proved, audited | as K2 |
| K5 | The direct bit is work-optimal iff A ≥ A_crit(C) ∼ 3r/(2C). | frontiers | Proved, audited | as K2 |
| K6 | Classification: b ≥ v[atanh v + atanh(rv/(2A))], attained by one direct bit. | frontiers | Proved, audited | as K2 |
| K7 | One-time decision equivalence: any finite posterior law is realized by prepared passive two-state branches at no more work and the same activity. | frontiers | Proved, audited | as K2 |
| K8 | Extensions to asymmetric and general finite Markov signals, convex finite-action benchmark, rate caps, state-count compressions, closed-form d-state frontier. | frontiers | Proved by the author; not audited | Codex (author) |
| K9 | Sentinel: C = A/r (singular ideal limit); superseded as an optimum by K4. | [activity note](Activity-limited%20tracking.md) | Proved; suboptimal | — |

## Retention (past targets)

| ID | Result | Where | Status | Checked by |
| --- | --- | --- | --- | --- |
| R1 | Passive devices, weak coupling: lim C_h/b ≤ G(rh), attained by a single mode at γ*(h). | [weak coupling](Weak-coupling%20retention.md) | Leading order, audited. **Single-bit case is prior art** (Mancini, Marsili, Walczak 2015, γ ≥ r branch) | Codex (leading coefficients) |
| R2 | Driven devices with an equilibrium base, weak coupling: same bound for total work. Driven cost = passive cost + cycle cost + baseline cost. | weak coupling | Leading order, audited after correction; pointwise, uniformity open | Claude (author); Codex audit found and fixed an error in the dissipation step |
| R3 | Strong conjecture C_h ≤ G(rh)F⁻¹(b). | [conjecture](Nonlinear%20retention%20conjecture.md) | Refuted (analytic clipping argument) | Codex and Claude |
| R4 | Question B: C_h ≤ F⁻¹(b). | conjecture | Conjecture; proved for the single bit and the RC element | — |
| R5 | Question A: J_h/4 ≤ G(rh)·b. | conjecture | Conjecture; proved at h = 0, b = 0, weak coupling, and for every two-state device with equal relaxation rates (Codex proof, checked by Claude). Unequal-rate two-state devices (29 Nov): exact scalar reduction (Codex, numerically checked by Claude); proved on the label-invariant half (p−½)(e₊−e₋) ≥ 0 (Claude, audited by Codex, p = ½ gap fixed) and on a weak-coupling region of the other half (Codex, checked by Claude); remainder open. Targeted cluster search (820 configurations, ≤ 12 states, rh ≤ 4, b ≤ 3): no violation; top ratios rechecked at 50 digits (max 0.99686752) | Codex referee of the search and of the driven values
| R6 | Question C: passive optimality at finite coupling. | conjecture; [falsification search](../04_Experiments/Retention%20falsification%20search.md) | Open; not implied by A. **Numerical evidence against C at fixed state count** (29 Nov): at (rh, b) = (0.5, 3) and (1, 3), driven 10–16-state devices reach R = 0.5585 and 0.4455 under a hard work floor. The best passive devices found, including general graphs with up to 16 states, homogeneous and two-population bit arrays and 65-state lumped arrays, stay at or below 0.5235 and 0.413. The supremum over passive devices of every size is unknown | Codex reproduced the driven values independently; ranking is not a proof |
| R7 | m_h′(0⁺) = rm₀, hence C_h′(0⁺) = 2rC₀. | conjecture | Proved | Codex (derived), Claude (written proof, finite-difference check) |

## Multi-horizon capability

| ID | Result | Where | Status | Checked by |
| --- | --- | --- | --- | --- |
| M1 | At weak coupling, the capability operator per unit work is a convex combination of single-mode rank-one operators. Prepared mixtures and products of bits attain every combination. | [multi-horizon](Multi-horizon%20capability.md) | Leading order; elementary from R1. Driven devices: inequality only | Claude (author); Codex audit (corrections applied) |
| M2 | Linear multi-horizon objectives are optimized by one compromise mode. Simultaneous requirements can need up to n modes, with work savings up to ≈1.515 for horizons (0, 3/r) (refined). | multi-horizon | M1 consequence proved; ratios numerical | Codex (independent recomputation) |
| M3 | Finite coupling: fast plus slow bits beat the best single direct bit by 1.5–2.3× for one requirement family. (C₀ ≥ 0.8, C₃ ≥ 0.05) is unreachable by any single bit, but two bits reach it at finite work. | multi-horizon | Separation proved, audited; ratios numerical | Codex |

## Rules for this register

- An entry is not upgraded to "audited" by its own author.
- If an assumption changes in a module, every entry that depends on it is downgraded until rechecked.
- Numerical results are labelled *Numerical* and never count as proofs.
