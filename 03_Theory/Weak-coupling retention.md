# Weak-coupling retention: passive and driven devices

**Question:** How much work must a device spend to estimate a *past* value X_{t−h} of the telegraph signal, when its coupling to the signal is weak? This module contains the linear-response retention frontier G(rh) for passive devices and its extension to driven devices whose uncoupled dynamics is at equilibrium. Both are leading-order statements for each fixed device; they are not uniform over device families.

*Consolidation note, 28 November 2026 (late).* This material was moved verbatim from the [tracking-bound note](Thermodynamic%20tracking%20bound.md), apart from heading levels and cross-file links, so that each module has one scope. The model, notation and accounting boundary are those of that note's [model class](Thermodynamic%20tracking%20bound.md#model-class). Status labels for every result are collected in the [theorem register](Theorem%20register.md).

## Past targets

The proof needs the current target. For a strictly past target X_{t−h}, a device can be more accurate than it is for the present: the γ = r memory has f_{1/2} = e^{−1/2} > f₀ = 1/2. "Past information ≤ present information" is therefore false and cannot be used.

## Proposition (passive devices, linear response; derived here, leading order independently checked)

**Setup.**

- Take a finite-state passive device (w ≡ 0). Any energy can be written E(z,x) = E₀(z) − xφ(z), so consider the weak-coupling family E₀(z) − εxφ(z) with ε → 0.
- The rates are k_x(z→z') = κ_{zz'}(εx) exp{−[E(z',x)−E(z,x)]/(2θ)}. Here κ is symmetric, positive and differentiable, so the kinetic prefactors may depend on the coupling, but their input dependence must vanish as O(ε). The following spectral proof does not cover O(1) input-dependent barrier modulation at ε=0 (see Report B, 2 December).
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
- **Scope.** The proposition is a leading-order statement for each fixed device, and it is not uniform in device size. The next subsection extends it to driven devices whose uncoupled dynamics is at equilibrium. Driven devices with a nonequilibrium base have O(1) housekeeping dissipation, so their weak-coupling ratio vanishes. Whether non-normal driven generators can beat G at *finite* coupling is open; see the [Jeffreys conjecture](Nonlinear%20retention%20conjecture.md#a-stronger-candidate-the-jeffreys-retention-conjecture-numerical-28-november-evening).

**Prior work for this proposition (added 28 November late).**
- *Single bit.* For the direct binary memory alone, the leading-order ratio f_h(γ)²/q(γ) and its delay-tuned optimal rate are in [Mancini, Marsili and Walczak (2015)](../01_Literature/Mancini%20et%20al%202015.md). They give mutual information at delay τ under an entropy-production constraint, Eqs. 24–30 and C7–C11 in arXiv v1. Their small-delay constants match the expansion √G(u) ≈ 1 − 0.235u. They restrict to relaxation rates γ ≥ r, so their curve equals G(rh) only for rh ≤ (1+√5)/4 ≈ 0.809 and lies below it beyond, for example 0.609 versus 0.6214 at rh = 1.
- *What remains here.* Not found in that work, or in the other papers checked, are: the multi-mode step, that is, single-mode optimality over arbitrary finite passive devices; the γ < r branch; and the driven extension below.
- *Structural parallel.* [Chen and Limmer (2026)](../01_Literature/Chen%20and%20Limmer%202026.md) is structurally parallel: a mode-weighted dissipation and memory-time bound on lag error for reversible networks. It does not map directly onto delayed-target Bayes MSE under total work.

## Driven devices at weak coupling around equilibrium (derived by Claude 28 November evening; proof corrected after a Codex audit, 28 November late)

The proposition extends to devices whose coupling to x is **not** derived from an energy, provided the uncoupled device is at equilibrium. In that case b counts the **total** work, signal work plus fuel.

> **Revision, 28 November (late).** An independent read-only audit by Codex found two errors in the first version of step 2 and an overstated equality condition. (i) The expansion of the work omitted the entropy produced on **signal edges**. Signal jumps carry no heat, because their rates are equal, but they do produce entropy, because the joint forward and reverse fluxes differ. (ii) It used currents of the history-conditioned law, which is correlated with X_t, in place of currents of the stationary joint law. (iii) D = 0 is not needed for equality: a D that only shifts the equilibrium law produces no stationary current. The corrected argument below gives the same bound. Codex also confirmed the fixed-device response equivalence numerically on a driven three-state device at ε = 10⁻³: its passive equivalent gave J_h/(4b) = 0.35291795, against the predicted f₁(3)²/q(3) = 0.35291800, while the driven device itself gave 0.11265.

**Setup.** Let the device rates be k_x(z→z') = k⁰(z→z') + εx B(z→z') + εD(z→z') + o(ε). Here k⁰ is irreducible and reversible with respect to p₀, while B and D are arbitrary, subject to positivity. The support is fixed: no edge has zero base flux. With one bath at θ, stationary energy balance gives W_tot = Q̇ = θ·Σ_jumps J log(k_f/k_r). Signal jumps contribute nothing to this sum, because their forward and reverse rates are both r/2. At stationarity the Shannon-entropy terms cancel, so Q̇/θ is also the total Schnakenberg entropy production of the joint chain, **including** its signal edges.

**Claim.** For each fixed device in this family, lim_{ε→0} J_h/(4b_tot) ≤ G(rh), and the same holds with J_h/4 replaced by F(C_h) or C_h. The leading driven cost equals the cost of a passive equivalent plus two nonnegative terms: a cycle-current term from the non-gradient part of B, and a stationary-current term from D.

**Argument.**

1. *Same response as a passive device (audited).* Write the first-order history-conditioned correction as p₁(t) = a + u(t), with aL₀ + p₀D = 0, u̇ = uL₀ + X_t v and v = p₀B. That is, v(z) = Σ_{z'}[p₀(z')B(z'→z) − p₀(z)B(z→z')], which has zero total mass. The stationary solution is u(t) = ∫₀^∞ X_{t−s} v e^{sL₀} ds. The baseline a carries no information about the signal, and second-order probability corrections cannot change the leading ε² coefficient of C_h, because the zero-order score vanishes. Since L₀ is invertible on p₀-mean-zero functions, v = −p₀L₀φ/θ for some φ. The response, and hence the leading coefficients of C_h, F(C_h) and J_h/4, therefore equal those of the passive device with coupling φ in the proposition.
2. *Dissipation of the stationary joint law (corrected).* Write the stationary conditional law as p(z | X = x) = p₀(z) + ε[a(z) + x d(z)] + o(ε). For balanced base fluxes J⁰_e, each edge's entropy production is its squared first-order net current divided by its base flux. Summing over device edges and signal edges gives
   
       Q̇/θ = ε² [ Σ_e ((j^D_e)² + (j^X_e)²)/J⁰_e + r Σ_z d(z)²/p₀(z) ] + o(ε²).
   
   Here j^D_e is the x-even stationary device current, which includes the relaxation current from a. The x-odd current j^X_e includes the relaxation current from d and the forcing current from B. The last term is the signal-edge entropy production; it depends only on d.
3. *Comparison.* The passive equivalent has the same d, by step 1, and therefore the same signal-edge term. Stationarity fixes the divergence of the x-odd device current in terms of d alone. Reversibility of k⁰ makes the relaxation current a J⁰-weighted gradient. The forcing current splits orthogonally, in the J⁰-weighted inner product, into the unique gradient current with divergence v and a divergence-free cycle current. The gradient part is exactly the passive equivalent's forcing current. By Thomson's principle, the driven x-odd cost is therefore the passive cost plus the cycle norm. The x-even term is nonnegative and vanishes for the passive equivalent. Hence b_tot ≥ b_passive(φ) + o(ε²), and the bound follows from the proposition.

**What this does and does not show.**
- *Equilibrium base.* Near equilibrium, a fuel-driven device cannot use driving to beat passive devices at retention per unit total work. Driving adds dissipation without changing the information-bearing first-order response.
- *Nonequilibrium base.* If the uncoupled device is already out of equilibrium, as with a driven clock or ring, its housekeeping dissipation is O(1). Then J_h/(4b_tot) → 0 as ε → 0.
- *Where an advantage could appear.* Any advantage of driving for retention would have to appear at **finite** coupling. No such advantage appeared in the adversarial searches reported in the [conjecture module](Nonlinear%20retention%20conjecture.md).
- *Pointwise, not uniform.* The statement is for each fixed device as ε → 0. It does not exclude a family in which base rates, state count or driving strength scale with ε, so that the remainders are not controlled. The audit neither found nor ruled out such a singular family exceeding G(rh) + δ. A uniform version holds under uniform control of the response and dissipation remainders relative to a nonvanishing leading dissipation coefficient, for example over a compact set of fixed-size, fixed-support devices. Edges with zero base flux, which open only at order ε, need separate treatment.
- *Equality.* Equality with G additionally requires the single-mode conditions of the proposition. At h = 0, no fixed finite-rate device attains G(0) = 1.
- *Smoothness.* The argument assumes enough smoothness in ε for the o(ε²) remainders.
