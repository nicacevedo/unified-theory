# Chen and Limmer 2026 — entropy production bounds the lag error of reversible Markov networks

Songela W. Chen and David T. Limmer, *Entropy Production Bounds the Accuracy of Computation in Markov Networks*, [arXiv:2608.23764v1](https://arxiv.org/abs/2608.23764), dated 24–26 August 2026 [cond-mat.stat-mech]. The PDF has 38 pages: a 6-page Letter plus the "Supporting Material", which is numbered S1 onward. This is a preprint; peer-review status was not established here.

**Reading scope (29 November 2026).** The full PDF text of v1 was read, main text and supplement. That covers Supplement §I (Pinsker, entropy production, modified log-Sobolev, Eqs. S.1–S.29), §II (quadratic bound, Eqs. S.30–S.47), §III (properties of τ_m, Eqs. S.48–S.65), §IV (trained networks), §V (four biochemical models, random protocols, how the bounds were computed) and §VI (numerics). A few pages of §V (supplement pp. 26–29) were partially lost in text extraction; they describe the NPQ model only. The derivations in §§I–III were followed line by line. They are short and appear correct under the stated assumptions. No numerical result was reproduced.

## Setting and results

**Setting (Eqs. 2–6).**
- *Dynamics.* A finite-state continuous-time Markov chain ṗ = pW[λ(t)], driven by a **deterministic input protocol λ(t)**. For each frozen λ the generator satisfies detailed balance with respect to π(λ) (Eq. 3). Every allowed device is therefore "passive" in this repository's sense: rates come from an input-dependent energy landscape (Eq. 19, Eq. S.73–S.74), with no fuel and no non-conservative driving.
- *Output.* The *ensemble* readout r̂(t) = a·p(t), where a_i ∈ {0,1} marks output states.
- *Target.* r(t) can be a function of the current input (Eq. 20) or of its history (Eq. 21, S.77).
- *Error.* The deterministic error ε(t) = r(t) − r̂(t) splits into a representation error ε_rep = r − a·π[λ(t)] and a lag error ε_lag = a·(p − π[λ(t)]) (Eqs. 5–7).

**Results.**
- **Eq. 12 / S.23 (exact).** ε_lag² ≤ σ/(4α₀). Here σ is the Schnakenberg entropy-production rate of p(t) under the frozen generator, which equals −dD[p‖π]/dt (Eqs. 10–11, S.13). α₀ is the modified log-Sobolev constant of W[λ(t)]. The proof is Pinsker (S.6) followed by the modified log-Sobolev inequality D ≤ σ/(2α₀) (S.22).
- **Eq. S.29.** A spectral-gap version: ε_lag² ≤ σ/(2π_min ω).
- **Eq. 1 / S.43 (leading order in h = p/π − 1).** ε_lag² ≤ τ_m σ, with τ_m = ∫₀^∞⟨ā(0)ā(t)⟩dt = Σ_n c_n²/ω_n (Eqs. 17, S.56, S.60). τ_m is the integrated equilibrium autocorrelation of the centred observable under the frozen generator. Equality holds iff p − π ∝ πq, with q = −W⁻¹ā (S.45–S.47).
- **History-dependent targets (Fig. 1, p. 3).** Representation and lag errors are large and anticorrelated, so ε² ≪ ε_rep² + ε_lag². Eq. 7 is therefore only an upper bound on the total error.

**Assumptions relevant to time-dependent inputs (supplement).**
- The input is a deterministic trajectory. "Random protocols" (Supplement §V E) are sampled ensembles of deterministic trajectories: smooth pulse trains, or Gamma-distributed light/dark segments. Each protocol is analysed separately; the paper takes no average over a stationary input process.
- The device distribution p(t) is the law conditioned on that protocol.
- σ and τ_m are evaluated pointwise in time with the frozen generator. The integrated comparison is E_lag = ∫ε_lag² dt ≤ ∫τ_m σ dt (Eqs. 22–23).
- No assumption of stationarity, Markov input statistics or a decoder appears.

## Comparison grid

| Item | This paper |
| --- | --- |
| Input dynamics | Deterministic protocol λ(t); arbitrary, not a stochastic process |
| Feedback onto signal | None (protocol prescribed) |
| Performance measure | Squared lag error of the ensemble output a·p(t), relative to the frozen equilibrium; no information measure, no Bayes estimator |
| Resource | Instantaneous entropy production rate σ(t) of the device (equals heat flow/θ plus the system-entropy change for this driven, detailed-balanced device) |
| Device class | Arbitrary finite reversible (detailed-balanced at each λ) networks; binary-indicator output observable |
| Operating conditions | Transient, protocol-driven; no stationary input ensemble |
| Optimality type | Analytical inequalities (exact log-Sobolev bound; leading-order Cauchy–Schwarz bound with an equality condition); numerical checks on trained and biochemical models |

**Specific questions.**
- (i) *A bound on information about a delayed input in terms of dissipation:* **no.** A delayed target such as r(t) = λ(t − h) fits their history-dependent class. Their bound, however, limits the lag ε_lag from *above*. It gives a lower bound on the error only through the triangle inequality |ε| ≥ |ε_rep| − |ε_lag| ≥ |ε_rep| − √(τ_m σ), which the paper does not state.
- (ii) *A delay-dependent factor like G(rh):* **no.** τ_m = Σ c_n²/ω_n is a mode-weighted memory time of the device, with the same spectral structure as our weak-coupling proposition. It does not involve the target delay or the input statistics, and it can be made arbitrarily large by slow modes. No device-independent delay factor follows.
- (iii) *Driving cannot help retention near equilibrium:* **no.** Driving is excluded by assumption (Eq. 3).
- (iv) *Prediction identity:* **no.**

**Can the lag bound be mapped to delayed-target Bayes MSE under total work?** Not without new arguments. In our [model class](../03_Theory/Thermodynamic%20tracking%20bound.md#model-class), condition on the input history and take p(t) = P(Z_t | X history), π = π(X_t). Their Eq. 1 then applies pathwise to the device's conditional law. Four gaps remain.
1. *Different estimator.* Their output a·p(t) is the history-conditioned *mean* of an indicator. Our MSE concerns the Bayes estimator E[X_{t−h} | Z_t] from a single sample of Z_t, which averages over histories. Neither error controls the other in general.
2. *Different entropy production.* Their σ is the entropy production of the history-conditioned law. Its average over stationary histories is not obviously equal to our W_tot/θ = Q̇/θ. The difference involves the information term in the subsystem second law, and we have not computed it.
3. *Wrong direction.* Their inequality bounds the lag from above. To bound our accuracy from above one needs a lower bound on the error, which requires the triangle-inequality step above and a lower bound on the representation error.
4. *No delay factor.* τ_m depends on the device, so no device-independent factor like G(rh) results.

The strongest connection is structural. Both their Eq. S.60 and our linear-response proposition weight relaxation modes by squared overlaps and inverse rates, and both use Cauchy–Schwarz with an alignment equality condition.

## Relationship to this project

- **Close prior art.** This is close prior art for "dissipation × memory time bounds tracking error" in reversible networks, and for the mode-weighted structure of the weak-coupling retention proposition.
- **What it does not contain:** our stationary single-sample Bayes MSE, the work boundary W_tot, the factor G(rh), driven devices, or a statement over a stationary signal ensemble.
- **Earlier note superseded.** The earlier statement in the [tracking-bound note](../03_Theory/Thermodynamic%20tracking%20bound.md#relationship-to-prior-work) that the supplement was "not independently audited" is now superseded by this reading for §§I–III.

## Research implication

A mapping would need three things:
- a lower bound on the representation error of a current-input equilibrium for a delayed target;
- the history average of their σ compared with W_tot/θ;
- a passage from the ensemble readout to the single-sample Bayes estimator.

None of these is supplied by the paper. Until such a mapping is written and checked, treat the result as related rather than implying the repository's results.
