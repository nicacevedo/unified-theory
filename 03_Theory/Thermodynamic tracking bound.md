# A substrate-independent work bound for tracking a binary signal

**Question:** The RC and binary-memory comparisons produced many conditional orderings: affine and nonlinear decoders, fixed and optimized response rates, and reversals as work increases. Is there a single physical constraint that contains these orderings and explains which properties of a mechanism decide them?

This note derives such a constraint for the current binary target. Extensions live in separate modules (see the module map below). It is a conditional result within a declared model class, not a ranking of complete devices. Its first step is established stochastic thermodynamics; see [prior work](#relationship-to-prior-work).

*Revision note, 28 November 2026.* An independent read-only referee pass by Codex led to these corrections:

- equality only at b = C = 0;
- the diffusion citation;
- the future-target frontier;
- the accounting-boundary wording.

The later linear-response proposition has also received an independent read-only audit. That audit confirmed its leading coefficients and identified the remainder and zero-horizon qualifications stated below; it did not establish the all-coupling conjecture.

**Module map (consolidated 28 November 2026, late).** This note was split so that each file has one scope and one evidence status. The model class, notation and accounting boundary below are frozen and shared by all modules.

| Module | Contents | Status |
| --- | --- | --- |
| this note | model class, current-target theorem, corollaries, work decomposition, analog-versus-binary regimes | theorem proved; author-side check by a second AI agent (not human peer review) |
| [Tracking and activity frontiers](Tracking%20and%20activity%20frontiers.md) | kinetic and joint work–activity bounds, gated-memory attainment, one-time decision equivalence, finite-action convex benchmark, rate caps | derived by Codex; audit recorded in the [theorem register](Theorem%20register.md) |
| [Weak-coupling retention](Weak-coupling%20retention.md) | past targets at weak coupling: passive proposition and driven extension | leading order; see register |
| [Nonlinear retention conjecture](Nonlinear%20retention%20conjecture.md) | all-coupling conjectures, proved special cases, numerical evidence, failed proof routes | open |
| [Multi-horizon capability](Multi-horizon%20capability.md) | several horizons at once: convex-hull structure at weak coupling, when combined timescales beat one | leading order plus numerical |
| [Temporal change detection](Temporal%20change%20detection.md) | comparison target X_tX_{t−h}: blind at weak coupling, sparse-excursion and persistence designs, uniform arrow-of-time bound I ≤ hσ (added 29 November 2026) | symmetry, weak-coupling order and uniform bound proved and audited; frontier numerical |
| [Theorem register](Theorem%20register.md) | one line per result: statement, assumptions, status, who checked it | maintained |

## Model class

Fix a signal rate r > 0 and a bath temperature, with θ = k_B T > 0.

- **Signal.** X_t ∈ {−1,+1} is a stationary symmetric telegraph process. It flips at rate r/2 in each direction, so E[X_tX_{t−s}] = exp(−r|s|). The device does not influence X.
- **Device.** Z_t takes values in a finite set. The pair (X,Z) is a stationary, time-homogeneous Markov jump process that is **bipartite**: X and Z never change in the same jump. While X = x, Z jumps z → z' at a finite rate k_x(z→z'). Whenever a forward rate is positive, its reverse rate is positive too.
- **Thermodynamics.** Every Z jump obeys local detailed balance with one bath at temperature T. It uses an energy E(z,x) and a declared extra work w_x(z→z') = −w_x(z'→z):

      log[k_x(z→z')/k_x(z'→z)] = [w_x(z→z') − E(z',x) + E(z,x)]/θ.

  When X flips x → −x with the device in state z, an external agent supplies the signal work E(z,−x) − E(z,x).
  - *Passive* (purely energy-coupled) devices have w ≡ 0.
  - Extra channels cover externally driven or fuelled transitions, such as those in the one-way sensor–memory model.
- **Task.** Estimate the current X_t from the current Z_t, using an unrestricted decoder and squared-error loss. Write m(z) = E[X_t | Z_t = z] for p(z) > 0. The normalized capacity is C = E[m(Z_t)²] (one minus the normalized MMSE), as in the [binary-estimation note](Binary%20estimation%20and%20mutual%20information.md).

