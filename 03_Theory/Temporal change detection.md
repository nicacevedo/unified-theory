# Temporal change detection: a comparison task that linear response cannot see

**Question.** The current-target and retention results all concern *linear* targets: X_t, X_{t−h} or linear combinations of them. Their extremal mechanisms are weakly coupled single relaxation modes, or convex combinations of them. Is that a general feature of temporal computation, or an artefact of linear targets? This note tests the simplest nonlinear temporal computation, deciding whether the signal is the same now as it was h ago:

    Y = X_t · X_{t−h}   (+1: an even number of flips in (t−h, t]; −1: odd).

**Why it matters.** It is the elementary *comparison* behind adaptation and change detection. It is also a degree-2 term in reservoir-computing capacity ([Dambre et al. 2012](../01_Literature/Dambre%20et%20al%202012.md)). It answers [Track II question 4](../05_Research_Journal/Theoretical%20synthesis.md#next-track-ii-questions) and the limitation stated in the [multi-horizon module](Multi-horizon%20capability.md#limitations-and-open-questions), which does not cover binary decisions about X_t·X_{t−h}.

**Status (29 November 2026).** The statements below are labelled individually as proved, leading order, numerical or open.
- *Codex.* Derived the theory in §§1–4, proved the fixed-generator sparse-excursion formula and computed the two-state sparse values.
- *Claude.* Checked those results numerically, extended the two-bit formula to all couplings, and ran the cluster search in the [experiment note](../04_Experiments/Change%20detection%20search.md).
- *Audit.* Codex independently audited the search (see that note) and Claude's all-coupling two-bit formula (verdict: correct).
- *Uniform bound.* The bound of §4a was proved by Codex and checked by Claude.
- *Novelty.* No claim is made. The weak-coupling statement is an instance of standard second-order response (compare [Basu et al. 2015](../01_Literature/Basu%20et%20al%202015.md)). Targeted literature searches found no source stating the work-budget results. **Correction (29 November, late): the bound of §4a is a corollary of [Bo, Del Giudice and Celani (2015)](../01_Literature/Bo%20et%20al%202015.md), Eq. 6** (see the end of the prior-work section); the path-reversal proof below is an independent proof of a known inequality.

## Setting

The model, units and accounting are the frozen specification of the [tracking-bound note](Thermodynamic%20tracking%20bound.md#model-class), with r = θ = 1. The signal is a symmetric telegraph; the device is a finite bipartite device, passive or driven; b is the total stationary entropy production rate. Fix h > 0 and let ρ = E[Y] = e^{−h}.

- **Capacity.** D_h = Var(E[Y | Z_t])/(1−ρ²) ∈ [0, 1], the normalized MMSE explained variance for Y.
- **Pure synergy.** P(Y = y | X_t) and P(Y = y | X_{t−h}) do not depend on the conditioning value. A device therefore cannot learn Y from either endpoint alone.
- **Ideal benchmarks.** Y is a function of the input path, so an observer of the whole path has D_h = 1. An observer of only the current sign and the time τ since the last flip has E[Y | τ] = 1 for τ ≥ h and −e^{−(h−τ)} for τ < h. This gives

      D_τ(h) = (4/3)(e^{−h/2} − e^{−2h}) / (1 − e^{−2h}) = 0.867, 0.727, 0.475, 0.180  at h = 0.5, 1, 2, 4.

  (Elementary: τ ~ Exp(1/2), and flips before the last one are independent. τ is not a sufficient statistic, since D_τ < 1. The Codex audit derived the same formula independently. Both are infinite-resource references, not bounds on finite devices.)

## 1. Symmetric memories are blind to change (proved)

**Lemma (Codex; checked by Claude).** Suppose the stationary joint path law is invariant under (X, Z) → (−X, σZ) for an involution σ of the device states. Then E[Y | Z = z] = E[Y | Z = σz].
- *Consequence.* The symmetric direct bit, which is the extremal device for tracking the current value (theorem T1), has D_h = 0 at **every** work.
- *Two-state devices.* An asymmetric two-state device has D_h > 0 exactly when its stationary correlation E[XZ] and the x-dependence of its total relaxation rate are both nonzero. Codex gives an exact closed form. Every two-state device is passive, so the passive and driven two-state classes coincide.
- *Check.* Claude compared the closed form with an independent generator computation on random devices; they agree to 10⁻¹⁵.

## 2. Weak coupling gives zero capacity per unit work (leading order)

**Proposition (Codex; checked by Claude).** Take any fixed finite device whose rates are analytic in a coupling ε, with an irreducible x-independent generator at ε = 0 (passive or driven). Then E[Y | Z] − ρ = O(ε²), and so D_h = O(ε⁴).

*Reason.* The first-order response of the device law is a linear functional of the input history. Its covariance with the flip-invariant Y vanishes, because odd moments of the symmetric telegraph are zero.

- *Passive families.* Whenever b ≥ cε² for some c > 0, for example under nonconstant first-order energy coupling, D_h/b → 0.
- *Driven families.* If the driven base dissipates, b → b₀ > 0 and again D_h/b → 0.
- *Caveat.* b = Θ(ε²) is not automatic. For example, x-dependent barriers with x-independent energies give b = D = 0.

**Contrast.** For the linear targets X_{t−h}, weak coupling is where capacity per unit work is *largest* (factor G(rh), [R1](Theorem%20register.md#retention-past-targets)). For the comparison target, linear response is blind. Every device in the linear-response regime is asymptotically useless per unit work. This mirrors the Volterra-series fact that even functionals of a symmetric input need even-order kernels.

**Two-bit comparator, exact at all couplings (Codex leading order; Claude exact extension, audited by Codex: correct).** Consider two direct bits on the same input, with rates γ_i and couplings η_i, and with a decoder that reads the sign product s₁s₂. Conditional on the input history the bits are exactly independent, with E[s_i | history] = η_iF_i, where F_i = γ_i∫₀^∞e^{−γ_i u}X_{t−u}du. Hence

    D_h = η₁²η₂² H₁₂² / [(1−ρ²)(1 − η₁²η₂² c₁₂²)],   b = Σ_i q_i η_i atanh η_i,

where c₁₂ = E[F₁F₂] = γ₁γ₂(γ₁+γ₂+2)/[(γ₁+γ₂)(γ₁+1)(γ₂+1)] and H₁₂ = Cov(Y, F₁F₂).
- *The integral H₁₂.* It is a double integral of four-point telegraph correlations. The region where both filter lags exceed h contributes zero.
- *Small coupling.* D_h/b² stays bounded, so D_h/b → 0.
- *Check.* At γ = (1, 3) and h = 1, D/ε⁴ → 0.078040, which matches Codex. The all-coupling formula matches 8-state generator computations at η up to 0.99 to quadrature precision (about 10⁻⁹).

## 3. Sparse strong excursions give a positive slope (proved for fixed generators; values numerical)

**Theorem (Codex; fixed-generator assumptions).** Let a finite device have a ground state 0. Entry rates from 0 are εA_{xz}, and all other rates are fixed, with finite mean excursion lifetime. As ε → 0,

    D_h/b → [Σ_{z≠0} v_z²/t_z] / [(1−ρ²) w],

where:
- t_z is the expected time an excursion spends in z;
- v_z is the expected time-integral of 1{Z = z}(Y − ρ) over an excursion;
- w is the work per excursion, allocated from the long-run entropy production.

So a strongly coupled device that operates only rarely has a *finite* ratio of information to work. It does not have the vanishing ratio of a weakly coupled device.

**Two-state values.** κ₂(h) is the low-work slope of two-state devices.

| h | κ₂(h): Codex, sparse variational problem | Claude, cluster search over all two-state rates |
| --- | ---: | ---: |
| 0.5 | 0.09041 | 0.0904 |
| 1 | 0.10533 | 0.1053 |
| 2 | 0.07287 | 0.0729 |
| 4 | 0.01590 | 0.0159 |

These are independent computations, but neither is a certified global maximum. Over two-state devices, sup D/b is approached as b → 0, at a rate boundary.

**Mechanism at h = 1 (Codex).**
- The device sits in its ground state.
- During a minus interval it enters the rare state at a small rate and leaves at a moderate rate.
- A flip to plus ejects it almost immediately.
- Occupancy of the rare state therefore signals "no recent flip": E[Y | rare] → 0.628, against ρ = 0.368.

## 4. Mixtures and the shape of the frontier (proved)

With prepared mixtures (a visible branch label), both b and Var(E[Y|Z]) are branch averages. The achievable region is then the convex hull of single-device points together with the idle point (0, 0).
- Let κ* = sup D_h/b. If a finite-work device attains it at b*, the frontier is exactly κ*·b on [0, b*], realized by time-sharing that device with idle.
- *Status.* κ* is finite (§4a). Its attainment is open.

## 4a. A uniform arrow-of-time bound (proved; corollary of Bo et al. 2015)

**Theorem (Codex, 29 November; checked by Claude).** For every h > 0 and every device in the frozen class, passive or driven, of any size and with any rates,

    I(Y; Z_t) ≤ h·σ,    D_h ≤ [2h/(1 − e^{−2h})]·b,

where σ = r·b is the total stationary entropy production rate (natural logarithms, r = 1). In physical units the first inequality reads I(X_tX_{t−h}; Z_t) ≤ h·Ẇ_tot/(k_BT): it is independent of the signal rate. Consequently κ*(h) = sup D_h/b is finite, with κ*(h) ≤ 2h/(1−e^{−2h}). This gives 1.58, 2.31, 4.07 and 8.0 at h = 0.5, 1, 2, 4.

*Proof.*
1. **Path reversal.** Let P be the stationary law of the joint path (X_s, Z_s) on a window of length h, and let Q be the law of the time-reversed path. For a stationary jump process with reciprocal support, KL(P‖Q) = h·σ, where σ is the total (Schnakenberg) entropy production rate. This is the standard path-likelihood identity for stationary Markov jump processes. [Roldán and Parrondo (2012)](../01_Literature/Roldan%20and%20Parrondo%202010-2012.md), Eqs. 8 and 13–15, give it per step for a fully observed chain; the finite-window continuous-time form follows directly. The concept of dissipation as forward/backward relative entropy is from [Kawai, Parrondo and Van den Broeck (2007)](../01_Literature/Kawai%20et%20al%202007.md), for Hamiltonian systems. At stationarity σ equals the medium entropy flow, to which signal flips contribute nothing (their rates are ½ both ways). So σ = b, the work rate of the frozen specification. The Codex audit checked this numerically: device edges 0.340 plus signal edges 0.373 give a joint Schnakenberg sum of 0.7125, equal to b.
2. **Mapping.** Apply φ(path) = (X_endX_start, Z_end). Under P its law is the law of (Y, Z_t). Under Q it is the P-law of (X_{t−h}X_t, Z_{t−h}).
3. **Decorrelation.** X is autonomous, so given (X_{t−h}, Z_{t−h}) the future telegraph increments are independent of Z_{t−h}. Hence E[X_{t−h}X_t | X_{t−h}, Z_{t−h}] = ρ, and the Q-image of φ is exactly the product P_Y ⊗ P_Z.
4. **Data processing and Pinsker.** Data processing gives I(Y; Z_t) = KL(φ_*P ‖ φ_*Q) ≤ KL(P‖Q) = hσ. Binary Pinsker gives Var(E[Y|Z]) ≤ 2I. ∎

**Interpretation.** In this stationary model, any nonzero information about whether the signal changed forces σ > 0: the joint process must break time-reversal symmetry over the window. Under reversal the readout moves to the start of the window, where it cannot know the comparison. The same argument fails for the linear past target X_{t−h}: its reversed image (X_t, Z_{t−h}) is not independent.

**Generalization to all change statistics (Claude, 29 November; audited by Codex: correct with fixes, which are applied).** Let Y = F(T) be any measurable function of the point configuration T of flip times of X in the window. Examples are the flip count N (event counting, or estimating the rate), its parity (the case above), the age of the last flip (with the convention that it equals h when N = 0), or whether any flip occurred. F need not be reflection-invariant. Then

    I(Y; Z_t) ≤ h·σ   for every finite device.

*Proof.* Under path reversal a flip at u maps to h − u. So Y maps to F(RT), where RT is the reflected configuration. In general F(RT) ≠ F(T) pathwise; for example, the ages of the first and last flips exchange. F(RT) is a function of the input flips after t−h only. For the autonomous symmetric telegraph, the flips after t−h form a rate-½ Poisson process whatever the current value. They are therefore independent of (X_{t−h}, Z_{t−h}). This step uses the symmetry of the flip rates; for an asymmetric telegraph the flip times depend on the current value and the argument needs modification. The Q-image of (Y, Z_t) is therefore a product. Its marginals are P_Y and P_Z. The first holds because reflection preserves the Poisson law of the flip configuration, so F(RT) has the law of F(T); the second holds by stationarity. Data processing then applies exactly as before. ∎

- *Variance form.* For a bounded real statistic with range of width Δ, Pinsker gives Var(E[Y|Z_t]) ≤ (Δ²/2)·hσ.
- *What the class excludes.* The input values themselves (X_t, X_{t−h} and their linear combinations) are not functions of flip times alone. This decorrelation argument does not generally apply to them: the reversed image of X_{t−h} is X_t, which keeps e^{−h} times the correlation with Z_{t−h}. Information about *changes* in a window of length h is at most h·σ nats for every device; equivalently, it requires an entropy production rate of at least I/h. In physical units σ is the total accounted work rate over k_BT, not the cost of a complete implementation. Value targets need other arguments: the tracking theorem for the present, and the corollary below or the open problem A for the past.

**Immediate corollary (audited by Codex: correct).** The same map with φ = (X_start, Z_end) gives KL(P(X_{t−h}, Z_t) ‖ P(X_t, Z_{t−h})) ≤ hσ. Work bounds the asymmetry between retaining the past and predicting the future. This is a relative entropy between two ordered joint laws, not a mutual information. It needs neither symmetric flip rates nor any independence.

**Checks and tightness.**
- *Numerical check.* The inequality holds for all 248 stored optimized devices (Claude). For the flip count, I(N∧3; Z_t) ≤ hσ held in nine exact computations on random passive and driven devices at h = 0.5, 1 and 2 (Codex).
- *Tightness (numerical).* Against the best devices found the bound is loose. The best I/(hσ) is 0.12, 0.067, 0.028 and 0.008 at h = 0.5, 1, 2, 4. The bound on D/b exceeds the best D/b found by factors of about 12.5, 18, 39 and 127. These ratios compare with search results, so they do not prove that the bound is non-sharp over all devices.
- *The sharp constant is open.* The bound grows with h, while the best values found fall over the h studied. As h → 0 the bound tends to 1. It is much larger than the two-state values found by numerical optimization at small h (Claude, 24 Nelder–Mead starts): 0.032 at h = 0.1 and 0.018 at h = 0.05.

## 5. Numerical frontier (cluster search; details in the [experiment note](../04_Experiments/Change%20detection%20search.md))

1114 optimizations covered two-state devices, complete graphs, rings, ladders and sensor–memory cascades with 3–8 states (passive and driven), and symmetric bit arrays and two-population fast+slow arrays lumped exactly up to 81 states. The search used h ∈ {0.5, 1, 2, 4} and b ∈ [0.01, 10].

| h | best D/b found (κ estimate) | two-state κ₂ | best D at b = 0.01: general / symmetric arrays | best D at b = 10 (architecture) | timer benchmark D_τ |
| --- | ---: | ---: | --- | --- | ---: |
| 0.5 | 0.127 | 0.090 | 0.0012 / 0.000007 | 0.545 (8-state driven ring) | 0.867 |
| 1 | 0.128 | 0.105 | 0.0012 / 0.000011 | 0.466 (81-state fast+slow array) | 0.727 |
| 2 | 0.104 | 0.073 | 0.0010 / 0.000011 | 0.312 (81-state fast+slow array) | 0.475 |
| 4 | 0.063 | 0.016 | 0.0006 / 0.000006 | 0.134 (81-state fast+slow array) | 0.180 |

**Regimes and comparisons.**
1. *Low work.* The frontier is nearly linear, D ≈ κ·b, from b ≈ 10⁻⁴ to b ≈ 1. It is realized by rare-excursion devices or by moderate-work persistence detectors run continuously. Symmetric weakly coupled designs fall short by factors of about 100–170 at b = 0.01.
2. *Moderate work.* At h = 1, the best device (6-state passive ladder, b ≈ 0.71, D/b = 0.1280) is a **persistence detector**. It is approximately, not exactly, sign-symmetric.
   - *Committed states.* m₀ ≈ ±0.845 and E[Y|z] = 0.722. A committed state is stable while the input agrees. After a flip one exit rate jumps to about 5·10⁴, which resets it at once.
   - *Other states.* Two central states have m₀ ≈ 0 and E[Y|z] = −0.07 and 0.22; two more have m₀ ≈ ±0.29 and E[Y|z] = 0.32. Commitment rebuilds through these states while the input persists.
   - *Interpretation.* The device qualitatively resembles a flip-reset timer (Codex audit). It is not a literal timer.
3. *One graded timescale versus two.* Arrays of identical symmetric bits are the family that [approaches the RC element](Restricted%20cross-substrate%20work%20comparison.md#an-array-of-binary-memories-approaches-the-rc-observation) in the weak-per-bit limit. A 32-bit array reaches D = 0.40, 0.36, 0.23 and 0.085 at b = 10 for h = 0.5, 1, 2, 4. Two populations of 8 bits each with different rates reach 0.53, 0.47, 0.31 and 0.13. So one graded timescale loses to two by a factor of 1.3–1.6. This is the change-detection analogue of the multi-horizon finding that simultaneous demands need several timescales. *Caveat.* The optimized arrays need not lie in the weak-per-bit regime, so this is not a statement about the RC element itself.
4. *High work.* Capacity grows with state count. Two-state devices saturate at D ≈ 0.05.
   - *With up to 8 states and lumped arrays (phase 1).* Graded fast+slow comparators are best at h ≥ 1, and an 8-state driven ring at h = 0.5.
   - **Correction (29 Nov, late).** The driven-over-passive rankings in this and the next bullets were an artefact of the passive parameterization. Passive devices match them; see [passive versus driven](Passive%20versus%20driven%20separation.md). The text is kept as the record of the search.
   - *With 10–12 states (phase 2, audited).* At b ≤ 10 and h ≤ 1, a **driven 12-state ladder acting as a fuel-driven timer** is best: D = 0.592 and 0.506. It beats the best passive graph of the same size (0.453, 0.447) and the 289-state passive array (0.542, 0.484). It uses an activity of 25 and 14, against about 17 000 for the array.
   - *Mechanism.* Two settled states predict "no change". A flip launches a directed multistep run through "recent-change" states.
   - *Where arrays win.* At h ≥ 2, or at b = 30, the large passive arrays are best.
   - *κ saturates.* The low-work slope reaches 0.129, 0.129, 0.105 and 0.065 with 7–12 states, against 0.127, 0.128, 0.104 and 0.063 with 8.

## 6. Open problems

- **Sharp κ*(h).** Finiteness is proved (§4a), but the bound exceeds the best devices found by factors of about 12.5 (h = 0.5) to 127 (h = 4). The numerical κ levels off at 0.127–0.128 (h ≤ 1) for 3–8 states. A bound that also captures the decay of past information is needed.
- **Exact κ₂(h).** Codex's sparse formula is a rigorous lower bound. It is not proved that the sparse family is optimal among two-state devices.
- **Growth with size at high work.** It is unknown whether the gap to the timer benchmark closes, and at what state count and work. Best values found grow from 8 to 12 states and to 289-state arrays: at h = 0.5, D is 0.545, then 0.592 at b ≤ 10, and 0.697 at b ≤ 30.
- **Driven versus passive (as question C).** A finite-coupling passive upper bound for change detection is needed before the numerical driven advantage can be stated as a theorem. *Superseded (29 Nov, late):* the numerical advantage was an artefact. The certified passive and driven values agree within 0.25% at n = 4, 6, 8; see [passive versus driven](Passive%20versus%20driven%20separation.md). Whether the two classes have equal frontiers is open.
- **Activity (numerical, [phase 3](../04_Experiments/Change%20detection%20search.md#phase-3-joint-workactivity-budgets-405-runs)).**
  - *Low work is activity-cheap.* At b ≤ 1, capping activity at one jump per correlation time costs at most about 20%.
  - *High work is not, and the ranking changes.* The graded fast+slow arrays that win without a cap use thousands of jumps per correlation time. Under A ≤ 100, compact 8-state graphs win, and driven ones are 0.4–11% better than passive ones.
  - *Open.* A joint work–activity theory, such as an activity analogue of §4a, is open.

## What this adds to the unified theory

- **Linear response is task-specific, not universal.** For linear targets the efficient mechanisms are weak and continuous; the convex hull of single relaxation modes generates the frontier. For a flip-invariant comparison target, weak coupling has zero efficiency. The extreme points of the frontier are *strongly coupled, nonlinear* devices: sparse excursions, persistence detectors and graded comparators. The frontier near zero work is still a convexification (time-sharing with idle, §4). But its generators are not single modes, so the weak-coupling operator theory of the [multi-horizon module](Multi-horizon%20capability.md) cannot produce it. This answers synthesis question 4 for this task: convexification survives, but its elementary mechanisms change with the task.
- **Task-dependent suitability reverses.** The symmetric binary memory is optimal for tracking the present (T1) and useless for change detection (D = 0 at all work). Asymmetric or graded states are required. This is a clean instance of principle 4 in the [synthesis](../05_Research_Journal/Theoretical%20synthesis.md).
- **Comparison needs timing.** The time since the last flip captures much of the ideal information: D_τ = 0.73 at h = 1. It is not sufficient, because earlier flips in the window also matter and the full path gives D = 1. The best moderate-work devices behave qualitatively like flip-reset timers. This connects change detection to clocks. At high work and fixed state count, driven devices that act as fuelled timers beat passive ones by 10–40% in the search. At h ≤ 1 they also beat 289-state passive arrays while using about 700–1200 times less activity. This is numerical evidence, not a separation: the passive supremum over all sizes is unknown.
  - *Correction (29 Nov, late).* The "driven devices that act as fuelled timers beat passive ones" sentence is withdrawn. Passive staircase timers on tree supports do as well, with the input flip paying the work, so comparison needs *event-triggered* timing, not fuel ([passive versus driven](Passive%20versus%20driven%20separation.md)).

## Relationship to prior work

- *Response theory.* [Basu, Krüger, Lazarescu and Maes (2015)](../01_Literature/Basu%20et%20al%202015.md) give the second-order response expansion around equilibrium. The O(ε⁴) statement here is a direct consequence of that kind of expansion plus input symmetry.
- *Reservoir computing.* [Dambre et al. (2012)](../01_Literature/Dambre%20et%20al%202012.md) and [Inubushi and Yoshimura (2017)](../01_Literature/Inubushi%20and%20Yoshimura%202017.md) describe the trade-off between linear memory and nonlinear capacity qualitatively, without energy accounting.
- *Sensory adaptation.* [Sartori et al. (2014)](../01_Literature/Sartori%20et%20al%202014.md) and [Lan et al. (2012)](../01_Literature/Lan%20et%20al%202012.md) study fast-activity/slow-memory comparators under step stimuli. Sartori et al. bound work by measured information; Lan et al. give an energy–speed–accuracy trade-off.
- *Logic gates.* [Wolpert and Kolchinsky (2020)](../01_Literature/Wolpert%20and%20Kolchinsky%202020.md) give clocked-gate costs for logic circuits, including XOR.

- *Arrow-of-time bounds (for §4a).*
  - [Roldán and Parrondo (2012)](../01_Literature/Roldan%20and%20Parrondo%202010-2012.md): coarse-grained KL lower bounds on dissipation.
  - [Roldán et al. (2015)](../01_Literature/Roldan%20et%20al%202015.md): decision times for telling time's arrow apart, with no sensor or mutual information.
  - [Ohga, Ito and Kolchinsky (2023)](../01_Literature/Ohga%20et%20al%202023.md), full text read. Eq. 3 bounds a normalized short-lag asymmetry of two-time cross-correlations by the cycle affinity; the finite-lag version is conjectural (their Appendix C).
    - Their result contains no mutual-information bound, and §4a does not follow from it.
    - The two results are related in spirit, since both make time-asymmetric statistics cost dissipation, but they are logically independent.
    - Their quantities are two-point, whereas the change target requires three-point correlations such as ⟨Z_tX_tX_{t−h}⟩.

**Correction (29 November 2026, late; after an external review and a full reading of Bo et al.).** The earlier text here said that the step in §4a was not found in the sources read. That was wrong: the inequality is a short corollary of [Bo, Del Giudice and Celani (2015)](../01_Literature/Bo%20et%20al%202015.md), Eq. 6.
- *Their result.* For a Markov sensory process without feedback, from any initial law (including the joint stationary one), ⟨S_n⟩ − ⟨S^Y_n⟩ ≥ I(x_n; y_0…y_{n−1} | y_n). The paper asserts, but does not prove, the continuous-time extension. Sampling the window at spacing h/2^m and letting m → ∞ gives I(X_{[t−h,t)}; Z_t | X_t) ≤ h(σ − σ_X); the limit argument is recorded in the literature note (literature agent; not separately audited). σ_X = 0 for any stationary two-state input.
- *The corollary.* For the symmetric telegraph every flip statistic F is independent of X_t, because X_{t−h} is uniform and independent of the flip configuration. So I(F; Z_t) ≤ I(F; X_t) + I(F; Z_t | X_t) = I(F; Z_t | X_t) ≤ I(X_{[t−h,t)}; Z_t | X_t) ≤ hσ.
- *Which route is broader.* Bo's route gives the stronger conditional bound I(F; Z_t | X_t) ≤ hσ, and for an asymmetric telegraph it gives I(F; Z_t) ≤ I(F; X_t) + hσ, where the path-reversal route of this note fails. The retention–prediction corollary KL(P(X_{t−h}, Z_t) ‖ P(X_t, Z_{t−h})) ≤ hσ is not in Bo et al.; it follows from standard coarse-graining of the path KL (Kawai et al. 2007; Roldán and Parrondo 2012).
- *Estimation form.* D_h ≤ [2h/(1−e^{−2h})]·b is the same bound as D ≤ hσ/(2p(1−p)) with p = P(Y = −1) = (1−e^{−h})/2 (here r = 1).
- *Status.* No novelty is claimed for the inequality. What this note adds is its use for change statistics and the comparison with the numerical frontier.
- *Terminology.* "Change detection" here means the endpoint comparison (temporal parity) Y = X_tX_{t−h}. It does not distinguish zero flips from two. Event detection 1{N > 0} and counting N are different targets; the flip-statistic form of the bound covers them.
