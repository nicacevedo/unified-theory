# Activity-limited tracking: a second resource with a different optimal architecture

**Question:** The [thermodynamic tracking bound](Thermodynamic%20tracking%20bound.md) shows that a fast binary memory approaches the best current-target capacity per unit dissipation. Real devices also have limited switching activity. Does the same architecture remain best when activity is the scarce resource? This note gives a counterexample: a device with a quiet state and brief informative excursions can outperform the direct binary memory. The results are conditional model calculations for the symmetric telegraph benchmark and do not rank physical devices or establish a universal optimal architecture.

> **Revision, 28 November 2026 (evening).** The qualitative conclusion below stands: the direct binary memory is not optimal when activity is scarce. The sentinel is **not** the optimal activity-limited architecture, though. The exact joint work–activity region, derived later in the [tracking-bound note](Tracking%20and%20activity%20frontiers.md#a-joint-workactivity-capacity-bound), shows the following.
> - **Activity-only ceiling.** Without a work limit, the best achievable capacity is min(1, 2A/r), not A/r. A prepared mixture of a quiet state and a strongly coupled direct bit approaches it. That bit makes the |Δm| ≈ 2 jumps described below, so it reaches 2A/r rather than A/r.
> - **Joint budgets.** The minimum-work frontier at given capacity and activity is attained by a gated memory, which is a quiet branch mixed with one direct bit. A single irreducible device can only approach it, not attain it. The direct bit is work-optimal only above an explicit activity threshold A_crit(C) ∼ 3r/(2C).
>
> The sentinel calculation is kept as a correct but suboptimal example. It shows that a quiet state makes capacity linear in activity. The constant is A/r, against the attainable 2A/r.

## Setting

The signal is the stationary symmetric telegraph X_t, flipping at rate r/2 in each direction. The device Z_t is a stationary jump process that does not influence X. The task is the current target X_t under MSE, with capacity C = E[m(Z_t)²] where m = E[X_t | Z_t]. The activity A is the device's mean total jump rate. Write J for the stationary flux of each jump and Δm for the change in posterior mean across it.

## Kinetic bound (proved)

    r C ≤ Σ_jumps J·|Δm| ≤ 2A.

*Proof.* X is autonomous and Markov, so E[X_t | everything at t−H] = e^{−rH}X_{t−H}. Hence E[X_t m(Z_{t−H})] = e^{−rH}C, and

    C(1−e^{−rH}) = E[X_t(m(Z_t) − m(Z_{t−H}))] ≤ E|m(Z_t) − m(Z_{t−H})|.

The final expectation is at most the expected sum of |Δm| over jumps in (t−H, t], which is H·ΣJ|Δm|. Divide by H and let H → 0⁺. Finally, |Δm| ≤ 2. ∎

No thermodynamic assumption is used. The bound is a multi-state, posterior-level version of the repository's [binary-readout switching bound](Restricted%20cross-substrate%20work%20comparison.md#stronger-bound-using-stationarity). It is vacuous for diffusive states such as the RC voltage, whose jump activity is unbounded. Activity limits therefore distinguish jump-like from diffusive substrates; dissipation limits do not.

## Two architectures at low activity

**Direct binary memory: capacity at most quadratic in activity.** The memory's flip rate is A_M = γ(1−η²q)/2 ≥ γ(1−q)/2 = rq/2, where q = γ/(γ+r). Hence q ≤ 2A/r, and

    C_M = η²q² < (2A/r)².

The memory keeps flipping at rate at least rq/2 even when its coupling is weak. A slower memory flips less, but it then lags behind the signal.

**Ideal sentinel: capacity linear in activity, attaining the refined bound.** Consider a quiet state 0 and two excursion states ±1. The immediate reset below is a singular ideal limit: it creates a simultaneous signal–device change and is not itself a finite-rate bipartite model covered by the tracking theorem.

- From state 0, the device enters the state equal to the current X at a slow rate κ, and never enters the opposite state.
- An excursion state that is aligned with X stays, or leaves at rate κ_out.
- An excursion state that is misaligned with X, because X has just flipped, leaves immediately.

Excursion states are then always aligned, so m = ±1 there and m = 0 in the quiet state. Every jump has |Δm| = 1.

Take κ_out = 0 for simplicity. The excursion probability is π = κ/(κ + r/2). Each excursion contributes two jumps, so the activity is A = 2κ(1−π) = rκ/(κ + r/2). Therefore

    C_sentinel = π = A/r.

This equals ΣJ|Δm|/r, so the refined kinetic bound is attained. At small A the advantage over the memory is a factor of at least r/(4A), which diverges. To exceed A/r, a device needs jumps with |Δm| close to 2, that is, direct switching between confident opposite states. Such jumps are what the memory makes.

**Price in dissipation.** A passive, detailed-balanced realization is the chain −1 ↔ 0 ↔ +1 with energy E = −a·x·s + e₀·1{s = 0} and symmetric prefactor k. Immediate misaligned exit needs a large gap a − e₀. Each signal flip during an excursion then costs about 2a of work, so b = W/(rθ) ≈ aC. Making the misaligned exit fast compared with r, at entry rates of order A, needs a − e₀ to grow roughly like 2 log(r/A).

For this family, a grid search over (a, e₀, k) gave the following (`python3 04_Experiments/tracking_bound.py` checks the A = 0.01 row):

| activity budget A_max (r = 1) | best quiet-chain C found | C/A_max | its b | memory bound (2A_max)² |
| ---: | ---: | ---: | ---: | ---: |
| 0.1 | 0.0902 | 0.902 | 0.752 | 0.04 |
| 0.01 | 0.00908 | 0.908 | 0.0751 | 4 × 10⁻⁴ |
| 0.001 | 0.000911 | 0.911 | 0.00721 | 4 × 10⁻⁶ |
| 0.0001 | 0.0000941 | 0.941 | 0.000766 | 4 × 10⁻⁸ |

Its tracking efficiency F(C)/b is only about 12%. The fast memory approaches 100% of the dissipation frontier but needs high activity.

## Consequence for design theory

The resource vector (dissipation, activity) has **no single best architecture** in this benchmark:

- **Dissipation-limited:** use fast, saturating binary switching, which has no lag and no dispersion.
- **Activity-limited:** sparse, event-like excursions from a quiet state can provide a linear rather than quadratic dependence of capacity on activity, with modeled work per unit capacity growing logarithmically in 1/A in the stated limit.

*Superseded:* the joint frontier C*(b, A) has since been derived exactly; see the revision note at the top. Its extremal family is a gated direct memory, not the three-state sentinel chain.

Here b/C, the modeled work rate per unit capacity, grows roughly logarithmically as the activity is reduced; the total work rate b itself can tend to zero. This resembles familiar engineering intuitions about event-driven sensing and sparse codes, but the resemblance is only an analogy. No biological or neuromorphic claim follows from this toy model.

## Relationship to prior work and limitations

- Activity, or "frenesy", also bounds current fluctuations through kinetic uncertainty relations, for example [Di Terlizzi and Baiesi (2019)](https://doi.org/10.1088/1751-8121/aaee34) ([arXiv:1809.06410](https://arxiv.org/abs/1809.06410); abstract checked only). Those concern fluctuations of time-integrated currents, not instantaneous estimation capacity. The relation between the two has not been examined, and **no novelty is claimed**.
- The kinetic bound needs an autonomous telegraph and a jump device. The sentinel limit uses infinite rates or energy gaps. The numerical table comes from grid searches, which are not certified optima.
- Activity is counted as device jumps only. Readout events and the switching cost of any controller are excluded.