Let Q̇ be the stationary mean heat flow from Z jumps into the bath, and W_tot the mean total work rate (signal work plus extra channels). Define

    F(v) = √v · atanh(√v) = Σ_{n≥0} v^{n+1}/(2n+1),   0 ≤ v < 1,

which is strictly increasing and strictly convex. Write b = W_tot/(rθ). This is the work supplied per signal correlation time 1/r, in units of k_BT.

## Theorem (current target)

Under the stated assumptions,

    W_tot/θ = Q̇/θ ≥ l_Z = r E[m atanh m] ≥ r F(C),

so C ≤ F⁻¹(b). Here l_Z, the **learning rate**, is the rate at which the device's own jumps increase I(X_t;Z_t). Logarithms are natural.

1. If C > 0, the first inequality is strict. For b > 0 the bound is never attained. Equality holds only in the trivial case b = C = 0.
2. The second inequality is an equality if and only if |m(Z_t)| is almost surely constant. Then the state acts as a binary symmetric channel for X_t.
3. The bound is sharp over the class: sup C at fixed b > 0 equals F⁻¹(b). A two-state memory approaches it as its response rate grows.

### Proof

*Energy balance.* At stationarity the mean energy is constant. Work supplied at X flips and through the extra Z channels must therefore leave as heat from Z jumps: W_tot = Q̇.

