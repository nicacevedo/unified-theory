# A substrate-independent work bound for tracking a binary signal

**Question:** The RC and binary-memory comparisons produced many conditional orderings: affine and nonlinear decoders, fixed and optimized response rates, and reversals as work increases. Is there a single physical constraint that contains these orderings and explains which properties of a mechanism decide them?

This note derives such a constraint for the current binary target, with a linear-response extension to past targets. It is a conditional result within a declared model class, not a ranking of complete devices. Its first step is established stochastic thermodynamics; see [prior work](#relationship-to-prior-work).

*Revision note, 28 November 2026.* An independent read-only referee pass by Codex led to these corrections:

- equality only at b = C = 0;
- the diffusion citation;
- the future-target frontier;
- the accounting-boundary wording.

The later linear-response proposition has also received an independent read-only audit. That audit confirmed its leading coefficients and identified the remainder and zero-horizon qualifications stated below; it did not establish the all-coupling conjecture.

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
- **Future targets.** The [prediction identity](Shared%20temporal%20estimation%20baseline.md#predicting-a-future-telegraph-signal) gives C_future(u) = e^{−2ru}C. The sharp frontier for horizon u is therefore e^{−2ru}F⁻¹(b), approached by the same fast-memory family.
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

## Past targets

The proof needs the current target. For a strictly past target X_{t−h}, a device can be more accurate than it is for the present: the γ = r memory has f_{1/2} = e^{−1/2} > f₀ = 1/2. "Past information ≤ present information" is therefore false and cannot be used.

### Proposition (passive devices, linear response; derived here, leading order independently checked)

**Setup.**

- Take a finite-state passive device (w ≡ 0). Any energy can be written E(z,x) = E₀(z) − xφ(z), so consider the weak-coupling family E₀(z) − εxφ(z) with ε → 0.
- The rates are k_x(z→z') = κ_{zz'}(εx) exp{−[E(z',x)−E(z,x)]/(2θ)}. Here κ is symmetric, positive and differentiable, so the kinetic prefactors may depend on the coupling.
- Let L₀ be the ε = 0 generator. It is reversible with respect to p₀ ∝ e^{−E₀/θ}; assume it is irreducible.
- Let L₀ have nonzero eigenvalues −λ_k, with p₀-orthonormal eigenfunctions v_k, and set c_k = ⟨φ,v_k⟩_{p₀}. Write q(λ) = λ/(λ+r) and f_h(λ) = λ∫₀^∞ e^{−λs−r|h−s|}ds; this is the kernel of the shared baseline.

**Claims.** If φ is not constant,

    b   = (ε/θ)² Σ_k c_k² q(λ_k) + o(ε²),
    C_h = (ε/θ)² Σ_k c_k² f_h(λ_k)² + o(ε²),

    lim_{ε→0} C_h/b  ≤  max_k f_h(λ_k)²/q(λ_k)  ≤  G(rh) := sup_{γ>0} f_h(γ)²/q(γ)  ≤ 1.

**Proof sketch.**

1. *Forcing term.* Differentiate the forward generator in εx at ε = 0 and use detailed balance of L₀. The κ' terms cancel, leaving the forcing −p₀(L₀φ)/θ. The first-order response is therefore independent of how the rates are split.
2. *Conditional law.* Since e^{sL₀†}(p₀g) = p₀e^{sL₀}g for reversible L₀, the stationary law of Z_t given the input history is

       p₀(z)[1 + (ε/θ)Σ_k c_k v_k(z) Y_t^{(k)} + o(ε)],

   where Y^{(k)}_t = λ_k∫₀^∞e^{−λ_ks}X_{t−s}ds is the noise-free exponential filter at rate λ_k.
3. *Capacity.* m_h(z) = (ε/θ)Σ_k c_k v_k(z) f_h(λ_k) + o(ε), because E[X_{t−h}Y^{(k)}_t] = f_h(λ_k). Orthonormality gives C_h. The differentiability assumed for κ supports these little-o remainders; stronger smoothness would be needed to assert the previously stated O(ε³) score remainders.
4. *Work.* Exactly, W = rεE[X_tφ(Z_t)], which gives b at h = 0, where f₀ = q.
5. *Ratio.* C_h/b is thus, to leading order, a weighted average of f_h²/q over relaxation modes, with weights c_k²q(λ_k). It cannot exceed the best single mode.
6. *G ≤ 1.* By Cauchy–Schwarz, f_h(γ) = E[X_{t−h}Y_t^{(γ)}] ≤ √E[Y²] = √q.
7. *Strictness.* For h > 0 the ratio f_h²/q is strictly below 1 at every γ. It tends to 0 as γ → 0 and to e^{−2rh} as γ → ∞, so G(rh) < 1. ∎

**Consequences, if the proposition holds.**

- **Single-mode optimality.** For each fixed finite passive device at weak coupling, cascades, chains and other multi-mode designs cannot beat the best single relaxation mode for any horizon. For h > 0, a two-state memory at an optimal rate γ*(h) attains G(rh)·b to leading order, and so does an RC element. At h = 0 the optimal value is approached as γ → ∞, not attained at a finite rate. These fixed-device limits do not justify interchanging weak coupling with unbounded rates or device size.
- **Values.** G = 0.8668, 0.6214 and 0.4031 at rh = 0.3, 1 and 2. Adversarial searches over two- and three-bit chains (scratch scripts, few restarts) reached exactly these values.
- **Cost of retention.** G(u) ∼ 2/(e·u) as u = rh → ∞; numerically the ratio is 1.057 at u = 10 and 1.005 at u = 100. At weak coupling, retaining a target h in the past therefore costs W ≳ (e/2)θr²h·C_h. The cost grows linearly with horizon, not exponentially.
- **Scope.** The proposition is a leading-order statement for each fixed device, and it is not uniform in device size. The next subsection extends it to driven devices whose uncoupled dynamics is at equilibrium. Driven devices with a nonequilibrium base have O(1) housekeeping dissipation, so their weak-coupling ratio vanishes. Whether non-normal driven generators can beat G at *finite* coupling is open; see the Jeffreys conjecture below.

### Driven devices at weak coupling around equilibrium (derived here, 28 November evening; not independently audited)

The proposition extends to devices whose coupling to x is **not** derived from an energy, provided the uncoupled device is at equilibrium. In that case b counts the **total** work, signal work plus fuel.

**Setup.** Let the device rates be k_x(z→z') = k⁰(z→z') + εx B(z→z') + εD(z→z') + o(ε). Here k⁰ is irreducible and reversible with respect to p₀, while B and D are arbitrary. With one bath at θ, stationary energy balance gives W_tot = Q̇ = θ·Σ_jumps J log(k_f/k_r). Signal jumps contribute nothing to this sum because their forward and reverse rates are both r/2. So r·b_tot is the Schnakenberg entropy-production rate of the joint chain.

**Claim.** lim_{ε→0} J_h/(4b_tot) ≤ G(rh), and the same holds with J_h/4 replaced by F(C_h) or C_h. Equality to leading order requires the x-dependent forcing current to be a gradient (passive) current and the x-independent driving current D to vanish.

**Argument.**

1. *Same response as a passive device.* To first order, the history-conditioned law obeys ṗ₁ = p₁L₀ + x(t)v, where v(z) = Σ_{z'}[p₀(z')B(z'→z) − p₀(z)B(z→z')] has zero total mass. The D term changes only the x-independent part of p₁, which carries no information about the signal and therefore does not enter C_h at order ε². Because L₀ is invertible on p₀-mean-zero functions, v = −p₀L₀φ/θ for some φ. The first-order response, and hence C_h to order ε², therefore equals that of the passive device with coupling φ in the proposition.
2. *Dissipation is a weighted current norm.* The base fluxes J⁰_e are balanced, so on each unordered edge e the stationary entropy production is Σ_e E[j_e²]/J⁰_e + o(ε²), where j_e = ε(c¹_e + x c²_e + c^D_e) is the net current.
   - The relaxation current c¹_e comes from p₁. It is a gradient current, J⁰_e times a difference of p₁/p₀.
   - c²_e is the current produced by the forcing; its divergence is v.
   - c^D_e is the current from D.
3. *Cross terms.* E[p₁] = 0 and E[x] = 0, so the cross terms involving c^D vanish. The c¹·c² cross term pairs a gradient with c²; by summation by parts it depends only on the divergence of c², so it is identical for the passive equivalent.
4. *Thomson's principle.* Among currents with prescribed divergence v, Σ_e (c_e)²/J⁰_e is minimized uniquely by the gradient current. That current is exactly the passive device's forcing current. Hence b_tot ≥ b_passive(φ) + o(ε²), and the bound follows from the proposition.

**What this does and does not show.**
- *Equilibrium base.* Near equilibrium, a fuel-driven device cannot use driving to beat passive devices at retention per unit total work. Driving adds dissipation without changing the information-bearing first-order response.
- *Nonequilibrium base.* If the uncoupled device is already out of equilibrium, as with a driven clock or ring, its housekeeping dissipation is O(1). Then J_h/(4b_tot) → 0 as ε → 0.
- *Where an advantage could appear.* Any advantage of driving for retention would have to appear at **finite** coupling. No such advantage appeared in the adversarial searches reported below.
- *Unchecked details.* The argument assumes enough smoothness in ε for o(ε²) remainders. It is a leading-order statement and has not been independently audited.

### Conjectures for all couplings

**Refuted (revision of 28 November).** The earlier strong conjecture C_h ≤ G(rh)·F⁻¹(b) fails at high work.

- *Analytical argument.* Set r = h = 1, write q = γ/(γ+1), f = f₁(γ) and g = f²/q. A maximizing rate exists: g → 0 as γ → 0, g → e⁻² as γ → ∞, and g(1) = (9/2)e⁻². It lies at γ ≤ 1. Indeed, for t = γ−1 > 0, differentiating g shows that the sign of g′ is the opposite of the sign of

      P(t) = (3t²+10t+8)eᵗ − (4t³+16t²+18t+8).

  Using eᵗ ≥ 1+t+t²/2+t³/6 gives P(t) ≥ t²+(16/3)t³+(19/6)t⁴+t⁵/2 > 0. For 0 < γ ≤ 1,

      f/q = (γ+1)e⁻¹ ∫₀¹ e^((1−γ)v)dv + e^(−γ)
          ≥ (γ+1)/e + e^(−γ) ≥ 3/e > 1.

  At a maximizing rate, the affine estimator (f/q)Y therefore exceeds 1 in magnitude on a positive-probability set: the stationary noise-free filtered telegraph signal Y has support throughout (−1,1). Clipping that estimator to [−1,1] strictly reduces its squared error for a ±1 target. The unrestricted noiseless capacity is consequently strictly greater than g = G(1). This proof does not depend on a numerical optimizer.
- *Numerical check, γ = r = h = 1, not optimized over γ.* The repository's finite-volume joint law (`rc_bayes_delayed.py`) gives noise-free Bayes capacities 0.6163, 0.6205, 0.6230 and 0.6243 at 100, 200, 400 and 800 cells, still rising. The exact affine value is 0.6090, and G(1) = 0.6214.
- *Independent numerical projection.* `python3 04_Experiments/retention_conjecture_check.py` uses moment ODEs and the arcsine-law orthogonality of T₁,T₃,T₅,T₇,T₉ to obtain the explicit polynomial decoder's capacity ≈ 0.623592286 at γ = r = h = 1. Its separate grid search finds G(1) ≈ 0.621427411. Both computations use floating point and are not certified upper or lower bounds; this supports, but is not itself a formal certificate of, the separation.
- *Consequence.* A sufficiently low-noise RC element, or a sufficiently large finite passive bit array approximating it, exceeds G·F⁻¹(b) < G at large finite b. To see existence without exchanging limits, first choose finite s large enough that the same bounded clipped estimator still exceeds G after adding Gaussian thermal noise. Then, at that fixed s, choose finite N large enough for the [array's joint weak limit](Restricted%20cross-substrate%20work%20comparison.md#an-array-of-binary-memories-approaches-the-rc-observation) to preserve that estimator's strictly bounded continuous loss. The N independent bits form a finite-state passive device with additive energies and finite modeled work b = qs. This proves existence but does not specify numerical finite N or b. The numerical values above are not used in the proof.

**Still open.** **C_h ≤ F⁻¹(b)** for every passive device and every h ≥ 0. It is not affected by the clipping argument, and it held in:

- the direct-memory grid γ/r ∈ [10⁻³,10³], η ∈ (0,1), rh ≤ 10 (largest ratio 0.999, at h = 0);
- 800 random generic and chain devices;
- the strong-coupling random passive devices in `tracking_bound.py`.

Recent [work on rare-observation prediction](../01_Literature/Dobrynin%20and%20Stroujkova%202026.md) is closely related, but studies a held sensor and predictive information under a different rate and resource boundary. Its reported bounds do not by themselves prove or refute this delayed-reconstruction conjecture.

For the direct **single-bit** memory, this weaker bound holds analytically at every horizon. Cauchy–Schwarz gives f_h² ≤ q, so C_h = η²f_h² ≤ η²q. Because atanh(x)/x is increasing on (0,1),

    F(C_h) ≤ F(η²q) = η√q atanh(η√q) ≤ qη atanh(η) = b.

The zero-coupling case follows by continuity. This argument does not prove the conjecture for multi-state devices or arrays: bits driven by the same history are generally dependent when conditioned only on the delayed target, and their capacities cannot simply be added.

The same weaker bound also holds for the ideal **RC element with an unrestricted single-voltage decoder** at every horizon, using the two-sided target-conditioned coupling in the [cross-substrate comparison](Restricted%20cross-substrate%20work%20comparison.md#effect-of-a-bounded-rc-signal-scale). Let D(v) indicate whether the two coupled input histories disagree at elapsed time v from the observation, and set L = ∫₀∞γe^(−γv)D(v)dv. If v,w lie on the same side of the target time h, the joint disagreement probability is e^(−r max(|h−v|,|h−w|)) ≤ e^(−r|v−w|). On opposite sides, independent forward and backward meeting times give equality with e^(−r|v−w|). Therefore

    E[L²] ≤ ∫₀∞∫₀∞ γ²e^(−γ(v+w))e^(−r|v−w|)dv dw = q.

The conditional Gaussian-mixture divergence bound and posterior Jensen inequality established there give F(C_h) ≤ sE[L²] ≤ sq = b. Thus C_h ≤ F⁻¹(b) for every finite h ≥ 0, not only in linear response. This extension uses the RC model's independent Gaussian thermal fluctuations, the autonomous stationary symmetric telegraph and its ideal signal-work boundary. It does not establish the conjecture for general passive jump devices.

For an N-bit direct-memory array with identical coupling η ∈ (0,1), a slightly weaker all-horizon result follows for the **optimal decoder of the entire bit vector**. Conditional on complete coupled input histories, the bits are independent. A single bit's conditional Jeffreys divergence is

    J_bit = η(Y₊−Y₋)[atanh(ηY₊)−atanh(ηY₋)]
          ≤ η²(Y₊−Y₋)²/(1−η²),

because |Y₊|,|Y₋| ≤ 1. Product divergences add; joint convexity under the same history coupling and E[L²] ≤ q, with Y₊−Y₋ = 2L, give

    F(C_h) ≤ Nη²q/(1−η²)
           = b · η/[(1−η²)atanh(η)],    b = Nqη atanh(η).

The factor multiplying b is strictly above 1 for η > 0 and tends to 1 as η → 0. At η = 0 both sides vanish. This is a valid bound at finite N but does **not** prove F(C_h) ≤ b for finite coupling. It depends on conditional independence given the whole input history, not independence conditioned merely on the target, and excludes the array's input-generation and observation costs. In the weak-coupling array limit it is consistent with the RC result above.

What the *high-work* retention frontier is remains open.

#### A stronger candidate: the Jeffreys retention conjecture (numerical, 28 November evening)

The quantity that naturally connects to work is not C_h but the Jeffreys divergence between the two delayed conditional laws. Write p_±(z) = P(Z_t = z | X_{t−h} = ±1) and

    J_h/4 = (1/4) Σ_z (p₊ − p₋) log(p₊/p₋) = E[m_h atanh m_h]  ≥  F(C_h),

where the inequality is the posterior Jensen step used throughout. At h = 0, J₀/4 = l_Z/r.

**Conjecture.** For every finite-state device in the theorem's class, passive or driven, and every h ≥ 0,

    J_h/4  ≤  G(rh)·b,        b = W_tot/(rθ).

**Consequences, if true.**
- *Retention frontier.* C_h ≤ F⁻¹(G(rh)·b) at all couplings. This implies the open weak conjecture above, because G ≤ 1. It is consistent with the refuted strong conjecture: F⁻¹ is concave with F⁻¹(0) = 0, so F⁻¹(Gb) ≥ G·F⁻¹(b).
- *Two regimes.* The bound matches the leading-order frontier G(rh)·b at low work and tends to 1 at high work.
- *No advantage from fuel.* Driving would give no retention advantage per unit total work.

**Proved cases.**
1. *h = 0.* This is the subsystem second law, with G(0) = 1.
2. *b = 0.* Zero total entropy production makes the stationary joint chain reversible. The signal is then independent of Z_t at every time, so J_h = 0 (observation by the read-only Codex consultation of 28 November).
3. *Weak coupling.* The proposition above gives the passive case; the driven-device extension above gives the case with an equilibrium base. In both, J_h/4 = C_h + O(m⁴).
4. *Direct single bit, every coupling and every h.* Its posterior magnitude is constant, so J_h/4 = F(η²f_h²). Because F(v)/v is increasing, F(η²f_h²) ≤ f_h²F(η²) = (f_h²/q)·qη atanh η ≤ G(rh)·b.
5. *RC element.* Only the weaker J_h/4 ≤ s·E[L²] ≤ sq = b is known. The coupling argument above loses the factor G, because E[L²] ≥ f_h².

**An exact local identity.** For every device in the class, m_h′(0⁺) = r·m₀(z) on the support. Hence

    d(J_h/4)/dh at 0⁺ = r·E[m₀ atanh m₀ + m₀²/(1−m₀²)] > 0.

The delayed information therefore always rises at first. This was derived by Codex and is checked by finite differences in the script below. Since G(u) ≈ 1 − 0.46u for small u, the conjecture at small h requires the device's own entropy production σ_Z to supply the slack. Accordingly, the narrowest numerical margins occur at short delays.

**Numerical evidence.** Hill-climbing adversarial searches maximized J_h/(4G(rh)b) using scratch scripts with several restarts each. None found a value above 1.

| Device family | Delays rh | Maximum found, unconstrained b | Maximum found with b ≥ 0.2–0.3 | with b ≥ 0.6–2 |
| --- | --- | ---: | ---: | ---: |
| generic passive, 3–5 states | 0.05–3 | 0.99996–1.00000 (b → 0) | 0.59–0.994 | 0.15–0.98 |
| generic driven, 3–5 states, arbitrary positive rates | 0.05–3 | 0.95–0.9995 | 0.58–0.994 | 0.94–0.98 |
| three-unit passive Ising cascades | 2, 4 | 0.997–0.9997 (b → 0) | — | — |
| N-bit direct arrays, N ≤ 12 (grid, not adversarial) | 1, 3 | 0.97 | 0.89 | 0.70 |

At fixed delay the maximum decreases with b. Near-equality occurs only at weak coupling (the proposition) and at short delays, where the fast bit is close to the h = 0 equality. `python3 04_Experiments/retention_jeffreys_check.py` reproduces a 240-device random sample, the slope identity and the direct-bit case. These are floating-point checks of small devices, not a proof; larger devices or long delay lines may behave differently.

**Why a proof is not immediate.** Three natural routes fail.
- *Path reversal.* r·b equals the relative-entropy rate between the stationary joint path law and its time reversal. Data processing then gives only I(X_{t−h}; Z_t | X_t) ≤ rh·b, and E KL(m_h ‖ e^{−rh}m₀) ≤ rh·b. These grow with h.
- *Endpoint information is insufficient.* An endpoint law with m_h = ±(1−ε) and m₀ = e^{−rh}m_h keeps both the path-reversal quantity and the current-target learning rate finite while J_h diverges. This is not itself a device counterexample (Codex).
- *History coupling.* Joint convexity under history coupling replaces f_h² by E[L²] ≥ f_h², which loses G even in linear response.

A proof will need dynamical information about how the device relaxes, as in the linear-response mode decomposition.

## An activity constraint is different

Finite-rate devices motivate a second, kinetic resource. Let A be a jump device's mean total jump rate. Write ΔJ for the stationary jump fluxes and Δm for the change in posterior mean across each jump. The signal is exogenous and Markov, so E[X_t | past at t−H] = e^{−rH}X_{t−H}, and

    C(1 − e^{−rH}) = E[X_t (m(Z_t) − m(Z_{t−H}))] ≤ H Σ_jumps J·|Δm| ≤ 2AH.

Letting H → 0⁺ gives **rC ≤ Σ J|Δm| ≤ 2A**. This holds for any stationary jump device driven by the autonomous telegraph, with no thermodynamic assumption. It extends the repository's [binary-readout switching bound](Restricted%20cross-substrate%20work%20comparison.md#stronger-bound-using-stationarity) to multi-state devices and to the posterior itself. It is tight for the idealized B_t = X_t, where C = 1 and A = r/2. It gives nothing for diffusions, whose jump activity is unbounded. Activity limits therefore separate jump-like from diffusive substrates in a way that dissipation limits do not.

### A joint work–activity capacity bound

Under the finite-state, one-bath bipartite assumptions of the tracking theorem, the two resources also constrain capacity **jointly**. Let A > 0 count all actual resolved device-transition channels, including hidden ones; write v = E|m(Z)| and C = E[m(Z)²]. For finite b = W_tot/(rθ),

    b ≥ E[F(m²)] + v atanh(rv/(2A))
      ≥ F(C) + C atanh(rC/(2A)).

For C > 0 the inverse-hyperbolic-tangent arguments are strictly below one. If A = 0, stationarity forces C = 0. The second inequality is a necessary bound determined only by the observed capacity, work and total activity; it is strictly stronger than the work-only bound at positive C and finite A.

To prove it, resolve each unordered device-transition channel at fixed X into stationary forward and reverse fluxes a_e,b_e, and write j_e = a_e−b_e, J = Σ_e|j_e| and A = Σ_e(a_e+b_e). Stationarity makes the device-jump divergence cancel the signal-jump divergence. The latter has total absolute mass rE|m|; every device edge contributes at most 2|j_e| to the divergence's absolute mass. Hence J ≥ rv/2. The device entropy production satisfies

    σ_Z = 2Σ_e |j_e| atanh(|j_e|/(a_e+b_e))
        ≥ 2J atanh(J/A)
        ≥ rv atanh(rv/(2A)),

where the first inequality is Jensen's inequality applied with weights (a_e+b_e)/A. Terms with zero traffic are omitted, and the limiting infinite value is used for a one-way flux. Combine this with b = E[F(m²)]+σ_Z/r, the convexity of F, and v ≥ C because |m| ≤ 1. Finite positive reversible rates exclude the singular endpoint when C > 0.

For given A and b, the right-hand side H(c) = F(c)+c atanh(rc/(2A)) is strictly increasing from zero to infinity on 0 ≤ c < min(1,2A/r), so its unique root H(c)=b is an explicit-to-compute upper bound on C. For example, r = 1, A = 0.4375 and b ≈ 0.13733 give C ≤ 0.11677; the work-only bound is approximately 0.13110. The inequality is necessary, not shown sharp, and activity is not itself energy. Dynamical-activity and dissipation bounds are established subjects of thermodynamic speed-limit theory; compare [Shiraishi, Funo and Saito (2018)](https://arxiv.org/abs/1802.06554). No novelty or complete-device resource claim is made here.

The same proof also gives a complementary bound that is stronger at sufficiently small positive C for fixed finite A/r:

    b ≥ C + √[2r/(3A)] C^(3/2).

Indeed, for X = |m| and v = E[X] > 0, two Cauchy–Schwarz inequalities give E[X⁴] ≥ C³/v². The series for F yields E[F(m²)] ≥ C+E[X⁴]/3, while atanh(rv/(2A)) ≥ rv/(2A). Combining these estimates with the stronger v-dependent inequality and applying the arithmetic–geometric mean inequality gives the displayed result. For the preceding numerical parameters it gives C ≤ 0.09893. Both bounds are necessary and may be used together; neither is shown sharp. The stronger small-C term does not imply a universal linear efficiency gap.

The dependence on confidence can be retained in a one-variable optimization. For 0 < C < min(1,2A/r), the feasible v = E|m| satisfies C < v ≤ √C and rv/(2A) < 1. Tilt the stationary measure by |m|/v. Under that measure E|m| = C/v; convexity of atanh then gives E[F(m²)] = E[|m|atanh|m|] ≥ v atanh(C/v). Thus

    b ≥ inf_v v[atanh(C/v)+atanh(rv/(2A))],

where v ranges over (C,min(√C,2A/r)), including √C when it is strictly below 2A/r. The objective is strictly convex in v and diverges at the open singular endpoints, so its minimizer is unique, possibly at the included √C endpoint. This bound is stronger than the capacity-only bound above. Numerical minimization for the same r, A and b gives C ≤ approximately 0.09464; that displayed decimal is not a certified enclosure.

At fixed A/r and C → 0⁺, choosing v = [2A/(3r)]^(1/4) C^(3/4) and using the preceding lower bound shows that the optimized right-hand side is C + √[2r/(3A)] C^(3/2) + O(C²).

#### Sharpness with a prepared gated memory

The optimized bound is in fact **attainable within the stated finite-state class** if reducible stationary devices and a prepared mixture are allowed. For any feasible C,v,A, set

    p = v²/C,    a = C/v,
    γ = [2A/p + ra²]/(1−a²),    q = γ/(γ+r),    η = a/q.

Use a quiet state with probability 1−p and an independent active direct binary memory with probability p. There are no transitions between the branches; in the active branch use the passive rates γ(1−ηmX)/2 and energy −θatanh(η)mX. Initialize the branch independently of the stationary input. The condition v < 2A/r gives q > a, hence 0 < η < 1; the included v = √C endpoint gives p = 1 and an ordinary direct bit. All rates are finite for interior parameters.

The posterior means are 0 in the quiet branch and ±a in the active branch. Consequently capacity is pa² = C, E|m| = pa = v, and the total activity is exactly pγ(1−η²q)/2 = A. Moreover, with z = rv/(2A), the construction gives η = (a+z)/(1+az), so its modeled signal-work rate satisfies

    b = v atanh(η) = v[atanh(a)+atanh(z)].

This is exactly the objective in the confidence optimization. Choosing its minimizer therefore attains the minimum work at the declared capacity and activity; with an activity **budget**, the objective decreases as A increases, so using the full budget is optimal within this mathematical class. The C^(3/2) expression above is consequently the leading small-capacity expansion of an achieved class frontier, not merely of a relaxation.

The construction is deliberately nonergodic: its branch occupancy is a prepared stationary mixture and the quiet and active branches never communicate. It assumes free preparation, branch identification and decoding, and excludes source generation, control, hidden hardware and physical switching costs. For r = 1, A = 0.4375 and b ≈ 0.13733, the numerical optimum has C ≈ 0.09464, p ≈ 0.22654, γ ≈ 7.35117 and η ≈ 0.73426; these values are illustrative, not certified decimal enclosures.

#### Exact joint estimation–classification region

The same calculation characterizes both losses simultaneously. For finite work budget b ≥ 0 and resolved-activity budget A > 0, define C = E[m²] and v = E|m|. In the stated finite-state class, allowing reducible stationary devices, the achievable pairs consist exactly of (0,0) and the points satisfying

    C > 0,    C < v ≤ √C,    rv < 2A,
    v[atanh(C/v)+atanh(rv/(2A))] ≤ b.

Necessity follows from the tilted-Jensen and traffic inequalities, Cauchy–Schwarz, and finite work. Sufficiency follows from the gated-bit construction: set p = v²/C and a = C/v, then choose its rates as above to use activity A and work equal to the left-hand side. The pair (0,0) is achievable even at b = 0. The optimal squared-error loss is 1−C, while optimal binary-classification error is (1−v)/2. Thus this region preserves both criteria instead of assigning each device one universal capability score.

At equality in the work bound, points requiring a nontrivial gate are approached but not attained when irreducibility is required; the subsequent rare-gate construction specifies the stationary approximation. The region does not include input generation, observation, preparation, finite-time operation or other physical resources, and does not characterize arbitrary losses or device-history readout.

#### Exact confidence-law characterization

There is a more general formulation that does not choose a loss in advance. Let μ be any finite-support probability law on [0,1), intended as the law of |m(Z)|, and put v = ∫x μ(dx). For the stated finite-state class with an activity budget A > 0 and finite work budget b, μ is achievable exactly if either μ is concentrated at zero, or

    v > 0,    rv < 2A,
    b ≥ ∫ x atanh(x) μ(dx) + v atanh(rv/(2A)).

Necessity is the learning-rate identity plus the traffic inequality. To construct any law meeting the condition, let its positive support points be a_j with masses p_j, and set z = rv/(2A). Prepare isolated passive direct-bit branches with probabilities p_j and posterior magnitudes a_j; use any remaining mass as a quiet state. For each active branch choose

    η_j = (a_j+z)/(1+a_jz),    q_j = a_j/η_j,
    γ_j = rq_j/(1−q_j).

All these rates and couplings are finite. The activity of branch j is r p_j a_j/(2z), so the total is A; its work contribution divided by rθ is p_j a_j atanh(η_j). Since atanh(η_j) = atanh(a_j)+atanh(z), total work equals the right-hand side. The branch label is part of the observed device state, and its probability is a prepared stationary mixture. The zero law is feasible with zero work and activity; an independent uncoupled bit can use positive activity if desired.

For any specified label-symmetric binary decision loss, its optimal current-state Bayes risk is an integral of its posterior-risk function against μ. The exact device-class optimization can therefore be posed over the finite-support laws satisfying this condition, rather than over every physical generator. This is a task-dependent decision reduction: it does not by itself prove that an optimizer exists for an arbitrary loss, handle asymmetric input priors, remove the reducible-mixture assumption, or account for omitted physical resources. The two-moment and κ-family regions are special cases; the signed extension below also handles asymmetric losses.

#### Signed posterior laws and one-time decision equivalence

The magnitude restriction is unnecessary for binary decisions with the same **fair prior**. Let ν be any finite-support law on (−1,1) with ∫m ν(dm) = 0, and set v = ∫|m|ν(dm). Under the same budgets, ν is achievable exactly if ν is concentrated at zero, or

    v > 0,    rv < 2A,
    b ≥ ∫m atanh(m) ν(dm) + v atanh(rv/(2A)).

Necessity is the same learning-rate and traffic argument. For sufficiency, pair positive posterior values a_i with negative values −b_j. Their weighted positive and negative masses both sum to v/2, so choose a nonnegative transport plan t_ij with row sums ν(a_i)a_i and column sums ν(−b_j)b_j. Each nonzero t_ij defines a separate two-state branch, with stationary state probabilities w₊ = t_ij/a_i and w₋ = t_ij/b_j. Its branch probability is w₊+w₋ and is independent of the signal; any zero-posterior mass is a quiet branch.

For x = ±1, assign joint stationary masses P(x,+) = w₊(1+xa_i)/2 and P(x,−) = w₋(1−xb_j)/2. Let z = rv/(2A), set j_x = rxt_ij/2 and τ_x = |j_x|/z, and choose the stationary fluxes from − to + and back as (τ_x+j_x)/2 and (τ_x−j_x)/2. Dividing by the corresponding state masses gives finite positive rates. These currents exactly cancel the signal-flip divergence, and each fixed-x two-state branch has passive detailed-balanced rates for suitable energies. The total activity is A, and the device entropy production divided by r is v atanh(z); adding the learning-rate term gives equality in the work expression. An uncoupled bit handles the zero-information case.

For a fixed fair binary target, the posterior m(Z) is a sufficient statistic for every one-time decision about that target: states with the same posterior can be simulated from their conditional distribution without knowing the target. Consequently the constructed passive device and the original device with law ν have the same optimal risk for **every** such loss, including asymmetric losses, provided the branch/state readout and decoder are available. They are equivalent as one-time statistical experiments, but need not have the same temporal behavior, behavior–work joint law, response to intervention or implementation cost. This construction uses prepared reducible branches and does not model finite-time preparation. The next subsection extends it to a non-fair prior.

The temporal limitation can be demonstrated even when mean work and activity are matched. Let r = θ = 1 and compare direct bits (γ,η) = (1,1/2) and (3,1/3). Both have ηq = 1/4, so their stationary P(X,M) is identical. Add to each an independent, driven three-state ring H with uniform stationary law, forward rate u and reverse rate d. The ring has activity u+d and modeled work rate (u−d)log(u/d), using zero state energies and signed work ±log(u/d) per jump.

Choose each ring's rates so that **total** activity is 2 and total modeled work rate is 0.2. Such rates exist uniquely with u > d: writing u+d=c and t=(u−d)/c, the added work is 2ct atanh(t), which increases from zero to infinity. The first ring has approximately (u,d) = (0.891519,0.670981); the second has (0.405182,0.219818). Define the exact rates by the activity and work equations, not these rounded values. The full single-time joint law P(X,M,H), total mean activity and total mean modeled work are therefore the same.

Yet for target X_{t−1}, optimal current-state capacities are approximately 0.07613 and 0.02941, respectively. H is independent of the input history and adds no target information; the difference comes from the bits' different response rates. The rings deliberately add dissipation to match mean budgets, so this is an existence counterexample, not a resource-efficient design recommendation. It does not match joint work distributions or full implementation costs. It shows that the one-time posterior law plus mean resources is insufficient for a past-target decision.

#### Unequal signal-switching rates

The signed-posterior characterization also holds for an autonomous, asymmetric binary telegraph. Let +1 → −1 occur at rate λ₊ > 0 and −1 → +1 at λ₋ > 0. Put r = λ₊+λ₋ and m₀ = (λ₋−λ₊)/r, the stationary input mean. For a finite-support posterior law ν on (−1,1), the fair-prior condition is replaced by ∫m ν(dm) = m₀. Define

    v = ∫|m−m₀| ν(dm),
    L(ν) = ∫(m−m₀)[atanh(m)−atanh(m₀)] ν(dm).

Under the same finite-state, stationary, one-bath bipartite assumptions and budgets A > 0 and b = W_tot/(rθ), ν is achievable exactly when it is concentrated at m₀, or

    v > 0,    rv < 2A,    b ≥ L(ν)+v atanh(rv/(2A)).

Indeed, the signal-only probability divergence is −(r/2)x p(z)[m(z)−m₀], so its information flow is −rL(ν), and the same entropy–traffic proof supplies the lower bound. For equality, transport the positive deviations above m₀ to the negative deviations below m₀: a pair m_i > m₀ > m_j carrying mass t has state weights t/(m_i−m₀) and t/(m₀−m_j). Its conditional branch prior is the original non-fair prior. As in the symmetric construction, use net device current rxt/2 between the paired states at input x and a common current-to-traffic ratio rv/(2A). The resulting positive finite two-state rates admit passive energies. Summing branches yields the prescribed ν, activity A and work exactly equal to the displayed bound; posterior mass at m₀ uses a quiet branch. This construction includes the symmetric case when λ₊ = λ₋.

Thus every one-time decision problem about this fixed binary signal can again be evaluated from ν, including asymmetric losses and the non-fair prior. This does not extend the stationary result to a non-Markov input, feedback onto the input, temporal decision protocols or complete physical costs. Branch selection and readout remain idealized, and no novelty is claimed for the underlying information-flow or traffic inequalities.

A simpler, generally nonsharp consequence bounds normalized current-target MSE capacity without specifying ν. Let C = Var(m)/(1−m₀²). Since atanh′ ≥ 1, L(ν) ≥ Var(m) = (1−m₀²)C. Also |m−m₀| ≤ 1+|m₀|, so v ≥ (1−|m₀|)C. Monotonicity of the traffic term yields

    b ≥ (1−m₀²)C + (1−|m₀|)C · atanh[r(1−|m₀|)C/(2A)].

The atanh argument is below one for every feasible finite-work design. This is a necessary bound under the asymmetric stationary model, not a sharp frontier. At m₀ = 0 it is weaker than the fair-prior F(C) bound above. For the numerical example below it gives b ≥ 0.2773 while the exact modeled b is approximately 0.6450.

The check `python3 04_Experiments/tracking_bound.py` constructs a two-state example with λ₊ = 0.3, λ₋ = 0.7, m₀ = 0.4, posterior values 0.8 and −0.2, and A = 0.4. It independently solves the four-state stationary generator and checks the posterior, activity and signal work against this formula. Floating-point agreement is a check of this example, not an exhaustive verification of the proof.

The prior bias also changes the best low-work classification scaling. Suppose 0 < m₀ < 1 and A > 0 is fixed. Without observing the device, always guessing +1 gives error e₀ = (1−m₀)/2. For any posterior law, its optimal classification improvement is Δ = e₀−e = E[(-m)₊]. Define

    g(y) = (y−m₀)[atanh(y)−atanh(m₀)],
    K(m₀) = max_{−1<y<0} [−y/g(y)].

The ratio tends to zero at both endpoints and has a finite positive interior maximum. Pointwise, Δ ≤ K(m₀)L(ν) ≤ K(m₀)b. This bound is asymptotically sharp as b → 0⁺: put probability ε at a maximizing y < 0 and the rest at (m₀−εy)/(1−ε). Then Δ = ε(−y), L = εg(y)+O(ε²), and the activity term is O(ε²). The passive two-state construction realizes this law at the fixed activity budget, so the optimal improvement satisfies Δ/b → K(m₀). Reflecting the signal gives the corresponding result for m₀ < 0.

For the fair prior m₀ = 0, the exact classification frontier instead gives Δ ∼ ½√[b/(1+r/(2A))]. The two small-work asymptotics are not uniform as m₀ → 0. For m₀ = 0.4, numerical maximization gives K ≈ 0.59175 at y ≈ −0.36534; these decimals are illustrative, not certified. The sharp biased-prior construction permits rates to grow as b shrinks and excludes the cost of preparing and reading the device. This is not a hardware prediction or a bound for non-Markov signals.

For the fair-prior signal, there is also a finite-state reduction for K specified binary losses, including asymmetric losses, with finite attainable posterior Bayes risks. Given a finite-state device, let m_i be its signed posterior values, ρ_k(m_i) the kth loss's posterior risk, v = E|m| and R_k its Bayes risks. Solve the finite linear program

    minimize   Σ_i w_i m_i atanh(m_i)
    subject to w_i ≥ 0,  Σ_i w_i = 1,  Σ_i w_i m_i = 0,
               Σ_i w_i|m_i| = v,  Σ_i w_iρ_k(m_i) = R_k  for each k.

The original weights are feasible. A minimizing extreme point has at most K+3 nonzero weights. Greedily pairing its positive and negative posterior masses requires at most n₊+n₋−1 two-state branches, plus at most one zero-posterior state; this yields at most 2(K+2) states. The passive branch construction preserves all K specified Bayes risks and v (hence classification error), matches the original total resolved activity, and uses no more modeled work. For v = 0 an uncoupled bit can match positive activity with zero work; if activity is zero a frozen state suffices.

For K = 1 this gives at most six states. These are decision-specific reductions with free observation of a prepared branch label, not general equivalences of output laws, temporal dynamics, adaptive interactions, joint work fluctuations or implementation cost. The bounds are existential, not necessarily minimal, and do not imply that an optimum over an unlimited device class is attained.

For the asymmetric telegraph, replace the prior constraint by Σ_iw_i m_i = m₀, preserve v = Σ_iw_i|m_i−m₀|, and minimize Σ_iw_i(m_i−m₀)[atanh(m_i)−atanh(m₀)]. The same linear-program and transport arguments give at most 2(K+2) states while preserving the K chosen risks, the prior and modeled activity, with no more modeled work. Classification error is (1−E|m|)/2; if it is not among the K losses and must also be preserved, impose E|m| as one additional constraint, giving at most 2(K+3) states. For a fair prior this extra moment equals v and is already preserved. The same branch-preparation, readout and temporal limitations apply.

`python3 04_Experiments/tracking_bound.py` checks one four-to-three-magnitude example: it preserves E|m| and E|m|³, constructs the compressed branches at the same activity, and verifies that their modeled work decreases. This is a numerical illustration of the finite linear-program argument, not evidence of equivalence for other tasks.

#### General finite-state Markov signals

The work–activity inequality itself is not limited to binary inputs. Let X be an autonomous finite-state continuous-time Markov chain with irreducible generator Q and stationary distribution π, and let the finite-state device Z satisfy the same stationary bipartite, single-bath and resolved-channel assumptions. Write p_z for the row vector P(X=· | Z=z), and define

    ℓ = Σ_z P(z) [−(d/dt)D(p_z e^(tQ) || π)]_{t=0},
    V = Σ_z P(z) ||p_z Q||₁.

Here ℓ is the current-target information lost per unit time through signal jumps, equal at stationarity to the information gained through device jumps; V is the total absolute signal-induced joint-probability divergence. Relative-entropy contraction under the signal Markov semigroup gives ℓ ≥ 0 even if Q is not reversible. Irreducibility of Q ensures that positive-mass device states have full input support, so these finite-state derivatives are well defined.

If A is the total resolved device-jump rate and W is the mean signal-switch work plus work on resolved device channels, stationary energy balance and the same entropy–traffic argument give

    W/θ ≥ ℓ + V atanh[V/(2A)].

For V > 0, finite reversible fluxes require V < 2A; A = 0 forces V = ℓ = 0. To see the inequality, signal jumps leave P(z) fixed, so their contribution to the derivative of I(X;Z) is Σ_zP(z)(p_zQ)·log(p_z/π) = −ℓ. Stationarity makes the device-jump divergence cancel the signal divergence, giving total absolute device edge current at least V/2. The entropy–traffic inequality then supplies the second term. When X is the binary telegraph, ℓ/r and V/r reduce to the L(ν) and v above.

The inequality is sharp for every specified **finite posterior ensemble**. Let w_i > 0 sum to one, and let p_i be strictly positive posterior distributions with Σ_iw_i p_i = π. Set d_i^x = w_i(p_iQ)_x. For each input state x, Σ_i d_i^x = 0. Transport nonnegative currents from device states with d_i^x > 0 to states with d_i^x < 0, so their net device divergence is −d_i^x. Greedy transport suffices, and the sum of all absolute edge currents is V/2.

For A > V/2, put z = V/(2A). On each transported current j > 0 choose stationary forward and reverse fluxes (j/z+j)/2 and (j/z−j)/2, and divide by w_i p_i(x) and w_j p_j(x) to obtain positive finite device rates. Set all device-state energies to zero and assign each resolved forward transition work θ log(k_forward/k_reverse), with the opposite work on its reverse. This is a driven local-detailed-balance realization; it is not asserted to be passive. Its joint stationary law is P(x,i) = w_i p_i(x), its activity is A, and its device entropy production is V atanh(z). Stationary energy balance gives equality in the displayed work bound.

A passive realization is also possible. Choose the source–sink transport **greedily**, exhausting at least one endpoint at each step. Its undirected support is a forest for each fixed x. On a forest, the positive forward/reverse rate ratios determine state energies consistently: set E_j(x)−E_i(x) = −θ log[k_x(i→j)/k_x(j→i)] along each edge, choosing an arbitrary offset in each component. Set the extra device-channel work to zero. The potentials may differ with x; their changes at signal switches supply the modeled work. The stationary law, activity and device entropy production are unchanged, so the same work bound is attained. This construction allows the available transition graph and kinetic prefactors to depend on x and does not account for the physical mechanism that implements that dependence.

If the union of the device forests is disconnected, the same posterior ensemble and activity can be retained **exactly** while approaching the bound with an irreducible passive device. Suppose that union has K > 1 components. Choose a single input state x*, and add K−1 bridges connecting those components as a tree. Give every bridge equal stationary forward and reverse flux δ > 0, hence zero current and zero entropy production. Each bridge connects different components of the x*-forest, so the enlarged x*-graph remains a forest and its energy offsets can be chosen to satisfy the passive rate ratios. Leave the target joint law P(x,i) = w_i p_i(x) unchanged.

The bridges contribute 2δ(K−1) to activity. Choose δ small enough that A_main = A−2δ(K−1) > V/2, and use the main-forest current-to-traffic ratio V/(2A_main). The total activity is exactly A, the given joint law remains stationary, and the joint chain is irreducible because the input Q and union device graph are connected. Its modeled work divided by θ is ℓ+V atanh[V/(2A_main)], tending to the bound as δ → 0. Thus any work budget **strictly above** the bound admits an irreducible passive realization of the exact same one-time posterior ensemble. Equality may or may not be attainable irreducibly. No uniform mixing-time or positive minimum-rate guarantee follows from this approximation.

There is an exact finite-rate irreducibility criterion. For the **specified indexed joint law** P(x,i) = w_i p_i(x), form an undirected compatibility graph on the device indices: connect i and j if d_i^x d_j^x < 0 for at least one x. For V > 0 and A > V/2, an irreducible passive realization attains equality if and only if this graph is connected; disconnectedness rules out equality even with driven channels.

For necessity, equality in the divergence triangle inequality requires each nonzero device current at x to leave a state with d_i^x > 0 and enter one with d_j^x < 0. Equality in the strictly convex entropy–traffic inequality requires every positive-traffic channel to have the same nonzero current-to-traffic ratio, so there are no additional zero-current links. The device transition graph is therefore contained in the compatibility graph; joint irreducibility requires the latter to be connected. For sufficiency, at each x put S_x = Σ_i(d_i^x)₊ and send current j_ij^x = (d_i^x)₊(−d_j^x)₊/S_x along every source–sink edge when S_x > 0. These currents satisfy the required divergences and give exactly the compatibility graph as their union.

With the common ratio z = V/(2A), even a cyclic fixed-input graph admits passive energies. Write P_i = P(x,i) and s_i = sign(d_i^x), and set E_i(x) = −θ log P_i + θ atanh(z)s_i for states with d_i^x ≠ 0; assign arbitrary energies to zero-divergence states, which have no device edges at that x. For each source–sink edge, the resulting energy difference gives exactly the constructed forward/reverse rate ratio. Hence the connected product-transport realization is passive and irreducible, with equality. The autonomous input supplies the modeled work at its switches.

The criterion concerns the indexed law; duplicated posterior vectors can be merged if only the posterior ensemble matters. Neither exact attainment nor the passive approximation includes input-generation, topology-control or readout cost.

For a fixed informative posterior ensemble, the resource frontier can be written in either direction. Put w = W/θ. For A > V/2,

    w_min(A) = ℓ + V atanh[V/(2A)].

Conversely, if w > ℓ, the least activity compatible with the ensemble is

    A_min(w) = V / {2 tanh[(w−ℓ)/V]}.

No finite activity suffices for w ≤ ℓ. The work frontier is strictly decreasing and convex: its first and second derivatives with respect to A are −2V²/(4A²−V²) and 16AV²/(4A²−V²)². As w ↓ ℓ, A_min ∼ V²/[2(w−ℓ)]; as w → ∞, A_min ↓ V/2. The passive construction attains the finite interior boundary when reducible devices are allowed. With irreducibility required, it is attained when the indexed compatibility graph is connected and otherwise is an infimum approached with activity slack. For V = 0 the posterior ensemble is uninformative and zero modeled work and activity are feasible. These are limits of the stated stationary model, not physical total-energy or speed limits.

#### Coarsening and the ideal resource frontier

The sharp frontier respects one-time statistical coarsening. Suppose a finite readout O is obtained from Z by a target-independent randomized map, so X → Z → O. For each output, its posterior vector is the conditional mean of the original posterior vectors: p_O = E[p_Z | O]. Both components of the frontier obey Jensen's inequality:

    ℓ_O ≤ ℓ_Z,    V_O ≤ V_Z.

Convexity of p ↦ ||pQ||₁ gives the second inequality. For the first, put u_x = p_x/π_x. Stationarity of π gives

    ℓ(p) = Σ_{x≠y} π_x Q_xy [u_x log(u_x/u_y)−u_x+u_y].

Each bracket is a convex relative-entropy perspective in (u_x,u_y), so ℓ(p) is convex even when Q is nonreversible. Since V atanh[V/(2A)] increases with V on 0 ≤ V < 2A, the minimum modeled work at fixed activity A cannot increase when the one-time experiment is coarsened. The passive construction realizes the coarser finite posterior ensemble at that minimum, subject to the same attainability qualifications.

For an irreducible Q the decrease is **strict** whenever a positive-probability output of O merges distinct posterior vectors. Equality in the convexity of u log(u/v)−u+v requires the pairs (u_x,u_y) to have the same ratio across the merged posteriors for every directed edge with Q_xy > 0. Irreducibility propagates these ratios through the input graph, so the posterior vectors differ only by a common scale; normalization forces them to be identical. Thus ℓ is strictly convex on the interior simplex. Conversely, if the original posterior is a function of O almost surely, both ℓ and V, and hence the frontier, are unchanged. This equality criterion concerns information about the current input, not preservation of every physical state of Z.

This is a comparison between **optimized model realizations**. It does not say that physically attaching a postprocessor is free, that a particular implementation's actual work decreases, or that temporal, intervention or joint work laws are preserved. It connects statistical decision coarsening to the declared physical boundary without claiming a general implementation-cost theorem.

There is a sharper state-count consequence for a **specified finite-action task**. Suppose the action set has L elements and each device state z admits a Bayes-optimal action a(z). Let O = a(Z). This deterministic coarsening preserves the task's optimal risk: acting on O attains the original optimum, while a coarser observation cannot improve it. The passive realization of O needs at most L device states and uses no more modeled work or activity than the original device. If O is constant, a frozen state with zero activity suffices. In particular, a d-class zero–one classification task admits such a realization with at most d states.

If the action mapping merges distinct posteriors with positive probability, the minimum modeled work at the same finite activity is strictly lower than for the original experiment, and hence strictly below the original device's actual modeled work. This is a **single-task, one-time** conclusion: it need not preserve another loss, future decisions, or any temporal behavior. Selecting and reading the action, constructing the device and generating its signal are not assigned physical costs here. Irreducible attainment is subject to the compatibility-graph criterion above.

If V = 0, irreducibility of Q implies p_i = π for every positive-weight i; an input-independent reversible auxiliary can supply any desired activity at zero work. Thus a finite posterior ensemble is achievable under finite work budget W and activity budget A exactly when the displayed inequality holds, with V < 2A for V > 0. The posterior vector is sufficient for every one-time decision about X under the fixed prior π, so this characterizes static decision experiments in this model class. It does not give a scalar performance frontier for an arbitrary loss or preserve temporal and resource trajectories. The modeled signal or channel work is included in W, but the controller, input generation and readout are not modeled. No novelty is claimed for the underlying information-flow, transport or traffic inequalities.

This also gives a finite state-count reduction for a chosen set of tasks. Let the signal have d ≥ 2 states, and fix K one-time losses with finite attainable posterior risks ρ_k(p). Starting with any finite-state device, keep its finite posterior vectors p_i and solve the linear program over new weights w_i that minimizes Σ_iw_iℓ(p_i), while preserving their weighted prior π, the value V = Σ_iw_i||p_iQ||₁, and the K expected risks. Normalization is included in the prior constraint. The original weights are feasible; an optimal extreme point has at most d+K+1 nonzero weights, because there are at most that many independent equalities.

The forest construction realizes this reduced posterior ensemble with a passive device of at most d+K+1 states, the original total activity and no greater modeled work. It preserves the K selected Bayes risks and input prior, not all tasks unless their posterior risks are included. For V = 0, an input-independent reversible auxiliary with at most two states suffices to match positive activity. This is a static, decision-specific existence result; it is not a temporal, intervention-preserving or full-device-cost abstraction.

For K tasks with finite action counts L₁,…,L_K, there is also a simultaneous **action-tuple compression**. At each original state, select a Bayes-optimal action for each task and retain only the tuple of those actions. Each task can recover its chosen action from the tuple; because the tuple is a coarsening, its optimal risk is exactly the original risk for every task. Its passive realization uses at most ∏ₖLₖ states and no more modeled work or activity. Comparing this construction with the separate linear-program construction gives a realization with at most min{∏ₖLₖ, d+K+1} states. The two constructions need not preserve the same intermediate quantities. Strict improvement of the optimized work frontier follows when the tuple merges distinct posteriors with positive probability; otherwise strictness is not implied. These are simultaneous one-time task guarantees, not preservation of sequential policies or physical readout costs.

#### Convex benchmark for finite-action design

Related prior work explicitly applies decision theory and dynamical-activity bounds to thermodynamic Markov systems; its trajectory-classification and minimax problem differs from the present stationary-state Bayesian design problem. See the scoped reading of [Hasegawa 2026](../01_Literature/Hasegawa%202026.md). No originality conclusion follows from this comparison.

This compression turns the ideal one-time design problem into a finite-dimensional **convex optimization problem**, without first choosing a device topology. Fix A > 0, task loss c(x,a), and acceptable expected loss R. Let uₓₐ ≥ 0 be the stationary joint mass of input state x and the action a reported by the device. Require

    Σₐ uₓₐ = πₓ   for each x,        Σₓ,ₐ uₓₐ c(x,a) ≤ R.

For each action column uₐ, write (uₐQ)ᵧ = Σₓuₓₐqₓᵧ and define

    V(u) = Σₐ ||uₐQ||₁,
    D(u) = Σₐ Σₓ≠ᵧ πₓqₓᵧ φ(uₓₐ/πₓ, uᵧₐ/πᵧ),
    φ(s,t) = s log(s/t) − s + t.

Use the standard lower-semicontinuous extension of φ: φ(0,t)=t, φ(0,0)=0 and φ(s,0)=+∞ for s>0. For an irreducible Q, a nonzero column with a zero coordinate has D=+∞. The zero column contributes zero. With g_A(v)=v atanh(v/(2A)) for 0≤v<2A and g_A(v)=+∞ for v≥2A, the exact **ideal infimum** of modeled work at activity budget A is

    W*(R,A)/θ = inf_u { D(u) + g_A(V(u)) : u satisfies the two constraints }.

An empty feasible set or a target attainable only at infinite modeled work has value +∞. Here D is the weighted signal-induced relative-entropy dissipation ℓ of the action posteriors: the linear terms in φ cancel by πQ=0. The perspective φ is jointly convex, V is convex, and g_A is convex and nondecreasing; consequently the displayed program is convex. The same formulation covers several finite-action tasks by indexing a by action tuples and imposing one linear loss constraint per task.

For the lower bound, replace any device output by its chosen optimal action or action tuple; the task risks are preserved and the ideal frontier cannot increase under coarsening. Conversely, every finite-valued feasible u specifies a finite interior posterior ensemble. The passive construction above realizes it within the activity budget at its objective work, except where the stated irreducibility condition permits only an approaching sequence. Thus this is an equality of infima, not a claim that every optimum is attained by a finite-rate irreducible device. At A=0, only the prior posterior is possible: the infimum is zero if a constant action satisfies the loss constraint and +∞ otherwise. This result concerns the declared ideal work and activity only; source generation, readout, switching control, construction, and temporal decisions are excluded. It provides a comparison baseline for concrete implementations, not a demonstrated universal physical optimum or a novelty claim.

The nonreversible three-state example in `markov_posterior_forest.py` independently evaluates this action-mass objective, verifies it against constructed physical work, and checks a convex mixture. Those numerical checks do not establish the optimization or the general proof.

The formulation also constrains the **shape of ideal trade-offs**. On A>0, g_A(v) is the perspective A h(v/A) of the convex nondecreasing function h(t)=t atanh(t/2), extended by +∞ outside 0≤t<2. Therefore g_A(V(u)) is jointly convex in u and A. Partial minimization shows that W*(R,A), as an extended-value function, is jointly convex and nonincreasing in the allowed loss R and activity A. Likewise, the infimum of loss under work and activity budgets is jointly convex and nonincreasing in those budgets, on its feasible domain. The same statement holds with a vector of allowed losses. For example, for 0≤s≤1,

    W*(sR₁+(1−s)R₂, sA₁+(1−s)A₂)
        ≤ sW*(R₁,A₁) + (1−s)W*(R₂,A₂).

This is an ideal design benchmark: the optimization can select different rates and passive architectures, and its resource boundary excludes the physical costs already listed. It does not assert convexity for a restricted topology, discrete component choices, or complete implementation costs. Boundary points may be infima rather than attainable devices; A=0 uses the separate convention above.

#### Accuracy limit from activity alone

The same formulation gives an exactly solvable *linear-program characterization* of the best one-time accuracy when the finite work budget is allowed to grow without bound. For A>0, minimize Σₓ,ₐuₓₐc(x,a) subject to u≥0, Σₐuₓₐ=πₓ, and V(u)≤2A. Absolute-value epigraph variables make the last constraint linear. Its value is both the infimum of loss over finite-work devices at activity budget A and the limit of the optimal loss as the work budget tends to infinity.

Necessity is the traffic inequality. For the converse, given any feasible u with L actions, let u^εₓₐ=(1−ε)uₓₐ+επₓ/L. The prior is unchanged, all entries are positive, and V(u^ε)=(1−ε)V(u)<2A. The passive construction realizes each u^ε with finite modeled work, while its loss tends to that of u. Thus an LP endpoint may be a limit rather than a finite-work operating point. At A=0, use the prior-optimal constant action instead; frozen correlated states are incompatible with an autonomous irreducible stationary signal.

For a fair binary telegraph with correlation decay rate r and zero–one classification, V=r E|m| and the optimal error is (1−E|m|)/2. The activity-only limit is therefore max{0, 1/2−A/r}. This recovers the binary result and shows how to compute its multi-state, task-specific analogue. It is not a bound on complete physical implementation costs or on temporal tasks.

The inverse problem has a sharp finite-work feasibility test. Let R_perf=Σₓπₓ minₐc(x,a) be the loss with perfect input knowledge, and R_prior=minₐΣₓπₓc(x,a) the best constant-action loss. For R_perf<R<R_prior, define the LP value

    A_min(R) = ½ min { V(u) : u≥0, Σₐuₓₐ=πₓ, Σₓ,ₐuₓₐc(x,a)≤R }.

Then 0<A_min(R)<∞, and a finite-work device in the declared model can meet loss R with activity budget A **if and only if A>A_min(R)**. Necessity includes strictness: informative finite-work devices require V<2A. For sufficiency, start from an LP minimizer with V<2A. Mix slightly with a perfect-information action assignment to make the loss strictly below R while retaining activity slack, then slightly with the independent full-support matrix πₓ/L. The resulting posterior ensemble is interior, still has loss below R and V<2A, and is realizable with finite work by the passive construction.

If R≥R_prior, a constant action works with zero work and activity. If R<R_perf, no decision rule can meet the target. At R=R_perf, finite work is possible exactly when one action is optimal for every signal state, in which case R_perf=R_prior and a constant action already suffices. Otherwise perfect loss requires a boundary posterior and is unattainable at finite work. These threshold statements rely on finite actions and losses, finite device rates, and the same stationary autonomous input and ideal resource boundary.

#### Closed-form multi-state classification frontier

For an explicit multi-state benchmark, let the input have d≥2 states, uniform stationary distribution, and transition rate k>0 from each state to every other state. Classify the current state using zero–one loss. Define the normalized accuracy advantage t∈[0,1] by

    R = (d−1)(1−t)/d.

For 0<t<1 and activity budget A>k(d−1)t, the exact minimum modeled work is attained by a finite-rate passive irreducible device and equals

    W*(R,A)/θ = k(d−1)t log[(1+(d−1)t)/(1−t)]
                   + 2k(d−1)t atanh[k(d−1)t/A].

At t=0 a constant action has zero work and activity. For positive t, finite work is impossible when A≤k(d−1)t; perfect classification t=1 also requires infinite work. The formula also applies to an allowed error R: any better accuracy requires a larger t and strictly more work at fixed A.

To see optimality, jointly permute input and action labels and average the action-mass matrix over all permutations. The prior, generator and classification loss are unchanged, while convexity cannot increase the objective. The resulting channel is uₓₐ=(1−t)/d²+t 1{x=a}/d. Its signal dissipation is the logarithmic term above and V=2k(d−1)t; substituting in the general frontier gives the expression. Its compatibility graph is complete for 0<t<1, so the passive construction attains it irreducibly. This extends the fair binary formula within the same ideal boundary, without asserting novelty or a universal implementation cost.

One explicit realization uses device states a=1,…,d and energy E(x,a)=−θJ 1{x=a}. Put z=k(d−1)t/A and

    J = log[(1+(d−1)t)/(1−t)] + 2 atanh(z),
    α = ktd(1/z+1)/[2(1−t)],
    β = ktd(1/z−1)/[2(1+(d−1)t)].

For fixed input x, allow transitions from any mismatched state a≠x to the matched state x at rate α, and the reverse at rate β; other device transitions have zero rate. Since α/β=e^J, these transitions satisfy detailed balance for the specified energy at temperature θ. Combined with the input jumps, the joint process is irreducible and has stationary law u above; its device activity is A and the mean input-switch work is θk(d−1)tJ. It therefore attains the displayed frontier. The externally maintained input, input-dependent transition topology and its control remain idealized and their costs are excluded.

Consequently the best limiting error at activity A, as work grows, is max{0,(d−1)/d−A/(dk)}. For 0<A<k(d−1), reaching this limiting error requires unbounded work; zero error also remains unattainable at finite work. At A=0 the constant-action baseline is attained. For d=2 the signal correlation decay rate is r=2k, recovering max{0,1/2−A/r}.

`markov_posterior_forest.py` constructs and solves a three-state passive example and checks its stationary law, activity and work against the formula. This finite numerical example complements the symmetry argument; it is not empirical hardware validation.

The frontier also gives sharp limiting behavior. Let c₀=k(d−1), w=W/θ, and R(w,A) be the optimal error at positive fixed A. At small w,

    (d−1)/d − R(w,A)
       = (d−1)/d · sqrt[w/{c₀(d+2c₀/A)}] + o(sqrt(w)).

For large w let R∞=max{0,(d−1)/d−A/(dk)} and Δ=R(w,A)−R∞. Then Δ>0 for finite w, and

    lim_{w→∞} −log(Δ)/w = 1/A        if 0<A<c₀,
                            1/(2c₀)   if A=c₀,
                            1/c₀      if A>c₀.

Below the threshold the activity term alone diverges as the LP limit is approached; above it the signal-dissipation term alone diverges as the error tends to zero. At the threshold both diverge, producing the distinct middle exponent. These are fixed-A asymptotics: convergence is not uniform as A approaches c₀, so the three expressions cannot be interchanged with that limit. They describe ideal modeled resources, not practical device scaling.

The explicit rates show what the high-work limit demands physically. If 0<A<c₀, then t→A/c₀<1, α tends to a finite positive value, β→0, and the energy gap θJ diverges. If A≥c₀, then t→1 and α diverges; β tends to zero at A=c₀ and to a positive finite limit for A>c₀. The energy gap diverges in both cases. Thus every interior operating point has finite rates and energy, but the limiting frontier cannot be assumed achievable with a fixed upper rate or energy-gap bound. These statements concern the displayed realization; other architectures require their own constraints and analysis.

For example, put r=dk and impose the engineering restriction α≤K on this realization's mismatch-to-match transition rate. Since z<1, its rate formula gives α>rt/(1−t), hence t<K/(K+r) and R>(d−1)r/[d(K+r)] for t>0. A closely related floor holds much more generally:

**Per-state rate-cap bound.** Consider any stationary finite-state bipartite device, with arbitrary topology and driving, observing the same autonomous symmetric d-state signal. Its decoder a(Z) is a fixed function of device state and has no direct input access. Suppose the total device exit rate is at most K whenever a(Z)≠X. Then its current-state classification error satisfies

    R ≥ k(d−1)/(dk+K).

To prove it, let p=Pr[a(Z)=X]. Input jumps contribute k(1−dp) to the stationary derivative of p. Device jumps can increase correctness only in an incorrect state, where the increase rate is at most K, so their contribution is at most K(1−p). Therefore 0≤k(1−dp)+K(1−p), which gives the result. The rate bound may be imposed only on joint states of positive stationary probability. It is a per-state transition-rate cap, not an average-activity or work bound; it applies to the current target and fixed decoder, not automatically to temporal observations or input-dependent readout.

The floor is sharp as an infimum for K>0. Use d device states; when incorrect, jump directly to the matching state at rate K, and when correct jump to each mismatched state at rate β>0. Then p=(k+K)/[dk+K+(d−1)β], approaching the bound as β→0. For each β>0, the channels satisfy detailed balance at fixed input with matching state lower in energy by θ log(K/β), and the joint process is irreducible. The limiting one-way model attains equality as a Markov chain but has infinite affinity; finite thermodynamic work is not implied at that limit. For K=0, the constant-action baseline attains the bound. Source generation and readout costs remain excluded.

For any irreducible autonomous finite-state signal generator Q, the same argument supplies a task-specific **linear-program lower bound** without symmetry. Let uₓₐ=Pr(X=x,a(Z)=a), e=Σₓ≠ₐuₓₐ, and πQ=0. Every admissible device must obey

    uₓₐ ≥ 0,    Σₐuₓₐ=πₓ,    Σₓ,ₐuₓₐqₓₐ + K e ≥ 0,

where qₓₓ is the negative diagonal of Q. Minimizing e subject to these linear constraints gives a valid error lower bound; it is a relaxation and is not claimed tight for a general Q. A simpler explicit consequence is

    R ≥ λ_min/(λ_min + q_max + K),
    λ_min = minₓ(−qₓₓ),    q_max = maxₓ≠ₐ qₓₐ.

Indeed, the input contribution is at most −λ_min(1−e)+q_max e. This recovers the sharp symmetric formula when all off-diagonal rates equal k. The same per-incorrect-state cap and observation restrictions apply; a cap only on expected activity is insufficient for this derivation.

The rate argument also extends beyond classification. Let c(x,a) be any finite loss on finite signal and action sets, c_min(x)=minₐc(x,a), and let a(Z) be a fixed input-blind decoder. Suppose the device's total exit rate is at most K whenever c(X,a(Z))>c_min(X). Write cₐ(x)=c(x,a) and (Qcₐ)(x)=Σᵧqₓᵧc(y,a). Stationarity implies the linear constraint

    Σₓ,ₐuₓₐ(Qcₐ)(x) ≤ K Σₓ,ₐuₓₐ[c(x,a)−c_min(x)].

The proof is pointwise: a device jump cannot decrease the loss by more than its current gap above c_min(x), so the device generator contributes at least minus K times that gap; at an already optimal action it cannot decrease the loss at all. Minimize Σuₓₐc(x,a) subject to this constraint, u≥0 and row sums π to obtain an architecture-independent LP lower bound under the rate cap. It need not be tight. Zero–one classification has (Qcₐ)(x)=−qₓₐ and gap 1{x≠a}, recovering the preceding LP. This result uses stationary finite-state jump dynamics and does not impose or estimate a work budget.

#### Exact rate-only design by stationary flows

If the stronger cap K applies to the **total device exit rate in every joint state**, not only suboptimal states, an exact design benchmark follows for any finite-action one-time task. Let fₓₐᵦ≥0, a≠b, be the stationary rate of device transitions changing the decoded action from a to b while X=x. Minimize Σₓ,ₐuₓₐc(x,a) over nonnegative u and f subject to

    Σₐuₓₐ = πₓ,
    Σᵧuᵧₐqᵧₓ + Σᵦ≠ₐ(fₓᵦₐ−fₓₐᵦ) = 0       for every x,a,
    Σᵦ≠ₐ fₓₐᵦ ≤ K uₓₐ                         for every x,a.

This is a finite linear program. Its value is the **exact infimum** of the task loss over stationary finite-state devices with the stated uniform cap, fixed input-blind current-state decoding and arbitrary finite driving; there is no work budget. Hidden device states cannot improve the infimum: aggregate their stationary masses and action-changing fluxes to obtain a feasible LP point. Conversely, for positive u, rates fₓₐᵦ/uₓₐ implement the prescribed action dynamics, and the flow equations give their stationary joint law. Action-preserving hidden jumps were omitted, so their omission cannot violate the cap.

The use of occupation measures and linear programs is established in continuous-time Markov decision processes; see, for example, [Wei and Chen 2014](https://arxiv.org/abs/1408.5497), whose abstract treats a different finite-horizon control setting. The specific stationary physical interpretation and the work constraints below require their own argument; no originality conclusion is implied by this citation.

An optimum can lie on a boundary or have one-way action fluxes. For K>0 and L>1 actions, mix any feasible solution with weight ε of the independent uniform action law u⁰ₓₐ=πₓ/L and zero action flux. Then add the same small flux δπₓ/L in each direction between each action pair at fixed x, taking 0<δ≤εK/(L−1). Balance is preserved, every u and paired flux is positive, and the cap still holds. The resulting finite-rate joint process is irreducible; its loss tends to the LP value as ε→0. Finite transition affinities can be supplied by resolved driving channels, which may require work: the LP does **not** bound that work or establish passivity. With K=0 the best constant action is optimal; L=1 is trivial. Input generation, driving, observation and decoding costs are outside this rate-only comparison.

#### Combining work, activity and a rate cap

The stationary-flow representation also gives a joint **convex** benchmark when the modeled work is charged. Retain the preceding balance, prior and uniform rate-cap constraints, add Σₓ,ₐ≠ᵦfₓₐᵦ≤A and Σₓ,ₐuₓₐc(x,a)≤R, and minimize

    W/θ = D(u) + Φ(f),
    Φ(f) = Σₓ Σₐ≠ᵦ fₓₐᵦ log[fₓₐᵦ/fₓᵦₐ],

where D(u) is the signal-dissipation function in the finite-action benchmark above. Use 0 log(0/0)=0 and assign +∞ if a positive flux has zero reverse flux. The directed sum Φ counts both directions, equivalently one net-current times log flux ratio per undirected edge. Joint convexity of relative-entropy perspectives makes D+Φ convex in (u,f), while all constraints are linear.

Under the same single-temperature, stationary bipartite boundary and allowing prescribed stationary distributions of reducible devices, this program gives the exact ideal work infimum. Necessity follows by coarsening hidden device states to their chosen actions: signal dissipation cannot increase under coarsening, and log-sum cannot increase device entropy production when channels and states are aggregated; action-preserving transitions may be discarded. Conversely, finite D and irreducible Q make each action column either zero or strictly positive in every input state; finite Φ pairs every positive flux with a positive reverse. Remove zero columns and set rates kₓₐᵦ=fₓₐᵦ/uₓₐ. With zero state energies and resolved channel work θ log(kₓₐᵦ/kₓᵦₐ), their stationary joint law and both rate budgets are exactly those specified, and mean work equals θ(D+Φ). Driven cycles are permitted. Thus hidden states cannot improve this ideal one-time work–activity–rate trade-off.

For irreducible devices, the boundary requires care: adding small bridging flux can increase the loss. If A,K>0 and a finite-objective feasible point has loss **strictly below** R, mix toward it and then apply the bridging construction above, choosing the added flux small enough to preserve both budgets and loss≤R. This approaches the same infimum with irreducible, finite-affinity devices. At a boundary target without such slack, irreducible attainability or equality of infima requires separate analysis; relaxing the loss is not the same guarantee. As elsewhere, the result excludes input generation and the physical cost of the decoder and controls, and it does not preserve temporal tasks or claim passivity of driven cycles.

For the symmetric d-state classification problem above, this joint-resource program has a closed form. Fix 0<t<1 and let

    u₊ = [1+(d−1)t]/d²,  u₋ = (1−t)/d²,  j = kt/d,
    B = min{ [A/(d(d−1))−j]/2,  K u₋−j,  K u₊/(d−1) }.

Finite-work feasibility requires B>0, equivalently A>2k(d−1)t and K>dk t/(1−t). In that case the exact minimum is

    W*/θ = k(d−1)t log[(1+(d−1)t)/(1−t)]
              + d(d−1)j log[(j+B)/B].

Each of the d(d−1) input-conditioned mismatch-to-match edges carries forward stationary flux j+B and reverse flux B. The three terms defining B enforce, respectively, mean activity, mismatch-state exit rate and match-state total exit rate. The resulting rates are finite and positive, satisfy the cap and detailed balance at fixed input, and yield an irreducible joint device. For t=0, a constant action has zero modeled work and activity.

For the proof, average any feasible action masses and fluxes over simultaneous permutations of input and action labels. Convexity cannot increase work and the accuracy and constraints are preserved. At fixed input, symmetry makes mismatch-to-mismatch fluxes equal in opposite directions; removing them leaves balance unchanged and saves resources. The remaining edge fluxes have net j and the indicated bounds. Their entropy-production term strictly decreases with reverse flux, so the largest admissible B is optimal. An allowed error uses its smallest required t: mixing with an independent uniform zero-flux action reduces t without increasing any budget or work. This establishes optimality even against finite hidden-state devices within the same ideal boundary, not against systems with different resource or observation models.

There is also a conditional large-alphabet comparison. Fix the input relaxation rate r=dk, normalized activity a=A/r, and accuracy advantage t∈(0,1) as d grows. Then the classification accuracy tends to t, and

    lim_{d→∞} W*/(rθ log d) = t    if a>t,
                                 2t   if a=t.

If a<t, finite-work feasibility fails once d is sufficiently large. The extra factor at a=t occurs because the activity ratio itself approaches its singular boundary as d grows. This limit is nonuniform near a=t and assumes the complete symmetric signal, the same ideal energy boundary and a state count that grows with d; it is not a universal cost of multiclass computation.

The repository check `python3 04_Experiments/tracking_bound.py` independently solves six-state joint generators with a nonreversible three-state signal: first for a passive binary device, then for a device constructed to saturate the bound for a prescribed posterior ensemble. It checks both driven and passive energy assignments for the latter rates. `python3 04_Experiments/markov_posterior_forest.py` additionally checks passive forests, reversible bridges and a cyclic compatibility graph. These floating-point examples check the implementation and the nonreversible case; they are not a substitute for the derivation.

#### A family connecting the two losses

The same construction extends to posterior scores S_κ = E|m|^κ for every 1 < κ ≤ 2. For fixed finite budgets b ≥ 0 and A > 0, the exact achievable pairs (S_κ,v), allowing reducible stationary devices, are (0,0) and those satisfying

    0 < S_κ < v ≤ S_κ^(1/κ),    rv < 2A,
    b ≥ v[atanh((S_κ/v)^(1/(κ−1))) + atanh(rv/(2A))].

To derive the first term, tilt the stationary law by |m|/v. Under that law, E[|m|^(κ−1)] = S_κ/v. Since t ↦ atanh(t^(1/(κ−1))) is convex and increasing for 1 < κ ≤ 2, Jensen's inequality gives the bound. The gated bit with posterior magnitude a = (S_κ/v)^(1/(κ−1)) and active fraction p = v/a attains it together with the traffic bound. The domain ensures 0 < p ≤ 1 and finite coupling. At κ = 2 this is the MSE region above; the κ = 1 classification endpoint is handled separately.

These scores correspond to a family of explicit decision losses, rather than an assumed universal metric. For action d ∈ [−1,1] and target z ∈ {−1,+1}, define

    ℓ_κ(d,z) = 1 + (κ−1)|d|^κ − κz sign(d)|d|^(κ−1),

with sign(0) = 0. Its Bayes-optimal action is d = m and its Bayes risk is 1−S_κ. At κ = 2 this is the ordinary squared error; the limiting κ = 1 sign decision gives twice the classification error. This family does not cover arbitrary losses, multivalued targets or histories. All resource, irreducibility and finite-time qualifications above remain.

For each fixed score S_κ ∈ (0,1), the work-optimal architecture also has a calculable activity threshold. Put a = S_κ^(1/κ), and let z_κ ∈ (0,1) solve

    atanh(z_κ) + z_κ/(1−z_κ²)
      = a/[(κ−1)(1−a²)] − atanh(a).

The right-hand side is positive, and the left-hand side increases from zero to infinity. Differentiating the strictly convex objective in v shows that the direct bit is optimal exactly when A ≥ ra/(2z_κ), with equality included. For rS_κ/2 < A < ra/(2z_κ), a nontrivial gate is optimal in the prepared-mixture class; A ≤ rS_κ/2 is infeasible at finite work. At κ = 2 this recovers the squared-error threshold derived below. For fixed a, as κ ↓ 1 the threshold tends to ra/2, the strict activity-feasibility limit, consistent with direct-bit optimality for classification. These are ideal stationary model results; no physical switching, preparation or observation costs are added by varying κ.

The small-score limit makes the loss dependence especially clear. For each **fixed** 1 < κ < 2, expansion at a = S_κ^(1/κ) → 0 gives z_κ = [(2−κ)/(2(κ−1))]a + O(a³), and therefore

    A_crit/r → (κ−1)/(2−κ).

At κ = 2, instead, A_crit/r diverges as 3/(2S₂). Thus, for any fixed finite activity, squared-error tracking eventually favors the gated regime as its required score becomes small; for an intermediate exponent the limiting threshold is finite. This expansion is not uniform as κ approaches 2, where its linear and cubic terms compete. It concerns optimal work within the stated model, not a universal distinction between physical substrates.

#### Irreducible approximation

For an interior mixture 0 < p < 1, the same frontier is a **supremum** even if the finite-state passive device is required to be irreducible. Put ℓ = atanh(η). Add gate transitions, with δ,α,β > 0,

    k_x(0→m) = δα exp(ℓxm/2),
    k_x(m→0) = δβ exp(−ℓxm/2),      m ∈ {−1,+1}.

Use E_m = −θℓxm and E₀ = θ log(α/β). These rates satisfy local detailed balance at each fixed x. For every δ > 0 the joint finite chain is irreducible. Let δ → 0 with the active bit's γ and η fixed. In the quiet and active blocks the limiting conditional stationary laws are those used above. Averaging gate transitions over them gives quiet-to-active and active-to-quiet rates proportional to

    2α cosh(ℓ/2),     β[cosh(ℓ/2)−a sinh(ℓ/2)].

Choosing α/β = p[1−a tanh(ℓ/2)]/[2(1−p)] makes the limiting active mass p. Stationary gate-flux balance, together with the unique stationary law within each block, then shows that the full stationary law, capacity, work and activity converge to those of the gated mixture. At p = 1 the ordinary bit already realizes the endpoint.

For positive work and activity budgets, choose a capacity slightly below the gated frontier and a slightly smaller activity budget, leaving strict slack in both resources; sufficiently small δ then gives an admissible irreducible device. The confidence-optimized value is continuous and strictly increasing in C: scaling C by t² and a feasible v by t, for 0 < t < 1, strictly reduces the objective. Thus these irreducible designs approach the same optimal capacity. The mixing time grows without bound as δ → 0. Neither preparation and readout costs nor finite-time operation are included in this stationary supremum.

The slow mixing has a quantitative lower bound. Start the device in its quiet state, and let p_δ be its stationary active-branch probability. Its total quiet-to-active rate is the input-independent constant δu, where u = 2α cosh(ℓ/2). Hence the probability of being active at time T is at most 1−e^(−δuT), and its total-variation distance from stationarity is at least p_δ−(1−e^(−δuT)). For any 0 < ε < p_δ, attaining distance at most ε therefore requires

    T ≥ −log(1−p_δ+ε)/(δu).

For a fixed interior mixture p_δ → p > 0, choosing ε = p/4 gives an Ω(1/δ) worst-initial-state mixing-time lower bound. This establishes a time cost for this frontier-approaching family, not an initialization-energy or measurement-cost lower bound, and it does not rule out other devices with different finite-time behavior.

The equality conditions determine when the frontier is attained. If its unique minimizing v is the included endpoint √C, the ordinary passive bit above attains it with finite rates. If the minimizer has v < √C, **no finite-rate irreducible device in the stated class can attain it**, although irreducible devices approach it. Equality in the tilted Jensen step would require |m| to be either 0 or a fixed positive value, with both occurring. At a quiet state m = 0, the signal-flip divergence vanishes. Equality in the divergence triangle inequality then forces every resolved device current incident to that state to vanish. Irreducibility nevertheless requires a positive-traffic device edge connecting the quiet and informative sets. Positive capacity also requires a nonzero-current edge. The entropy–traffic Jensen inequality is then strict because x atanh(x) is strictly convex and the normalized currents are not all equal. This contradicts equality. The argument covers resolved reversible channels and allowed external driving; it does not assign a cost to slow mixing.

Rate restrictions can turn that nonattainment into a positive design gap. Fix a finite state count, an allowed connected device-transition graph, r and θ. Let K be a compact set of models on that graph with each allowed resolved rate in [k_min,k_max], 0 < k_min ≤ k_max < ∞, and bounded thermodynamic labels. For a specified C₀ > 0 and A₀ > 0, suppose K contains at least one device with C = C₀ and A ≤ A₀, and suppose the ideal confidence optimizer at (C₀,A₀) is interior. Then some ε > 0 exists such that every such device has

    b ≥ B_A₀(C₀) + ε,

where B_A₀(C₀) is the ideal one-variable frontier. The joint chains are irreducible; their stationary laws, C, A and b vary continuously over K. The exact-capacity feasible set is therefore compact. If a feasible device uses A < A₀, its work bound is strictly larger because the scalar frontier decreases strictly with activity. If it uses A = A₀, interior nonattainment makes the inequality strict. A continuous positive excess has a positive minimum on the compact feasible set.

This result is nonquantitative and requires exact C = C₀ and a nonempty feasible set. It does not yield a uniform gap if the state count grows, allowed rates can vanish or diverge, or the allowed graph changes. An actual design comparison would still need justified values for K and the omitted physical costs.

The optimal architecture changes at an explicit activity threshold. Fix 0 < C < 1 and write a = √C. Let z_c ∈ (0,a) be the unique solution of

    atanh(z_c) + z_c/(1−z_c²) = a/(1−a²) − atanh(a).

The right-hand side is positive and the left-hand side increases from zero to infinity. Differentiating the strictly convex confidence objective at its endpoint v = a shows that a direct bit minimizes work exactly when A ≥ A_crit(C), where

    A_crit(C) = ra/(2z_c).

At equality the bit remains optimal. For rC/2 < A < A_crit(C), the minimizer is interior, so a nontrivial gate is optimal in the prepared-mixture class and only a supremum is achieved by irreducible finite-rate devices. This includes the case where the v = a endpoint is not feasible. If A ≤ rC/2, the requested positive capacity is infeasible at finite work. For C = 0.0625, numerical solution gives A_crit ≈ 22.215r; at the earlier activity 0.4375r the gated regime applies. As C → 0⁺, z_c = a³/3 + O(a⁵), hence A_crit(C) ∼ 3r/(2C). The threshold concerns the declared stationary ideal-work and total device-jump budgets, with all previous implementation and mixing-time exclusions.

At that same C = 0.0625 and A = 0.4375r, numerical minimization gives gated modeled work b ≈ 0.08466, versus b ≈ 0.13733 for the best direct bit at the same activity. The gated model's reduction is about 38% under this boundary. It uses an active-branch fraction p ≈ 0.17468 and is subject to the stationary preparation or slow-mixing qualifications above; this number is not a measured or complete-device energy saving.

If work is **not** bounded, the activity-only capacity supremum is exactly min(1,2A/r). The upper bound follows from rC ≤ 2A and C ≤ 1. For the lower bound, choose any active fraction p < min(1,2A/r), take γ > r and η² = 1−(r/γ)² in the gated memory. Then η²q = (γ−r)/γ, so its activity is exactly pr/2 < A, while its capacity pη²q² tends to p as γ → ∞. Letting p approach the ceiling proves the result. Rare-gate irreducible approximations with activity slack have the same supremum.

For positive capacity the ceiling is not attained by a finite-rate, finite-work device: finite work gives |m| < 1 almost surely, so E|m| > C, while the divergence bound gives rE|m| ≤ 2A. In the construction the modeled work diverges as the ceiling is approached. This distinguishes a sharp activity-only limit from a complete resource trade-off and does not assign a physical cost to arbitrarily fast rates.

### A different task: classify the current signal

The work–activity optimum depends on the loss function. For the same fair binary target, suppose the task is to choose a sign and minimize the probability of error, with optimal decoding of the current device state. If v = E|m(Z)|, its Bayes error is P_err = (1−v)/2. The same entropy–traffic argument, together with Jensen's inequality for the convex function x atanh(x), gives

    b ≥ v[atanh(v)+atanh(rv/(2A))],
    0 ≤ v < min(1,2A/r).

Unlike the squared-error case, a **direct passive bit attains this bound for every interior v**. Set

    γ = [2A+rv²]/(1−v²),    q = γ/(γ+r),    η = v/q.

Then η < 1, the bit's posterior magnitude is v, its activity is A, and its modeled work is exactly the right-hand side. The right-hand side increases continuously from zero to infinity on the displayed interval, so its unique root for a given b > 0 gives the exact optimal classification error. The bit is finite-rate and irreducible; when b = 0 the optimal error is 1/2. This result uses the same ideal stationary work and resolved-activity boundary, not complete implementation costs.

At r = 1, A = 0.4375 and b ≈ 0.13733, the classification-optimal bit has v = 0.25 and error 0.375; its squared-error capacity is 0.0625. The MSE-optimal gated mixture at the same budgets has capacity ≈ 0.09464 but v ≈ 0.14642 and classification error ≈ 0.42679. Thus each is better for its own loss. The gated optimum is attained in the reducible class and approached by irreducible devices, as described above. These are analytical model predictions with numerical values rounded for illustration.

The standard-library calculator `python3 04_Experiments/tracking_frontier.py --work 0.1373265360835 --activity 0.4375` reproduces this example, using dimensionless b and A/r. It solves the scalar equations numerically and rejects detected floating-point boundary failures; its output is not a certified numerical enclosure or a physical-device prediction.

**Negative result.** Under *joint* dissipation and activity budgets, the binary memory is **not** optimal.

- Compare 400 random passive devices of 2–5 states with the best direct-memory design meeting both budgets (b and A), searched over a γ grid.
- A three-state device exceeded that memory optimum by a factor of up to 6.9 at low activity (b ≈ 0.0063, A ≈ 0.030); driven devices did so by up to 37.
- The memory flips at rate at least γ(1−η²q)/2 even when it carries little information. Devices with a quiet state can spend fewer jumps per unit of capacity.

The speed-limited frontier therefore needs a different extremal family. This used scratch scripts, not the repository check. The follow-up [activity-limited tracking note](Activity-limited%20tracking.md) identifies the mechanism:

- the direct memory obeys C < (2A/r)²;
- an idealized quiet-state "sentinel" attains C = A/r, the refined kinetic bound;
- a passive three-state chain reaches about 0.92·A/r.

Dissipation-limited and activity-limited tracking therefore favor different architectures.

## Two regimes: what decides between analog and binary states

Combining the theorem, the proposition and the existing benchmark formulas, for these ideal benchmarks:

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
- **Prior work on past information and retention frontiers** (checked 28 November evening, partial reading).
  - [Bo, Del Giudice and Celani, arXiv:1408.5128](https://arxiv.org/abs/1408.5128) treat a sensor–memory pair as a Markov chain. They prove an integral fluctuation theorem whose steady-state consequence is σ ≥ ⟨ℐ_1⟩ (their Eqs. 5–8). Here ℐ is the memory's information about the sensor's *past history beyond its current state*. They also show that an equilibrium device holds no more information than its sensory part.
    - *How it relates.* This is close prior art for the qualitative statement that past information beyond the present requires dissipation, and for the b = 0 case of the Jeffreys conjecture. The path-reversal inequality I(X_{t−h}; Z_t | X_t) ≤ rh·b recorded above is of the same type.
    - *What they do not do.* They give no delayed-target MSE, no retention factor G and no bound on unconditional delayed information.
    - *Reading depth.* An HTML rendering was read through roughly 60% of its length; the journal reference was not confirmed.
  - [Lahiri and Ganguli, NeurIPS 2013, "A memory frontier for complex synapses"](https://proceedings.nips.cc/paper_files/paper/2013/file/7f24d240521d99071c93af3917215ef7-Paper.pdf) bound the memory curve of any Markov-chain synapse model by an envelope over memory age. Different models approach different points of that envelope.
    - *How it relates.* This is structurally analogous to G(rh) being reached by a single mode tuned to each horizon.
    - *Differences.* Their resource is the number of states and synapses under ongoing plasticity events, not thermodynamic work.
    - *Reading depth.* Abstract and review record only.
  - No result bounding unconditional delayed-target information by G(rh)·b was found in this limited search.
- **Not located.** We did not find the MSE conversion with the explicit F, the equality and sharpness characterization, the lag/dispersion decomposition, or the linear-response retention frontier G(rh) for passive sensors. These are elementary consequences of known results, and the search was not exhaustive. **No novelty is claimed.**
- **Still to read in full before any such claim:**
  - the complete supplement of Chen and Limmer (2026), including its assumptions for time-dependent inputs;
  - Bo, Del Giudice and Celani (2015);
  - Lang et al. (2014);
  - Appendix B of Hartich et al. (2016);
  - Becker, Mugler and ten Wolde (2015), on prediction kernels.

## Limitations

- **Model class.** Exogenous symmetric telegraph signal; bipartite finite-state device with local detailed balance and one bath. The RC voltage is covered through the repository's coupling bound. Non-Markov or asymmetric signals, feedback onto the signal, simultaneous signal–device jumps, quantum devices and multiple baths are excluded.
- **Task.** Current and future targets are covered by the theorem; past targets by the independently checked leading-order linear-response proposition and an unproven conjecture. The task is MSE capacity from one current state. Other losses, or access to the device history, need different conversion steps.
- **Cost.** W_tot is the work at the device boundary, equal to the heat into the device's bath. It excludes generating X, reading and decoding, construction and reset. It bounds device dissipation from below; it does not estimate total implementation energy.
- **Physical evidence.** Applying the bound to hardware would need evidence for:
  - bipartite coupling;
  - device transitions obeying local detailed balance at a known temperature;
  - an exogenous signal;
  - calorimetric or electrical measurement of the heat or work.

  None has been gathered here.
