# Becker, Mugler and ten Wolde 2015 — optimal prediction by cellular signalling networks

Nils B. Becker, Andrew Mugler and Pieter Rein ten Wolde, *Optimal Prediction by Cellular Signaling Networks*, Phys. Rev. Lett. **115**, 258103 (2015), published 17 December 2015, [doi:10.1103/PhysRevLett.115.258103](https://doi.org/10.1103/PhysRevLett.115.258103) (metadata checked through Crossref). Preprint: [arXiv:1512.02124v1](https://arxiv.org/abs/1512.02124), 7 December 2015. The arXiv PDF contains the Letter (5 pages) and the supplementary information (pages S1 onward).

**Reading scope (29 November 2026).** The full Letter was read, along with the SI sections "Instantaneous response is optimal for noiseless Markovian signals" (Eqs. S1–S2), "Optimal prediction of Gaussian signals by linear networks" (Eqs. S3–S5), "Exponential response kernels" (Eq. S6) and "Optimal kernels for Markovian signals" (Eqs. S13–S15). The non-Markovian kernel derivations, the network implementations and the chemotaxis simulation details in the SI were not read. The repository's [shared baseline](../03_Theory/Shared%20temporal%20estimation%20baseline.md#predicting-a-future-telegraph-signal) previously recorded main-text pages 1–3 only.

## Model and results

**Model.**
- *Signal.* The input s(t) is a stationary Gaussian process: Markovian (OU, r_s = e^{−λt}) or an oscillator family. It is observed through additive white input noise, ℓ = s + ξ.
- *Responder.* A deterministic linear responder, x(t) = ∫k(t')ℓ(t−t')dt'. There is no feedback onto the input.
- *Performance.* The predictive information I[x, s_τ] = −½log(1 − r²_{xs_τ}) about the **future** value s(t+τ). The correlation is r_{xs_τ} = Ψ(τ)/[Σ+Ξ]^{1/2}, with overlap Ψ(τ) = ∫₀^∞k(t)r_s(t+τ)dt (Eq. 1 / S5).
- *Resource.* None: no energy or dissipation appears.

**Results relevant here.**
- **SI Eqs. S1–S2.** With no feedback, p(s_τ, x | s, t) = p(x | s, t)p(s_τ | s, t) whenever the input is Markovian. So x ↔ s ↔ s_τ is a Markov chain, and I[x, s_τ] ≤ I[s, s_τ]. Predicting the future of a Markov input therefore cannot beat estimating the present. This is the structural ingredient of our prediction identity.
- **SI Eq. S6.** For an OU signal and an exponential kernel, r_{xs}(τ) = e^{−λτ}[(μ+λ)(1+ϑ²(μ+λ)/2)/μ]^{−1/2}. The predictive correlation factorizes as e^{−λτ} × (current-target correlation), so r² decays as e^{−2λτ}. The optimal response speed μ_ti = (2λ/ϑ² + λ²)^{1/2} is independent of τ.
  - For any kernel with Markov r_s, Ψ(τ) = e^{−λτ}Ψ(0) follows immediately from Eq. S5. This general-kernel step is our observation; the paper states it only through the optimal kernel, Eq. S14, which carries a constant factor e^{−λτ}.
- **Non-Markovian signals (main text, Figs. 2–3).** A *lagging* response that reads out s(t − Λ) can be optimal, because r_s(Λ+τ)² > r_s(τ)². This is a past-reading mechanism, but the target is still the future.

## Comparison grid

| Item | This paper |
| --- | --- |
| Input dynamics | Stationary Gaussian, autonomous (Markovian OU or oscillator) |
| Feedback onto signal | Excluded (stated assumption in the SI) |
| Performance measure | Predictive mutual information, equivalently the Wiener MSE for Gaussian signals, about a future value s(t+τ) |
| Resource | None (noise strength only) |
| Device class | Linear kernels (exponential single layer; general kernels via Wiener–Hopf) |
| Operating conditions | Stationary |
| Optimality type | Exact Wiener–Kolmogorov optimum over linear kernels; analytical for Markovian signals |

**Specific questions.**
- (i) *A bound on information about a delayed input in terms of dissipation:* **no.** There is no dissipation and no past target.
- (ii) *A delay-dependent factor like G(rh):* **no.** For Markov signals the optimal speed is τ-independent. For oscillatory signals the optimal speed depends on τ, but that is a signal-correlation effect with no energetic cost.
- (iii) *Driving cannot help retention near equilibrium:* **no.**
- (iv) *Prediction identity:* **essentially yes, for Gaussian/OU signals.** SI Eqs. S1–S2 give the conditional independence for any Markov input and any non-feedback responder. Eq. S6 (and S14) give the factor e^{−λτ} in the predictive correlation. Our telegraph statement C_future(u) = e^{−2ru}C follows from the same conditional independence together with E[X_{t+u} | X_t] = e^{−ru}X_t. The paper does not state it for binary signals or for MSE capacity.

## Relationship to this project

Our future-target corollary, C_future(u) = e^{−2ru}C with the same fast-memory family optimal for every u, should be described as an elementary consequence of a known Markov-chain argument (Becker et al. SI Eqs. S1–S2). It is not a new observation. The paper has no thermodynamic content.

## Research implication

- Cite SI Eqs. S1–S2 and S6 in the [future-target corollary](../03_Theory/Thermodynamic%20tracking%20bound.md#corollaries) and in the [shared baseline](../03_Theory/Shared%20temporal%20estimation%20baseline.md#predicting-a-future-telegraph-signal).
- No further reading is needed for the retention question.

## Addendum (29 November 2026): derivative-sensing statements

Read for the temporal change-detection question; source is the ar5iv rendering of the main Letter and SI (first ~75% of the text).

- **Abstract:** "At low noise, these kernels exploit the signal derivative for extrapolation." Fig. 2D/3A: optimal kernels for low-noise, *non-Markovian* (oscillatory, η < 2) signals have "a sharply-peaked positive lobe followed by an undershoot", i.e. they estimate current value plus derivative. SI Eq. S17: in the noiseless limit the kernel is a δ plus a δ̇ term.
- For **Markovian** signals the optimal kernel stays exponential (SI Eqs. S14–S15): no derivative-taking. For the telegraph signal this means derivative/change information is not useful for *prediction*, consistent with the Markov argument above.
- **Chemotaxis (Fig. 4):** the adaptive kernel "integrates to 0" and "takes a time-derivative of the signal"; predictive information about the change s_τ − s correlates with chemotactic speed.
- Implementation remarks: incoherent feedforward gives a single undershoot; negative feedback gives oscillatory kernels.
- **No energy or dissipation** in the portion read.
- **For H2:** the bilobed kernel is a *linear* two-timescale comparison giving a *signed* derivative (odd in the input). An *unsigned* change target such as X_t·X_{t−h} = 1 − (X_t − X_{t−h})²/2 needs an additional even nonlinearity (squaring or rectification) after the linear comparison. The paper does not address this.
