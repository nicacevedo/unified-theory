# Tjalma et al. 2023 — cost and information in cellular prediction

Age J. Tjalma, Vahe Galstyan, Jeroen Goedhart, Lotte Slim, Nils B. Becker and Pieter Rein ten Wolde, *Trade-offs between cost and information in cellular prediction*, Proc. Natl. Acad. Sci. U.S.A. **120**(41), e2303078120 (2023), [doi:10.1073/pnas.2303078120](https://doi.org/10.1073/pnas.2303078120); open access as [PMC10576116](https://pmc.ncbi.nlm.nih.gov/articles/PMC10576116/). The paper was received 23 February 2023 and accepted 23 August 2023. A preprint version is [arXiv:2301.03964](https://arxiv.org/abs/2301.03964); its version was not compared. The task brief guessed different authors (Floyd, Dinner, Murugan); the metadata from Europe PMC and the PMC record confirm the authors listed above.

**Reading scope (29 November 2026).** The full main text was read from the Europe PMC full-text XML: Significance, Introduction, Results (Markovian signals, push–pull network, chemical power, non-Markovian signals, chemotaxis, comparison with experiment) and Discussion. **The SI Appendix was not read**, including its sections C (Gaussian information bottleneck), E (push–pull in the linear-noise approximation) and F (chemotaxis model). Equation numbers below refer to the main text.

## Model and results

**Model.**
- *Signal and response.* Linear(ized) signalling with Gaussian statistics. The output is x(t) = ∫k(t−t')ℓ(t')dt' + η_x (Eq. 1). The input ℓ is a stationary Gaussian process: an Ornstein–Uhlenbeck signal (Eq. 3) or a damped-oscillator signal (Eqs. 8–9). There is no feedback onto the signal.
- *Targets.* The **future** input ℓ(t+τ), or the future derivative v(t+τ).
- *Performance.* The predictive information I_pred = I(x₀; ℓ_τ). It is compared with the past information I_past = I(x₀; L_p) through the information bottleneck (Eq. 2).
- *Resource.* C = λ(R_T + X_T) + c₁X_TΔμ/τ_r (Eq. 7): protein synthesis plus the chemical power of the push–pull cycle, which scales as X_TΔμ/τ_r.
- *Devices.* Specific architectures in the linear-noise approximation: a push–pull network (Eqs. 5–6) and an MWC chemotaxis model (Eqs. 15–17).

**Results relevant here.**
- *Markovian signal (Eq. 4).* For an OU signal, the information-bottleneck-optimal kernel is a delta function: copy the current input. The paper states that "while the magnitude of I_pred depends on the forecast interval τ, the optimal design does not, because the signal is Markovian." This is the Gaussian counterpart of the factorization behind our prediction identity. The explicit formula is presumably in the SI, which was not read.
- *Resource trade-off (Figs. 2–4).* Reaching the information bound needs τ_r → 0, where the chemical power diverges. Under a resource constraint the optimal integration time τ_r is finite, set by a trade-off between time averaging and the "age" of the samples.
- *Non-Markovian signals.* For the oscillator signal in the limit ω₀ ≪ τ_v⁻¹, the optimal kernel for predicting the future derivative is perfectly adaptive (Eqs. 10–12). Finite resources give an optimal methylation time, with τ_m^opt ∼ 1/C quoted from SI Eq. S138.

## Comparison grid

| Item | This paper |
| --- | --- |
| Input dynamics | Stationary Gaussian (OU, damped oscillator); autonomous |
| Feedback onto signal | Excluded |
| Performance measure | Predictive mutual information about a *future* value (τ > 0), versus past information |
| Resource | Protein copy number plus chemical power of the driven cycle (Eq. 7) |
| Device class | Specific linear(ized) architectures: push–pull and an MWC chemotaxis model |
| Operating conditions | Stationary |
| Optimality type | Gaussian information-bottleneck bound on I_pred given I_past (exact for Gaussian signals), plus numerical optimization of architecture parameters under a cost |

**Specific questions.**
- (i) *A bound on information about a delayed input in terms of dissipation:* **no.** The targets are future, not past. The power cost enters as a cost model, not as a thermodynamic bound.
- (ii) *A delay-dependent factor like G(rh):* **no.** For Markovian signals the optimal design is explicitly *independent* of the forecast interval. That is consistent with our future-target corollary, where the same fast-memory family is optimal for every horizon u.
- (iii) *Driving cannot help retention near equilibrium:* **no.**
- (iv) *Prediction identity:* the Gaussian analogue appears qualitatively in the main text: for a Markovian signal the forecast interval changes only the magnitude of I_pred. An explicit e^{−2τ/τ_ℓ} formula was not seen in the main text and the SI was not checked. See [Becker et al. 2015](Becker%20et%20al%202015.md), SI Eq. S6, for an explicit correlation factor e^{−λτ}.

## Relationship to this project

- **Future targets.** The paper supports our [future-target corollary](../03_Theory/Thermodynamic%20tracking%20bound.md#corollaries) only qualitatively: for a Markov signal, prediction reduces to estimating the present.
- **Different resource accounting.** Its resource accounting combines protein cost and chemical power and is architecture-specific, so it neither implies nor contradicts our work bounds.
- **Past targets not treated.** Delayed (past) targets are not studied.

## Research implication

- Cite the paper as related work for "future targets of Markov signals reduce to the current target" and for finite-resource optimal integration times.
- Read SI sections C2 and E before claiming more.
