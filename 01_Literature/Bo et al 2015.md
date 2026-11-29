# Bo, Del Giudice and Celani 2015 — thermodynamic limits to information harvesting by sensory systems

Stefano Bo, Marco Del Giudice and Antonio Celani, *Thermodynamic limits to information harvesting by sensory systems*, J. Stat. Mech. (2015) P01014, [doi:10.1088/1742-5468/2015/01/P01014](https://doi.org/10.1088/1742-5468/2015/01/P01014) (journal reference confirmed through Crossref, 29 November 2026). Preprint: [arXiv:1408.5128](https://arxiv.org/abs/1408.5128) (v2 is the latest version).

**Reading scope.**
- *Earlier reading.* An earlier partial reading of an HTML rendering is recorded in the [retention conjecture module](../03_Theory/Nonlinear%20retention%20conjecture.md#prior-work-on-past-information-and-retention-frontiers).
- *First check (29 November 2026).* The arXiv PDF text, pp. 1–7, was read: definitions, Eqs. 1–8 and the start of the biochemical example. The proofs section (pp. 12–14) was located but only skimmed.
- *Second check, full text (29 November 2026, later).* The arXiv v2 LaTeX source (file dated July 2015) was read in full, including the whole Proofs section: "Information as a Kullback–Leibler distance", "Jarzynski identities", "Information at the steady state", "The equilibrium case", "Learning rate" and "Entropy production and chemical forces". Every step of the quenched fluctuation-theorem proof was checked by hand. Equation numbers below follow the arXiv text; the journal version was not compared.

## Results checked

- **Eq. 1.** I_n = i(x_n : {y_0,…,y_{n−1}} | y_n) is the memory's pointwise information about the sensory history beyond the current sensory state. Here y is the sensor (in our setting, the signal X) and x is the memory (our Z).
- **Eq. 2.** ⟨I_n⟩ is an average KL divergence between p(x_n | y_0,…,y_n) and p(x_n | y_n).
- **Eqs. 3–4.** S_n = −ln[p(x_n,y_n)/p(x_0,y_0)] + Σ_k ln[p(z_{k+1}|z_k)/p(z_k|z_{k+1})], where z = (x,y). The same one-step kernel is evaluated forward and backward. S^Y_n has the same form for y alone. **Both include the boundary (system-entropy) term.** At stationarity its average vanishes.
- **Eq. 5.** The fluctuation theorem ⟨e^{−S_n + S^Y_n + I_n}⟩ = 1.
- **Eq. 6.** Consequently ⟨S_n⟩ − ⟨S^Y_n⟩ ≥ ⟨I_n⟩ ≥ 0, where S_n is the entropy production of the whole sensor–memory chain and S^Y_n that of the sensor alone.
- **No feedback, equilibrium.** If the memory does not feed back, then at equilibrium I_n = 0. In the bipartite case the memory then holds no information even about the current sensor state (p. 6; proved in "The equilibrium case").
- **Eqs. 7–8.** At steady state σ ≥ ⟨I_1⟩, which recovers the learning-rate bounds.

## Assumptions of Eqs. 5–6 (second check)

- **Only no feedback is used.** The proof uses p(x′,y′|x,y) = p(x′|x,y,y′)·p(y′|y), the authors' "no feedback" condition (Proofs, first display). It follows that y alone is Markov and that x given the y-path is a Markov chain.
- **Bipartite structure is not needed** for Eqs. 5–6. It is used only for the stronger equilibrium statement (memory independent of the sensor).
- **Any initial law.** The quenched identity ⟨e^{−S+S^Y+I} | y_0,…,y_n⟩ = 1 (Proofs, "Jarzynski identities") holds for every initial p(x_0,y_0). The initial law enters only through the boundary term of S_n and cancels in the proof. It may therefore be the joint stationary law, in which x_0 is already correlated with the sensor's history before time 0. In that case I_n concerns only the window y_0,…,y_{n−1}: the earlier history is marginalized. The authors use exactly this stationary start ("if the measurement begins when the system is at the steady state", and the "Information at the steady state" paragraph).
- **Discrete time, time-homogeneous kernel.** The text states that "the results extend obviously to continuous-time Markov processes and diffusive systems" (paragraph "The amount of harvested information"). No continuous-time proof is given. The biochemical example nevertheless evaluates D_KL(p(x_t | y_{[0,t]}) ‖ p_ss(x_t | y_t)) along continuous-time receptor paths (caption of the single-trajectory figure).
- **Reciprocal support.** S_n is finite only if every allowed step has an allowed reverse. Otherwise the bound is trivial.

## Continuous-time window version (derived here; Claude, 29 November 2026)

**Claim.** Take a stationary continuous-time finite Markov jump process (X, Z) with autonomous X. Then I(X_{[t−h,t)}; Z_t | X_t) ≤ h·(σ − σ_X), where σ and σ_X are the stationary entropy-production rates of the joint process and of X. For a two-state X, σ_X = 0 because every stationary two-state chain is reversible.

**Proof sketch.**
1. Sample the process at spacing Δ = h/2^m and apply Eq. 6 to the sampled chain with a stationary start. This gives I(Z_t; samples of X | X_t) ≤ n·K_Δ − n·K^X_Δ, where n = h/Δ. Here K_Δ = KL(P(z_0,z_Δ) ‖ P(z_Δ,z_0)) is the two-time asymmetry of the sampled joint chain, and K^X_Δ is the same quantity for X.
2. A first-order expansion gives K_Δ = σΔ + o(Δ). The terms in ln π cancel because, at stationarity, inflow equals outflow at every state. Hence n·K_Δ → hσ, and likewise n·K^X_Δ → hσ_X.
3. The dyadic samples are nested, so the left side increases with m. The samples generate the σ-algebra of the right-continuous path. Mutual information is continuous along increasing σ-algebras (the Dobrushin/Pinsker theorem), so the left side converges to I(X_{[t−h,t)}; Z_t | X_t). ∎

This is our completion of the authors' "extend obviously" remark. It does not use the path-KL identity of §4a. It also gives a device-dependent sharpening. Take n = 1, so that only the two endpoint samples of X are kept. Then I(Z_t; X_{t−h} | X_t) ≤ K_h, and K_h ≤ hσ by data processing. For a finite ergodic device K_h → 0 as h → ∞. This sharpening is our observation and has not been checked numerically.

## Comparison grid

| Item | This paper |
| --- | --- |
| Input dynamics | Markov sensory process, autonomous (no feedback) |
| Feedback onto signal | Excluded for the main conclusions |
| Performance measure | Information about the *past history* beyond the current sensory state (Eq. 1); learning rate |
| Resource | Total entropy production minus sensory-layer entropy production |
| Device class | General Markov chains (Eqs. 5–6); bipartite only for the equilibrium-independence corollary; biochemical example |
| Operating conditions | Any initial law; stationary start used explicitly |
| Optimality type | Analytical inequality (fluctuation theorem) |

**Specific questions** (revised after the second check).
- (i) *A bound on information about a delayed input in terms of dissipation:* **yes, conditionally.** Using the continuous-time version above, Eq. 6 gives I(Z_t; X_{[t−h,t)} | X_t) ≤ h·σ for the symmetric telegraph. Here σ is the joint entropy-production rate, which equals b in our accounting. This is stronger than the earlier statement I(Z_t; X_{t−h} | X_t) ≤ hσ.
- (ii) *A delay-dependent factor like G(rh):* **no.**
- (iii) *Driving cannot help retention near equilibrium:* **no.**
- (iv) *Prediction identity:* **no.** The paper does use the related no-feedback fact I(x_k : {y_k,…,y_n}) = I(x_k : y_k) (p. 5; proved in "The equilibrium case").

## Relationship to the change-detection bound D6 (second check)

D6 is stated in the [temporal change note](../03_Theory/Temporal%20change%20detection.md#4a-a-uniform-arrow-of-time-bound-proved), §4a. It reads: for the symmetric telegraph, every finite device and every statistic F of the flip times in (t−h,t], I(F; Z_t) ≤ hσ.

**Verdict: the inequality is a short corollary of Eq. 6.** Each step below was checked.
1. **I(F; Z_t) ≤ I(F; Z_t, X_t) = I(F; X_t) + I(F; Z_t | X_t).** This is the chain rule.
2. **I(F; X_t) = 0.** X_{t−h} is uniform and independent of the flip configuration T on (t−h,t], which is a rate-½ Poisson process. Since X_t = X_{t−h}(−1)^{N(T)}, we get P(X_t = x | T) = ½. Hence X_t ⊥ T, and so X_t ⊥ F. This step uses symmetric flip rates and stationarity.
3. **I(F; Z_t | X_t) ≤ I(X_{[t−h,t)}; Z_t | X_t).** F is a function of the path, so conditional data processing applies.
4. **I(X_{[t−h,t)}; Z_t | X_t) ≤ h(σ − σ_X) = hσ.** This is Eq. 6 in its continuous-time version above.

**How the two routes compare.**
- *Repository proof.* The path-reversal proof in §4a is an independent alternative proof.
- *Wider scope of this route.* Steps 1–4 give the stronger conditional bound I(F; Z_t | X_t) ≤ hσ. The conditional path bound needs no symmetric rates. For an asymmetric stationary telegraph the same chain gives I(F; Z_t) ≤ I(F; X_t) + hσ, where I(F; X_t) does not depend on the device.
- *Limit of the repository route.* The §4a route needs F(RT) ⊥ (X_{t−h}, Z_{t−h}), which fails for asymmetric rates.
- *What this paper does not give.* The repository's corollary KL(P(X_{t−h},Z_t) ‖ P(X_t,Z_{t−h})) ≤ hσ is not in this paper. It follows from the path-KL identity by standard coarse-graining (compare [Kawai et al. 2007](Kawai%20et%20al%202007.md) and [Roldán and Parrondo](Roldan%20and%20Parrondo%202010-2012.md)).
- *No assumptions beyond D6's.* Neither route needs bipartite structure. Both need an autonomous input.

**The estimation corollary is the same.** Binary Pinsker gives Var(E[Y|Z_t]) ≤ 2I. In our units ρ = E[Y] = e^{−h}, so P(Y = −1) = p = (1−e^{−h})/2 and 2p(1−p) = (1−e^{−2h})/2. Hence D_h ≤ hσ/(2p(1−p)) = [2h/(1−e^{−2h})]·σ, and σ = b. The form p = (1−e^{−2h})/2 is correct only if each flip direction has rate 1 (ρ = e^{−2h}). It is the same bound with time rescaled.

## Relationship to this project

- **Observations already in the paper.**
  - The b = 0 case of our Jeffreys conjecture is contained in it: equilibrium plus bipartite structure means no information even about the present.
  - Our path-reversal inequality is an instance of Eq. 6.
  - The change-detection bound D6 is a corollary of it (see above).
- **What it does not contain:** delayed-target MSE, unconditional delayed information, a retention factor, or the observation F ⊥ X_t that turns the conditional bound into an unconditional one for change statistics.

## Research implication

- Credit Eq. 6, and the equilibrium corollary on p. 6, wherever the repository uses the b = 0 case, the path-reversal bound or D6.
- State D6 as "a corollary of Bo et al. Eq. 6 (continuous-time stationary version), with an independent path-reversal proof". Do not present it as a new inequality.
