# Nonlinear retention conjecture

**Question:** Does the weak-coupling retention frontier extend to all coupling strengths? This module records the refuted strong conjecture, the open weak conjecture C_h ≤ F⁻¹(b), the Jeffreys retention conjecture J_h/4 ≤ G(rh)·b, its proved special cases, numerical evidence and failed proof routes. Nothing here is a theorem unless it is labelled as proved.

*Consolidation note, 28 November 2026 (late).* This material was moved verbatim from the [tracking-bound note](Thermodynamic%20tracking%20bound.md), apart from heading levels and cross-file links, so that each module has one scope. The model, notation and accounting boundary are those of that note's [model class](Thermodynamic%20tracking%20bound.md#model-class). Status labels for every result are collected in the [theorem register](Theorem%20register.md).

## Frozen specification (28 November 2026, late)

All statements in this module use the following definitions. They are repeated here so that the conjecture can be attacked without reading other notes.

- **Signal.** X_t ∈ {−1,+1} is a stationary symmetric telegraph process, flipping at rate r/2 in each direction. It is autonomous: the device never influences it. E[X_tX_{t−s}] = e^{−r|s|}.
- **Admissible devices.**
  - Finite state space; (X,Z) is a stationary, time-homogeneous, bipartite Markov jump process, so X and Z never jump together.
  - Every positive device rate has a positive reverse rate.
  - Local detailed balance holds with one bath at θ, with optional extra work channels (driven devices). *Passive* means there are no extra channels.
  - If the stationary law is not unique, any stationary law may be used.
  - No preparation, reset or readout cost is charged.
- **Resource.** b = W_tot/(rθ), where W_tot is the stationary mean of the signal work plus the extra-channel work. By energy balance, rb equals the device heat flow divided by θ. Signal jumps have equal forward and reverse rates, so this also equals the total Schnakenberg entropy production of the joint chain.
- **Task and decoder.** Estimate X_{t−h}, for h ≥ 0, from the full current device state Z_t alone, without its history, using an unrestricted decoder. Write m_h(z) = E[X_{t−h} | Z_t = z] and C_h = E[m_h(Z_t)²], which is one minus the normalized MMSE.
- **Divergence.** p_±(z) = P(Z_t = z | X_{t−h} = ±1). The Jeffreys divergence is J_h = Σ_z (p₊−p₋) log(p₊/p₋), and J_h/4 = E[m_h atanh m_h].
- **Functions.**
  - F(v) = √v·atanh√v and q(γ) = γ/(γ+r).
  - f_h(γ) = γ∫₀^∞ e^{−γs−r|h−s|}ds = E[X_{t−h}Y_t^{(γ)}], where Y^{(γ)} is the exponential filter of the signal.
  - G(u) = sup_{γ>0} f_h(γ)²/q(γ) with u = rh. G(0) = 1, G(1) = 0.6214 and G(3) = 0.2808.

**Three separate questions.** These are logically distinct and are tracked separately.

| Label | Statement | Status |
| --- | --- | --- |
| **A. Retention inequality** | J_h/4 ≤ G(rh)·b for every admissible device and h ≥ 0. | Conjecture. Proved at h = 0, at b = 0, at weak coupling with O(ε) input-dependent kinetic modulation, for the direct single bit, for equal-rate two-state devices, and for unequal-rate two-state devices on two regions (case 4″). |
| **B. Tracking dominance** | C_h ≤ F⁻¹(b): at work b, the best delayed-estimation capacity does not exceed the best current-target capacity. | Conjecture for general devices. A implies B. Proved for the single bit and the RC element. |
| **C. Passive optimality** | At every (h, b), driven devices cannot exceed the best *passive* C_h (or J_h). | Proved only to leading order at weak coupling with an equilibrium base. **A does not imply C**: a universal bound valid for both classes says nothing about whether passive devices reach it at finite coupling. |

