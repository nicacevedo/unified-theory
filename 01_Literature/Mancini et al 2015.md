# Mancini, Marsili and Walczak 2015 — delayed information transmission under an entropy-production constraint

F. Mancini, M. Marsili and A. M. Walczak, *Trade-offs in delayed information transmission in biochemical networks*, Journal of Statistical Physics **162**(5), 1088–1129, [doi:10.1007/s10955-015-1332-8](https://doi.org/10.1007/s10955-015-1332-8). Crossref gives 1 September 2015 as the online publication date. Preprint: [arXiv:1504.03637v1](https://arxiv.org/abs/1504.03637), 14 April 2015 (the only arXiv version), 25 pages. The journal metadata was checked through Crossref. **The journal text was not accessible, so all equation numbers below are from arXiv v1.** Whether the journal version renumbers or corrects anything was not checked.

**Reading scope (29 November 2026, literature check).** The full text of arXiv v1 was extracted and read: §I, §II A (simplest model, numerical results and the limits τ = 0, τ ≪ 1, σ̂ ≪ 1, σ̂ ≫ 1), §II B (feedback), §III (robust/maximin optimization) at summary level, §IV (discussion), and Appendices A–C. Appendix D (feedback eigenvectors) and Appendix E (maximin) were skimmed only. The algebra of Eqs. 12–14 and 24–31 was checked against this repository's direct-binary-memory formulas, and the delay-dependent constants τ_c and a₀ were checked numerically (details below). The authors' numerical optimizations and the feedback-model results were not re-derived.

**Companion paper (title and authors verified from the arXiv PDF; abstract-level reading only).** F. Mancini, C. H. Wiggins, M. Marsili and A. M. Walczak, *Time-dependent information transmission in a model regulatory circuit*, Phys. Rev. E **88**, 022708 (2013), [arXiv:1302.4772](https://arxiv.org/abs/1302.4772); the journal reference is the one given as reference [38] of the 2015 paper. It solves the same delayed-readout problem with no dissipation constraint, which is the σ̂ → ∞ limit of the 2015 paper, and it also treats initial conditions out of steady state. A later follow-up, Szymańska-Rożek, Villamaina, Miękisz and Walczak, *Dissipation in non-steady state regulatory circuits*, Entropy (2019), PMC7514557, was identified through Europe PMC but **not read**: PMC returned a CAPTCHA. *(Update, 29 November 2026: the arXiv version was read later; see [Szymańska-Rożek et al. 2019](Szymanska-Rozek%20et%20al%202019.md).)*

**Journal version check (29 November 2026, added later).** The published PDF, J. Stat. Phys. **162**, 1088–1129 (2016; received 13 April 2015, accepted 16 July 2015, online 1 September 2015), became accessible and was compared with arXiv v1. The comparison covered the abstract, §2 opening, §§2.1–2.1.5 (Eqs. 1–35), the paragraph on τ_c and Appendix 3.2–3.3. The feedback sections (§2.2), §3 and the remaining appendices were not compared.
- **Equation numbers.** Main-text equations 1–35 have the same numbers and content in both versions, including Eqs. 12–14, 24–31 and 27–29 quoted below.
- **Appendices.** The journal relabels Appendices A–E as 1–5, with numbered subsections. Appendix C 1–C 4 of v1 is Appendix 3.1–3.4 of the journal.
  - The scaling ansatz γ* ≃ a₀/τ + b₀ + c₀τ is journal Eq. 74.
  - The transcendental equation for the weak-dissipation optimum, cited below as Eq. C10, is journal **Eq. 75**.
  - The constants a₀ = 0.96…, A₀ = −0.24… and B₀ = 0.01… are stated in Appendix 3.2.
- **Eq. 13.** v1 writes log(1/s); the journal writes log₂(1/s), consistent with σ̂ in bits. This bears on, but was not used to resolve, the bits–nats remark under result 1.
- **No change of substance found.** The sentence "the optimal solution is always in the γ* ≥ 1 limit" appears in both versions. Both give τ_c = (1+√5)/4 at small σ̂ and (1+√3)/2 at large σ̂. Nothing on delays or dissipation was added or corrected in the parts compared. The conclusions below therefore stand for the journal version.

## Model and results

**Model (§II, Fig. 1–2, Appendix C).** There are two binary variables: an input z and an output x, each ±1, in continuous time. The joint 4-state chain is bipartite: no transition changes both variables.
- *Simplest model (no feedback), §II A.* The input flips at rate u in both directions, independent of x, so it is an autonomous symmetric telegraph signal with correlation rate 2u. The output aligns with the input at rate r = 1 (the time unit) and anti-aligns at rate s ≤ 1.
- *Feedback model, §II B, Fig. 6.* The input flip rates depend on the output (α, y).
- *Task.* Maximize I(τ) = I[x_t; z_0], the mutual information between the output at time t and the input at the earlier time 0 (Eqs. 3–4). The delay τ = λt is measured in units of the slowest relaxation time, where λ is the smallest nonzero eigenvalue of the generator.
- *Resource.* A fixed entropy-production rate σ (Schnakenberg, Eqs. 5 and 8), rescaled as σ̂ = σ/(λ log 2) in bits per relaxation time. The constraint is imposed with a Lagrange multiplier (Eq. 9).
- *Optimization.* Over all rates, **including the input flip rate u**, at fixed (τ, σ̂). Section II is at steady state; §III also optimizes, or adversarially chooses, the initial distribution.

**Symmetry reduction (Eqs. 10–11).** P(x_t,z_0) = (1 + μ x_t z_0)/4, so I = [(1+μ)/2]log(1+μ) + [(1−μ)/2]log(1−μ). In the notation of this repository, μ = E[x_t z_0] is the delayed correlation. For a binary symmetric channel it equals |m|, so C_h = μ².

**Identification with this repository's direct memory (checked here).** The simplest model is exactly our [direct binary memory](../03_Theory/Shared%20temporal%20estimation%20baseline.md#common-delayed-binary-input-benchmark), with the following dictionary:
- telegraph rate r_ours = 2u;
- memory relaxation γ_ours = 1 + s;
- η = (1 − s)/(1 + s).

The dictionary checks out as follows.
- The eigenvalues are {0, 2u, 1+s, 1+s+2u} (Eq. C2).
- Eq. 12 is μ = η f_τ(γ_ours) when λ = 2u. Here f_h is the [baseline kernel](../03_Theory/Weak-coupling%20retention.md#proposition-passive-devices-linear-response-derived-here-leading-order-independently-checked), f_h(γ) = γ[(γ+r)e^{−rh} − 2re^{−γh}]/(γ² − r²).
- Their σ = (1−s)u ln(1/s)/(1+s+2u) (Eq. 13 before rescaling) equals r_ours·b, with b = qη atanh η and q = γ/(γ+r).
- Input flips are symmetric, so they produce no entropy. Their σ is therefore our W_tot/θ.
- A two-state output without feedback is always passive in our sense.

**Results relevant to this project** (arXiv v1 equation numbers):
1. **Current target, Eqs. 14–17.** At τ = 0, μ = η·γ/(γ+1) = ηq (Eq. 14). At fixed σ̂ the optimum is γ* = ∞ (u* = 0), with μ* = tanh(β*σ̂) (Eqs. 16–17). In our notation this is the fast-memory family whose posterior magnitude η∞ satisfies η∞ atanh η∞ = b. That is exactly our sharpness construction approaching C = F⁻¹(b), here as the optimum *within the 2-state model*.
   - The intermediate Eqs. 16–17 and the step "I* ≈ (μ*)²/2" appear to mix bits and nats. The two discrepancies cancel, and the stated end result I* ≈ σ̂/2 bits at small σ̂ agrees with C ≈ b and I ≈ C/2 nats. We did not fully reconcile their intermediate unit conventions.
2. **Weak dissipation at every delay, §II A 4, Eqs. 24–30, Appendix C 3.** With s = 1 − ε, μ ≃ c(γ,τ)√σ̂, where (Eq. 27)

       c(γ,τ) = √(γ log2/(γ+1)) · [(1+γ)e^{−τ} − 2e^{−γτ}]/(γ − 1).

   In our variables (r = 1, γ = output/input rate ratio, valid for γ ≥ 1), c(γ,τ)² = log 2 · f_τ(γ)²/q(γ). Eq. 30, I* ≃ c(τ)²σ̂/(2 log 2), is therefore C_h/b → f_h(γ)²/q(γ), which is **our single-mode retention ratio**, maximized over the relaxation rate.
3. **Delay-tuned optimal rate, Eq. 28, Eq. C10 and Fig. 4.**
   - The optimal γ* decreases with τ and reaches γ* = 1 at τ_c = (1+√5)/4 ≈ 0.809. At this delay the device relaxation rate equals the telegraph correlation rate. We confirmed numerically that the maximizer of our f_h²/q crosses γ = r at rh = 0.809 (scratch check, grid search).
   - For small τ, γ* ≈ a₀/τ with e^{a₀} = (4/3)(a₀+1), a₀ = 0.961 (Eq. C7). Our numerics give γ*·rh ≈ 0.959 at rh = 0.01.
   - μ* ≈ √σ̂(1 + A₀τ) with A₀ = −0.24… (Eq. 20, C8). Our numerics give √G(u) = 1 − 0.235u + O(u²), consistent.
4. **The restriction that makes their curve differ from G for τ > τ_c.** Time is measured in units of the *slowest* relaxation time. If γ < 1, then λ = 1 + s is the output rate, so a fixed τ corresponds to a longer delay in input units. With the input rate held fixed, the optimum then sits at γ* = 1 for τ > τ_c, with c(τ)² = log 2 · e^{−2τ}(1+2τ)²/2 (Eq. 29). In our units this is f_h(r)²/q(r) = (9/2)e^{−2} = 0.609 at rh = 1. Our G(1) = 0.6214 is attained at γ ≈ 0.78r < r, outside their parametrization. **Their weak-dissipation curve coincides with G(rh) for rh ≤ (1+√5)/4 and lies below it for larger rh.** (At rh = 2, G = 0.403 versus 0.229 at γ = r.) This is a difference in the optimization problem, not an error in either.
5. **High dissipation, Eqs. 31–35.** With s → 0 (η = 1), μ = f_τ(γ) (Eq. 31): the noiseless exponential filter, optimized over γ ≥ 1. This is the high-work end of our retention frontier for the single bit, within the same γ ≥ 1 restriction.
6. **Feedback, §II B, Eqs. 41–49.** If the output may act back on the input, the circuit transmits close to 1 bit at arbitrarily small σ̂, and at σ̂ = 0 the formal optimum is a frozen "dead" circuit (Eq. 45). The input is then no longer an autonomous signal. This shows that our no-feedback assumption is essential: no dissipation bound on delayed information can hold once feedback onto the signal is allowed.

## Comparison grid

| Item | This paper |
| --- | --- |
| Input dynamics | Binary symmetric telegraph (no-feedback model); its rate u is a *design variable* |
| Feedback onto signal | Excluded in §II A; included in §II B |
| Performance measure | Mutual information I[x_t; z_0] at a delay τ (in units of the slowest relaxation time) |
| Resource | Total steady-state entropy production rate, per relaxation time |
| Device class | One binary output (2 rates in §II A; 4-state joint chain); no multi-state or multi-mode devices |
| Operating conditions | Steady state (§II); optimized or adversarial initial conditions (§III) |
| Optimality type | Numerical optimization within the model, plus analytical asymptotics (σ̂ ≪ 1, σ̂ ≫ 1, τ ≪ 1) |

**Specific questions.**
- (i) *Information about a delayed input versus dissipation:* **yes, within the 2-state output model** (Eqs. 12–13, 24–30, Fig. 3). This is an optimum over that model's rates, not a bound over devices.
- (ii) *Delay-dependent factor with a relaxation rate tuned to the delay:* **yes, for γ ≥ r.** Eq. 27 is √(log 2)·f_τ(γ)/√q(γ), and Eqs. 28 and C10 give the delay-dependent optimal rate. Their unit convention effectively restricts it to γ ≥ r, so their c(τ)² equals our G(rh) only for rh ≤ (1+√5)/4. There is no statement that multi-state devices cannot do better.
- (iii) *Driving cannot help retention near equilibrium:* **no.** Without feedback a 2-state output has no non-gradient driving to compare. Their feedback result is a different question, because the signal is no longer autonomous.
- (iv) *Prediction identity C_future(u) = e^{−2ru}C:* **not stated.**

## Relationship to this project

This is the closest prior art found so far for the [weak-coupling retention proposition](../03_Theory/Weak-coupling%20retention.md).
- **Single-bit retention ratio.** For a single passive bit, their Eqs. 24–30 already contain the leading-order delayed-information-per-dissipation ratio f_h(γ)²/q(γ). They optimize it over the relaxation rate as a function of delay, and they give the τ_c and small-delay asymptotics.
- **Sharpness family at h = 0.** Their τ = 0 analysis (Eqs. 14–17) also contains our direct-memory sharpness family for the current target.
- **What we did not locate in this paper:**
  - an upper bound valid for *all* finite-state passive devices, which is the multi-mode weighted-average step and the claim that no device beats the best single mode;
  - the extension to driven devices with an equilibrium base, including fuel;
  - the MSE/F-function formulation, C ≤ F⁻¹(b) as a bound over the class;
  - the region γ < r, needed for G(rh) when rh > 0.809;
  - the Jeffreys formulation and its conjecture.

## Research implication

- **Retention note.** The [weak-coupling retention note](../03_Theory/Weak-coupling%20retention.md) and the "Not located" line of the [tracking-bound note](../03_Theory/Thermodynamic%20tracking%20bound.md#relationship-to-prior-work) should credit this paper. The single-bit weak-dissipation delayed-information frontier, its delay-tuned optimal relaxation rate, the threshold delay (1+√5)/4 and the small-delay constant a₀ are known for γ ≥ r. Our G(rh) differs only by also allowing γ < r, which matters for rh > 0.809.
- **What remains unlocated.** The remaining candidate content is the class-wide statement: single-mode optimality over arbitrary finite passive devices and over driven devices with an equilibrium base.
- **Before any novelty statement.** Read the journal version and the 2019 Entropy follow-up first. *(Done 29 November 2026: the journal version matches v1 in the parts compared, above; the follow-up adds no class-wide bound, see [Szymańska-Rożek et al. 2019](Szymanska-Rozek%20et%20al%202019.md).)*