*Subsystem second law.* Let J = p(x,z)k_x(z→z') be the stationary flux of a Z jump at fixed x. The log-sum inequality gives

    σ_Z = Σ J log{p(x,z)k_x(z→z') / [p(x,z')k_x(z'→z)]} ≥ 0.

- By local detailed balance, the rate-ratio part equals Q̇/θ.
- The probability part is the change in joint Shannon entropy caused by Z jumps. Z jumps leave the X marginal fixed, and the Z marginal is stationary, so this change equals −İ^Z.

Hence σ_Z = Q̇/θ − İ^Z ≥ 0, where l_Z := İ^Z is the information flow due to Z jumps. This is the bipartite second law of [Horowitz and Esposito (2014), Eq. 11](https://doi.org/10.1103/PhysRevX.4.031015). It also appears as l_y ≤ σ_y in [Barato, Hartich and Seifert (2014), Eq. 7](https://doi.org/10.1088/1367-2630/16/10/103024).

*Learning-rate identity.* At stationarity İ^Z = −İ^X, where İ^X is the change caused by X flips. X flips leave both marginals unchanged, so İ^X = Σ ṗ_X(x,z) log p(x|z). Use p(±1|z) = (1 ± m(z))/2 and ṗ_X(x,z) = (r/2)[p(−x,z) − p(x,z)]:

    İ^X = (r/2) Σ_z p(z) Σ_x [p(−x|z) − p(x|z)] log p(x|z) = −r E[m atanh m].

Equivalently, l_Z/r is one quarter of the symmetric KL divergence between the laws of Z_t given X_t = ±1. This Jeffreys form appears for a two-level ligand signal in Barato, Hartich and Seifert (2014), Eqs. 22–23. Our reading of their probability convention is reported by the literature check but has not been confirmed independently.

*Jensen step.* m atanh m = F(m²), and F is strictly convex. Hence E[F(m²)] ≥ F(E[m²]) = F(C), with equality if and only if m² is almost surely constant.

*Strictness (item 1).* If σ_Z = 0, every Z jump is balanced by its reverse at stationarity. The net Z flux out of each (x,z) is then zero, so stationarity forces zero net X flux at each state: (r/2)[p(−x,z) − p(x,z)] = 0. Thus p(+1,z) = p(−1,z) on the support, m ≡ 0 and C = 0. Neither irreducibility nor uniqueness of the stationary law is needed.

*Sharpness (item 3).* Use the [direct binary memory](Shared%20temporal%20estimation%20baseline.md#common-delayed-binary-input-benchmark): flip rates γ(1 − ηmx)/2 and E = −θ atanh(η)MX. With q = γ/(γ+r), C = η²q² and b = qη atanh(η); see the [derivation](Restricted%20cross-substrate%20work%20comparison.md#delayed-binary-task-a-matched-ideal-work-comparison). Its posterior magnitude is the constant ηq, so the Jensen step is exact. At fixed b > 0, choose η(γ) with qη atanh η = b and let γ → ∞. Then η → η∞, where η∞ atanh η∞ = b, and C → η∞² = F⁻¹(b). ∎

### The continuous RC voltage

The proof above is for finite state spaces. For the RC element the chain holds without invoking a diffusion second law. The repository's [coupling bound](Restricted%20cross-substrate%20work%20comparison.md#a-nonlinear-bound-over-all-response-rates) proves directly that E[m atanh m] ≤ 2bq/(1+q) < b for every finite rate and every b > 0, and the Jensen step is unchanged. A general continuous-state version would need a diffusion analogue of the bipartite second law with stated regularity conditions. We have not checked a source for it.

## Corollaries

All corollaries assume the class above.

- **Linear form.** Since atanh c ≥ c, F(v) ≥ v, and therefore **C ≤ W_tot/(rθ)**. Each unit of normalized capacity costs at least k_BT of dissipation per signal correlation time.
- **High accuracy.** In terms of the error ε = 1 − C, the capacity bound C ≤ F⁻¹(b) is equivalent to

      W_tot ≥ rθ √(1−ε) · log[(1+√(1−ε))/√ε].

  The right-hand side approaches (rθ/2) log(4/ε) as ε → 0. The best achievable error over the class at large b is therefore 1 − F⁻¹(b) = 4e^{−2b}(1+o(1)); numerically the ratio is 0.967 at b = 3 and 0.999 at b = 5. Along this frontier, halving the error costs asymptotically (rθ/2) log 2 of extra power.
- **Mutual information.** For a fair binary target, I(X_t;Z_t) = E[m atanh m] + ½E[log(1−m²)] ≤ l_Z/r ≤ b nats.
- **Coarser readouts.** A readout O that is a function of Z_t, possibly randomized, has C_O ≤ C_Z by data processing. The bound therefore covers an ideal sign comparator applied to the RC voltage. A stateful readout such as a hysteretic relay is covered only if its state is part of Z and obeys the same assumptions.
- **Future targets.** The [prediction identity](Shared%20temporal%20estimation%20baseline.md#predicting-a-future-telegraph-signal) gives C_future(u) = e^{−2ru}C. The sharp frontier for horizon u is therefore e^{−2ru}F⁻¹(b), approached by the same fast-memory family. The structure of this identity (no feedback plus a Markov input, so that the prediction correlation factorizes) is in [Becker, Mugler and ten Wolde (2015)](../01_Literature/Becker%20et%20al%202015.md), SI Eqs. S1–S2 and S6, for Gaussian signals.
- **Accounting boundary.**
  - The inequality Q̇/θ ≥ l_Z concerns heat released into the device's own bath by its own resolved transitions. It still holds when X comes from a physical generator, provided the joint process stays stationary and bipartite and Z jumps obey local detailed balance.
  - The explicit rF(C) form additionally needs the autonomous symmetric telegraph flip law.
  - The theorem does **not** say that the net heat or work of an enlarged implementation exceeds Q̇. Other components may absorb heat or deliver work, so the energy balance must be redrawn for any enlarged boundary.
  - The theorem is not an estimate of total implementation cost, which may be far larger ([comparator scale check](Restricted%20cross-substrate%20work%20comparison.md#what-a-real-comparator-changes)).

## Where the work goes: an exact decomposition

Subtracting the terms of the chain gives an identity for every device in the class:

    b = F(C) + [E F(m²) − F(C)] + σ_Z/r,
        capacity   confidence      device entropy
                   dispersion      production

- **Device entropy production** σ_Z/r is zero only if Z is in equilibrium with respect to each current x, and that forces C = 0 (item 1). For passive devices it is the cost of lagging behind a moving equilibrium. In driven devices, internal cycles also contribute.
- **Confidence dispersion** is the Jensen gap. Graded states, such as a voltage with Gaussian thermal noise, give posterior confidences |m| that vary from state to state. Learning is linear in m atanh m, but MSE capacity is linear in m². Because F is convex, confident states use a disproportionate share of the learning rate. A saturating binary state has zero dispersion.

The common benchmark at γ = r, with equal modeled work and the current target, gives the following (`python3 04_Experiments/tracking_bound.py`; RC values use the repository's numerical quadrature, where refinement is checked but no error bound is certified):

| η (memory) | b | memory l/r = F(C) | memory C | RC l/r | RC F(C) | RC C | F⁻¹(b) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.50 | 0.13733 | 0.06385 | 0.06250 | 0.06413 | 0.06191 | 0.06064 | 0.13110 |
| 0.95 | 0.87010 | 0.24534 | 0.22563 | 0.29191 | 0.26503 | 0.24206 | 0.63574 |

This decomposes the ordering reversal found in the [restricted comparison](Restricted%20cross-substrate%20work%20comparison.md#optimal-rc-decoding-for-the-current-target). At both budgets the RC voltage learns faster than the memory for the same work: its learning-rate advantage is 0.00027 at the low budget and 0.04657 at the high one. Its dispersion penalty is 0.00221 and 0.02688. The penalty dominates at low work and the learning advantage dominates at high work.

Why the RC learns faster at γ = r is a numerical observation, not a derivation. Both devices operate at about 46% of the bound at the lower budget.

**Tracking efficiency** F(C)/b ∈ [0,1), for b > 0, is a dimensionless figure of merit for every member of the class. When l_Z > 0 it factors as (θl_Z/Q̇) × (rF(C)/l_Z): Barato–Hartich–Seifert informational efficiency times the conversion of learning into MSE capacity. Examples:

- [Eight-state sensor–memory model](Evolving%20sensor%20and%20driven%20memory.md), including its declared one-way driving work ([boundary](One-way%20sensor%20memory%20thermodynamic%20boundary.md)): 0.039. Its added memory raises capacity, but at large dissipation.
- Direct memory, γ = r and η = 0.5: 0.465.
- Direct memory, γ/r = 10⁴: 0.9999.

## Two regimes: what decides between analog and binary states

Combining the theorem, the [weak-coupling proposition](Weak-coupling%20retention.md) and the existing benchmark formulas, for these ideal benchmarks:

- **Low work (linear response).** Both benchmark devices are single-mode filters. They have the same leading-order frontier G(rh)·b at their best rate, since C/b → f_h²/q for each. To this order, the relaxation rate decides, not the state geometry.
- **Present or near-future targets, beyond linear response.** Saturating states have no confidence dispersion. The fast binary memory approaches the class frontier F⁻¹(b), and every RC design is strictly below it.
- **Long-horizon targets at high work.** A single direct bit cannot exploit large work. Its capacity is at most f_h², and f_h² = O(1/(rh)²) over all rates; see Codex's [long-delay comparison](Restricted%20cross-substrate%20work%20comparison.md#a-delayed-task-reverses-the-ideal-family-comparison). An ideal RC element at the optimizing rate has affine score f_h²/(q+1/s), which tends to G(rh) as s → ∞, and its unrestricted score is higher. Example at rh = 10: affine RC scores 0.0389, 0.0707, 0.0770 and 0.0777 at b = 1, 10, 100 and 1000, against G = 0.0778. The proven comparison is that an ideal RC element outperforms every *single direct bit* at sufficiently long horizons and specified work.
- **Arrays.** An array of N weakly coupled bits converges to the RC observation in affine score and in distribution ([array comparison](Restricted%20cross-substrate%20work%20comparison.md#an-array-of-binary-memories-approaches-the-rc-observation)). Aggregation turns constant per-bit confidence into graded, dispersed confidence.

Within these ideal benchmarks the favored state geometry depends on the task. Saturating states are favored for tracking the present, because they have no Jensen loss. A graded RC observation beats every single direct bit for long-horizon retention at high work, because it does not saturate. Neither statement is a claim about all analog or all digital substrates.

## Relationship to prior work

Targeted search, 28 November 2026; reading depth is recorded in the session report and summarized here.

- **Known.**
  - The bipartite second law and the learning rate as an information flow: Horowitz and Esposito (2014), Eq. 11; Barato, Hartich and Seifert (2014), Eqs. 4, 7 and 8; [Hartich, Barato and Seifert (2014)](https://doi.org/10.1088/1742-5468/2014/02/P02016), Eq. 11.
  - The discrete-time precursor, which bounds dissipation by non-predictive information: [Still et al. (2012)](https://doi.org/10.1103/PhysRevLett.109.120604), Eqs. 14 and 18.
  - The Jeffreys form of the learning rate for a two-level signal: Barato et al. (2014), Eqs. 22–23.
  - [Hartich et al. (2016)](../01_Literature/Hartich%20et%20al%202016.md) build sensory capacity on the learning rate.
- **Closest bounds found.**
  - [Das, Iyengar and Rao (2017)](https://arxiv.org/abs/1608.07663), Theorem III.1, bound *mutual information* by dissipation, with loose constants and no optimal sensor.
  - [Lahiri, Sohl-Dickstein and Ganguli](https://arxiv.org/abs/1603.07758), Eq. 9, bound precision × speed by power for slow continuous signals in linear response.
  - [Brittain, Jones and Ouldridge (2017)](https://arxiv.org/abs/1702.06041) compute learning rates and time-delayed information for two-state signals, with no MSE bound.
  - [Chen and Limmer (2026), arXiv:2608.23764v1](https://arxiv.org/html/2608.23764v1) study driven, finite-state reversible Markov networks and a prescribed output observable. Their Eq. 12 bounds squared *lag error* by entropy production divided by a modified log-Sobolev constant; their Eq. 1 gives a susceptibility–dissipation bound to leading order near equilibrium. The susceptibility is an integrated equilibrium autocorrelation of the chosen observable. Their history-dependent example also notes that representation and lag errors can cancel. This is close physical and mathematical prior art, but it does not immediately identify their protocol-dependent ensemble-output lag error with this note's stationary single-state Bayes MSE or its work budget. The main text and its statement of the supporting arguments were inspected; their full 32-page supplement and every proof were not independently audited.
- **Past information and retention frontiers.** Prior work specific to delayed targets (Bo, Del Giudice and Celani; Lahiri and Ganguli; later additions) is recorded in the [conjecture module](Nonlinear%20retention%20conjecture.md#prior-work-on-past-information-and-retention-frontiers).
- **Delayed information in the direct binary memory (added 28 November late).** [Mancini, Marsili and Walczak (2015)](../01_Literature/Mancini%20et%20al%202015.md) study exactly this repository's direct binary memory, with feedback excluded, under an entropy-production constraint and with mutual information at a delay. Their Eqs. 14–17 contain the fast-memory family as the optimum *within the two-state model* at zero delay. Their Eqs. 24–30 and C7–C11 (arXiv numbering) contain the single-bit leading-order ratio f_h²/q, the delay-tuned optimal rate and the crossing of the optimal rate through γ = r at rh = (1+√5)/4, which we confirmed numerically. They restrict to γ ≥ r. Their work also shows that feedback onto the signal changes the picture qualitatively.
- **Not located.** We did not find the MSE conversion with the explicit F as a bound over the whole device class, the equality and sharpness characterization over the class, the lag/dispersion decomposition, or the class-wide linear-response retention frontier G(rh): single-mode optimality over arbitrary finite passive devices, including the γ < r branch, and the driven extension. These are elementary consequences of known results, and the search was not exhaustive. **No novelty is claimed.**
- **Still to read in full before any such claim:**
  - the complete supplement of Chen and Limmer (2026), including its assumptions for time-dependent inputs;
  - Bo, Del Giudice and Celani (2015);
  - Lang et al. (2014);
  - Appendix B of Hartich et al. (2016);
  - Becker, Mugler and ten Wolde (2015), on prediction kernels.

## Limitations

- **Model class.** Exogenous symmetric telegraph signal; bipartite finite-state device with local detailed balance and one bath. The RC voltage is covered through the repository's coupling bound. Non-Markov or asymmetric signals, feedback onto the signal, simultaneous signal–device jumps, quantum devices and multiple baths are excluded.
- **Task.** Current and future targets are covered by the theorem; past targets by the independently checked leading-order [linear-response proposition](Weak-coupling%20retention.md) and an unproven [conjecture](Nonlinear%20retention%20conjecture.md). The task is MSE capacity from one current state. Other losses, or access to the device history, need different conversion steps.
- **Cost.** W_tot is the work at the device boundary, equal to the heat into the device's bath. It excludes generating X, reading and decoding, construction and reset. It bounds device dissipation from below; it does not estimate total implementation energy.
- **Physical evidence.** Applying the bound to hardware would need evidence for:
  - bipartite coupling;
  - device transitions obeying local detailed balance at a known temperature;
  - an exogenous signal;
  - calorimetric or electrical measurement of the heat or work.

  None has been gathered here.