**Sharpness.**
- The constant G in A is sharp only as b → 0, where single relaxation modes at the optimal rate approach it.
- At finite b no device attaining J_h/4 = G(rh)·b is known. The direct bit has J_h/4 = F(η²f_h²) < f_h²F(η²) for η > 0.
- The capacity bound C_h ≤ F⁻¹(G(rh)·b) derived from A loses a further Jensen gap, which closes only if |m_h| is almost surely constant. It is therefore an upper bound, not a frontier.
- The best known achievable C_h for passive devices and for driven devices must be reported separately from it.

## Conjectures for all couplings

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

### A stronger candidate: the Jeffreys retention conjecture (numerical, 28 November evening)

The quantity that naturally connects to work is not C_h but the Jeffreys divergence between the two delayed conditional laws. Write p_±(z) = P(Z_t = z | X_{t−h} = ±1) and

    J_h/4 = (1/4) Σ_z (p₊ − p₋) log(p₊/p₋) = E[m_h atanh m_h]  ≥  F(C_h),

where the inequality is the posterior Jensen step used throughout. At h = 0, J₀/4 = l_Z/r.

**Conjecture.** For every finite-state device in the [tracking theorem's class](Thermodynamic%20tracking%20bound.md#model-class), passive or driven, and every h ≥ 0,

    J_h/4  ≤  G(rh)·b,        b = W_tot/(rθ).

**Consequences, if true.**
- *Retention frontier.* C_h ≤ F⁻¹(G(rh)·b) at all couplings. This implies the open weak conjecture above, because G ≤ 1. It is consistent with the refuted strong conjecture: F⁻¹ is concave with F⁻¹(0) = 0, so F⁻¹(Gb) ≥ G·F⁻¹(b).
- *Two regimes.* The bound matches the leading-order frontier G(rh)·b at low work and tends to 1 at high work.
- *Fuel cannot beat the bound.* Driven devices could not exceed G(rh)·b per unit total work. This does **not** mean that fuel never helps. That conclusion would also need question C, passive optimality, which A does not imply. *(Corrected 28 November late, after an external review; the earlier wording "no advantage from fuel" overstated the consequence.)*

**Proved cases.**
1. *h = 0.* This is the subsystem second law, with G(0) = 1.
2. *b = 0.* Zero total entropy production makes the stationary joint chain reversible. The signal is then independent of Z_t at every time, so J_h = 0 (observation by the read-only Codex consultation of 28 November). This case is contained in the equilibrium bipartite corollary of [Bo, Del Giudice and Celani (2015)](../01_Literature/Bo%20et%20al%202015.md), p. 6.
3. *Weak coupling with input-dependent kinetic modulation vanishing as O(ε).* The [linear-response proposition](Weak-coupling%20retention.md) gives the passive case; its [driven-device extension](Weak-coupling%20retention.md#driven-devices-at-weak-coupling-around-equilibrium-derived-by-claude-28-november-evening-proof-corrected-after-a-codex-audit-28-november-late) gives the case with an equilibrium base. In both, J_h/4 = C_h + O(m⁴).
4. *Direct single bit, every coupling and every h.* Its posterior magnitude is constant, so J_h/4 = F(η²f_h²). Because F(v)/v is increasing, F(η²f_h²) ≤ f_h²F(η²) = (f_h²/q)·qη atanh η ≤ G(rh)·b.
4′. *Every two-state device with equal conditional relaxation rates, any bias, any coupling, any h* (proved by Codex, 28 November late, as a time-boxed proof target; checked by Claude by hand and numerically). Every two-state device is passive when energies may depend on x, because each fixed x has a single device edge. Write the rates of + → − and − → + at input x as α_x and β_x, and suppose α₊+β₊ = α₋+β₋ = λ. Put q = λ/(λ+r), p = (β₊+β₋)/(2λ) and e = (β₊−β₋)/(2λ), with |e| < min(p, 1−p). Given the full input history,

       P(Z_t = + | X_{≤t}) = p + e·λ∫₀^∞ e^{−λs}X_{t−s} ds,

   so P(Z_t = + | X_{t−h} = ±1) = p ± e f_h(λ). Let K(t) = (t/2) log[(p+t)(1−p+t)/((p−t)(1−p−t))]. Then J_h/4 = K(e f_h(λ)) and b = qK(e). Since

       K(t)/t² = atanh(t/p)/t + atanh(t/(1−p))/t

   is nondecreasing in |t| and 0 ≤ f_h ≤ 1, J_h/4 ≤ f_h²K(e) = (f_h²/q)·b ≤ G(rh)·b. ∎
   This extends case 4 (p = 1/2) to biased devices. ~~Unequal relaxation rates (λ₊ ≠ λ₋) remain open~~ *(superseded 29 November by case 4″ below: unequal rates are now proved on a label-invariant half of parameter space and on a further open region; the rest remains open)*: the relaxation kernel then depends on the input history and the filter representation fails. Adversarial searches over all four rates found no ratio above 1. The maxima approach 1 only as b → 0, where the ratios are sensitive to cancellation.
4″. *Two-state devices with unequal rates: exact reduction and two proved regions (29 November 2026).*
   - **Exact reduction (Codex; checked numerically by Claude against the direct 4×4 computation, relative error ≤ 3·10⁻¹⁰ on 300 random devices).** Write λ_x = α_x+β_x, q_x = q(λ_x), L = (λ₊+λ₋)/2, D = (λ₊−λ₋)/2, Δ = L(L+1)−D², and let p = P(Z=+) and p ± d = P(Z=+ | X=±). Put w = √(D²+1/4), μ₀ = Δ/(L+½+w), μ₁ = L+½+w, a₀ = (1+1/(2w))/2, a₁ = 1−a₀ and H_h(μ) = f_h(μ)/q(μ). Then P(Z_t=+ | X_{t−h}=±1) = p ± dF_h, with F_h = a₀H_h(μ₀)+a₁H_h(μ₁) ≥ 0, and J_h/4 = K_p(dF_h). (Numerically, μ₀ must be computed in this form: L+½−w cancels catastrophically at large rates and gave spurious ratios above 1 in a scratch probe.)
   - **Rate parametrization (Claude, audited by Codex).** With e_x = d/q_x, β_x = λ_x(p + x e_x) and α_x = λ_x(1−p−x e_x). Hence b = (d/2)[ℓ(p+e₊) − ℓ(p−e₋)] with ℓ the logit, and the rates are positive iff p+e₊, p−e₋ ∈ (0,1). Also S := a₀/q(μ₀)+a₁/q(μ₁) = 1+(L+1)/Δ satisfies 1/q̄ − S = D²/[(L²−D²)Δ] ≥ 0, where 1/q̄ = (1/q₊+1/q₋)/2.
   - **Region I, proved (Claude; audited by Codex, verdict "correct with fixes", with the p = ½ fix applied here).** If (p−½)(e₊−e₋) ≥ 0, then J_h/4 ≤ G(rh)·b for every h ≥ 0. This condition is invariant under relabelling Z or X and contains the equal-rate case and p = ½. *Proof.* Take d > 0 (relabel Z; d = 0 is trivial) and ē = (e₊+e₋)/2 = d/q̄. The interval [p−e₋, p+e₊] has length 2ē and its centre is p+s with s = (e₊−e₋)/2. ℓ′(y) = 1/(y(1−y)) is symmetric about ½ and increasing in |y−½|, so Φ(c) = ∫_{c−ē}^{c+ē}ℓ′ increases as the centre c moves away from ½. For p ≠ ½ the condition says the shift s moves the centre away from ½. For p = ½, Φ is minimal at c = ½, and ē < ½ because e₊, e₋ < ½. In every case ē < min(p,1−p), and b = (d/2)Φ(p+s) ≥ (d/2)Φ(p) = q̄K_p(ē). By weighted Cauchy–Schwarz, F_h² ≤ S·Σ_i a_i f_h(μ_i)²/q(μ_i) ≤ S·G ≤ 1/q̄, and 1/q̄ ≥ 1, so 0 ≤ dF_h ≤ ē. Since K_p(t)/t² is nondecreasing, K_p(dF_h) ≤ F_h²q̄²K_p(ē) ≤ F_h²q̄·b ≤ S·G·q̄·b ≤ G·b. ∎
   - **Region II, proved (Codex; argument checked by Claude).** If |d|S < min(p,1−p) and b ≥ K_p(|d|S)/S, then the inequality holds at every h. Indeed f_h ≤ 1 gives F_h ≤ S, so K_p(dF_h) ≤ (F_h/S)²K_p(|d|S) ≤ (F_h²/S)·b ≤ G·b. As d → 0 at fixed (p, λ₊ ≠ λ₋), b/d² → (1/q̄)/[p(1−p)] > S/[p(1−p)], so Region II contains all sufficiently weak couplings in the complementary half. Example: p = 0.7, (λ₊,λ₋) = (4,1), d = 0.01, i.e. rates (α₊,β₊,α₋,β₋) = (1.15, 2.85, 0.32, 0.68).
   - **Still open.** The complement of Regions I and II within (p−½)(e₊−e₋) < 0. There the interval shifts toward ½, and any proof must use F_h itself rather than the h-independent bound F_h² ≤ S·G. The shortcut K_p(|d|S) ≤ b is false (Codex's examples). *Numerical (floating point, not certified).* Codex's direct 4×4 audit sampled 5,000 rate quadruples log-uniformly in [10⁻²,10²] at six horizons and found a largest ratio of 0.99992 in the open half. Claude's scratch scan of 400,000 devices per h ∈ {0.05, 0.25, 1, 3} found 0.99995 as b → 0, 0.998 at b > 0.05 and 0.99 at b > 0.3; this scan was not independently reproduced. A constrained probe found that, at fixed (p, h, b), the best device in the open half has strictly unequal interior rates. A proof that pushes to the equal-rate boundary therefore cannot work.
5. *RC element.* Only the weaker J_h/4 ≤ s·E[L²] ≤ sq = b is known. The coupling argument above loses the factor G, because E[L²] ≥ f_h².

**An exact local identity.** For every device in the class, m_h′(0⁺) = r·m₀(z) on the support. Hence

    d(J_h/4)/dh at 0⁺ = r·E[m₀ atanh m₀ + m₀²/(1−m₀²)] > 0.

*Proof (written out 28 November late).* By stationarity, P(Z_t = z)m_h(z) = E[X_{t−h}1{Z_t=z}] = E[X_t 1{Z_{t+h}=z}]. Differentiate at h = 0⁺ with the joint generator. Signal jumps do not change 1{Z = z}, so only device jumps contribute:

    d/dh [p(z)m_h(z)] at 0⁺ = Σ_x x [Σ_{z'} p(x,z')k_x(z'→z) − p(x,z)Σ_{z'} k_x(z→z')].

Stationarity of p(x,z) makes this net device inflow equal minus the net signal inflow, Σ_x x(r/2)[p(x,z) − p(−x,z)] = r p(z)m₀(z). Since p(z) does not depend on h, m_h′(0⁺) = rm₀(z). ∎

The delayed information therefore always rises at first. The law of Z_t does not depend on h, so the same identity gives C_h′(0⁺) = 2E[m₀·rm₀] = 2rC₀. Every informative device therefore estimates the slightly past signal better than the present one.

This is a statement about **individual devices**. It does not contradict the conjectured ordering of **optimized frontiers** (B), because G(rh) ≤ 1 bounds the best device at each h, not each device's curve. For future targets, by contrast, the prediction identity C_future(u) = e^{−2ru}C₀ ([corollary](Thermodynamic%20tracking%20bound.md#corollaries)) holds device by device. A tracking-optimal device is therefore also prediction-optimal; retention has no such identity. This was derived by Codex and is checked by finite differences in the script below. Since G(u) ≈ 1 − 0.46u for small u, the conjecture at small h requires the device's own entropy production σ_Z to supply the slack. Accordingly, the narrowest numerical margins occur at short delays.

**Numerical evidence.** Hill-climbing adversarial searches maximized J_h/(4G(rh)b) using scratch scripts with several restarts each. None found a value above 1.

| Device family | Delays rh | Maximum found, unconstrained b | Maximum found with b ≥ 0.2–0.3 | with b ≥ 0.6–2 |
| --- | --- | ---: | ---: | ---: |
| generic passive, 3–5 states | 0.05–3 | 0.99996–1.00000 (b → 0) | 0.59–0.994 | 0.15–0.98 |
| generic driven, 3–5 states, arbitrary positive rates | 0.05–3 | 0.95–0.9995 | 0.58–0.994 | 0.94–0.98 |
| three-unit passive Ising cascades | 2, 4 | 0.997–0.9997 (b → 0) | — | — |
| N-bit direct arrays, N ≤ 12 (grid, not adversarial) | 1, 3 | 0.97 | 0.89 | 0.70 |

**Targeted cluster search (29 November 2026).** See the [falsification experiment](../04_Experiments/Retention%20falsification%20search.md). It covered 820 optimized configurations: passive and driven devices on complete, ring, ladder and cascade graphs with up to 12 states, at rh ≤ 4 and b ≤ 3. It was followed by equal-effort and hard-work-floor comparisons and larger rings.
- *Question A.* No violation was found. The 40 largest ratios, all at b ≈ 0.03, recompute at 50 digits to at most 0.99686752. Away from weak coupling the ceiling falls steeply, for example to 0.26–0.68 at b ≥ 3.
- *Question C (historical search; withdrawn as evidence of a fuel advantage after the 29 November cap-free recheck).* At high work driven devices beat the restricted passive parameterization in this search. At (rh, b) = (0.5, 3) the values are 0.5585 against at most 0.5235; at (1, 3), 0.4455 against at most 0.413.
- *Mechanism.* The driven winners act as input-steered counters: the two input values drive the ring in opposite directions, with cycle affinities of about 8–15.
- *Status.* This is numerical evidence that C fails at fixed state count. It is not a separation over passive devices of unbounded size.
- **Correction (29 Nov, late).** The evidence was an artefact of the passive parameterization (energy span ≤ 20 k_BT). Certified passive devices reach R = 0.5812 at (0.5, 3) and 0.4391 at (1, 3), at or above every driven value. Question C is open again, with no numerical evidence against it ([passive versus driven](Passive%20versus%20driven%20separation.md)).

At fixed delay the maximum decreases with b. Near-equality occurs only at weak coupling (the [weak-coupling proposition](Weak-coupling%20retention.md)) and at short delays, where the fast bit is close to the h = 0 equality. `python3 04_Experiments/retention_jeffreys_check.py` reproduces a 240-device random sample, the slope identity and the direct-bit case. These are floating-point checks of small devices, not a proof; larger devices or long delay lines may behave differently.

**Why a proof is not immediate.** Three natural routes fail.
- *Path reversal.* r·b equals the relative-entropy rate between the stationary joint path law and its time reversal. Data processing then gives only I(X_{t−h}; Z_t | X_t) ≤ rh·b, and E KL(m_h ‖ e^{−rh}m₀) ≤ rh·b. These grow with h. The first inequality is of the type in Bo, Del Giudice and Celani (2015), Eq. 6.
- *Endpoint information is insufficient.* An endpoint law with m_h = ±(1−ε) and m₀ = e^{−rh}m_h keeps both the path-reversal quantity and the current-target learning rate finite while J_h diverges. This is not itself a device counterexample (Codex).
- *History coupling.* Joint convexity under history coupling replaces f_h² by E[L²] ≥ f_h², which loses G even in linear response.

A proof will need dynamical information about how the device relaxes, as in the linear-response mode decomposition.

## Prior work on past information and retention frontiers

Checked 28 November evening; partial reading.

  - [Bo, Del Giudice and Celani, arXiv:1408.5128](https://arxiv.org/abs/1408.5128) treat a sensor–memory pair as a Markov chain. They prove an integral fluctuation theorem whose steady-state consequence is σ ≥ ⟨ℐ_1⟩ (their Eqs. 5–8). Here ℐ is the memory's information about the sensor's *past history beyond its current state*. They also show that an equilibrium device holds no more information than its sensory part.
    - *How it relates.* This is close prior art for the qualitative statement that past information beyond the present requires dissipation, and for the b = 0 case of the Jeffreys conjecture. The path-reversal inequality I(X_{t−h}; Z_t | X_t) ≤ rh·b recorded above is of the same type.
    - *What they do not do.* They give no delayed-target MSE, no retention factor G and no bound on unconditional delayed information.
    - *Reading depth.* An HTML rendering was read through roughly 60% of its length. The journal reference, J. Stat. Mech. (2015) P01014, was confirmed later, and PDF pp. 1–7 were read; see the [literature note](../01_Literature/Bo%20et%20al%202015.md).
  - [Lahiri and Ganguli, NeurIPS 2013, "A memory frontier for complex synapses"](https://proceedings.nips.cc/paper_files/paper/2013/file/7f24d240521d99071c93af3917215ef7-Paper.pdf) bound the memory curve of any Markov-chain synapse model by an envelope over memory age. Different models approach different points of that envelope.
    - *How it relates.* This is structurally analogous to G(rh) being reached by a single mode tuned to each horizon.
    - *Differences.* Their resource is the number of states and synapses under ongoing plasticity events, not thermodynamic work.
    - *Reading depth.* Abstract and review record only.
  - No result bounding unconditional delayed-target information by G(rh)·b was found in this limited search.
  - *Targeted follow-up search (29 November 2026; literature agent, about 10 searches plus full or partial reading; not exhaustive).* No published bound equivalent to A was found, and no source contradicts A, B or C.
    - [Das, Iyengar and Rao (2017)](../01_Literature/Das%20et%20al%202017.md), Lemma III.1, contains the h = 0 case, J₀/4 ≤ b. Their Theorem 3, whose proof was not checked, contains the b = 0 case for any set of times.
    - [Still et al. (2012)](../01_Literature/Still%20et%20al%202012.md) imply h = 0 for passive devices in a stationary limit; this derivation is the agent's, not the paper's.
    - [Szymańska-Rożek et al. (2019)](../01_Literature/Szymanska-Rozek%20et%20al%202019.md) are numerical and leave the frozen class through prepared starts or feedback. The journal version of Mancini et al. (J. Stat. Phys. 2016) matches arXiv v1 in the parts compared.
    - [Van Vu, Vo and Saito (2024)](../01_Literature/Van%20Vu%20et%20al%202024.md) give the only delay-dependent entropy-production bound found, on lagged correlation asymmetry with a factor τe^{−gτ}. Its constants grow with device size, so A does not follow from it, but it is a candidate proof ingredient.
    - [Raux, Maier and Seifert (2026)](../01_Literature/Raux%20et%20al%202026.md) are of path-reversal type, with a bound growing like √(rh·b). This confirms that this route loses the delay factor.
    - [Ganguli et al. (2008)](../01_Literature/Ganguli%20et%20al%202008.md) and [Loos et al. (2019)](../01_Literature/Loos%20et%20al%202019.md) are relevant to question C. Non-normal delay lines store more under a noise budget, while the entropy production of a non-reciprocal delay line grows roughly as n² as the delay sharpens.
    - [Lahiri et al. (2016)](../01_Literature/Lahiri%20et%20al%202016.md) and [Becker et al. (2013)](../01_Literature/Becker%20et%20al%202013.md) treat current or future targets only.
