# Ohga, Ito and Kolchinsky (2023): thermodynamic bound on the asymmetry of cross-correlations

**Source:** Naruo Ohga, Sosuke Ito and Artemy Kolchinsky, "Thermodynamic Bound on the Asymmetry of Cross-Correlations," *Phys. Rev. Lett.* **131**, 077101 (2023). [doi:10.1103/PhysRevLett.131.077101](https://doi.org/10.1103/PhysRevLett.131.077101); [arXiv:2303.13116v4](https://arxiv.org/abs/2303.13116) (23 August 2023).

**Reading status (revised 29 November 2026).** First pass: abstract and metadata only. **Second pass (same day):** full arXiv v4 HTML read through text extraction, in two parts: the main text (Eqs. 1–12, including the signal-transduction application and Discussion) and the appendices, including Appendix C (finite lag) and Appendix D. Proofs (Appendices A–B) were not audited step by step. The extraction does not mark which appendices are the journal's Supplemental Material.

Also read (main results through text extraction): Jie Gu, "Thermodynamic bounds on the asymmetry of cross-correlations with dynamical activity and entropy production," [arXiv:2312.00354v2](https://arxiv.org/abs/2312.00354) (April 2024; no journal reference listed).

## Content

- **Setting:** a finite-state stationary Markov jump process with arbitrary state observables a_i and b_i. The appendix notes the implicit assumptions: nonzero denominators and at least one cycle.
- **Eq. 1:** C^τ_ba = ⟨b(t+τ)a(t)⟩.
- **Eq. 2:** normalised asymmetry χ_ba = lim_{τ→0} (C^τ_ba − C^τ_ab) / [2√(Δ_τC_aa · Δ_τC_bb)], with Δ_τC_aa = C⁰_aa − C^τ_aa. This is a **short-lag** quantity.
- **Eq. 3 (main bound):** |χ_ba| ≤ max_c tanh(F_c/2n_c)/tan(π/n_c) ≤ max_c F_c/(2π). The maximum runs over simple cycles c with n_c states and **cycle affinity** F_c. The bound uses the maximum cycle affinity, not the entropy production rate. It can be saturated far from equilibrium; for unicyclic systems this requires uniform affinity and observables forming a regular polygon.
- **Eq. 8:** a tighter form, in which n_c counts the changes of the joint value (a,b) around the cycle.
- **Eq. 9 (bipartite observables):** |χ_ba| ≤ max_c n_c tanh(F_c/2n_c)/4 ≤ max_c F_c/8.
- **Eq. 12 (signal transduction):** model with an ON/OFF receptor a, an inactive/active downstream protein b, a four-state bipartite chain and one cycle of affinity Δμ/k_BT. Result: |χ_ba| ≤ tanh(Δμ/8k_BT) ≤ Δμ/8k_BT. The authors call χ_ba "a simple and natural measure of directed information flow". It is **not** a mutual information, transfer entropy or learning rate.
- **Finite lag (Appendix C, Eqs. S37–S38):** the same bound is **conjectured** for all τ > 0, supported by 10⁶ random systems without exception. The analytical proof is left open (also in the Discussion).
- **Gu (Eqs. 8–9):** bounds the zero-lag normalised asymmetry by √(σ/A)-type expressions, where σ is the entropy production rate and A the dynamical activity. One bound is proved for unicyclic networks and conjectured in general; the other is general. There is no finite-lag bound and no mutual information.

## Relation to this repository

- **No mutual-information bound.** The paper contains no bound of the form I(feature of input history; Z_t) ≤ window × entropy production. It also has no mutual-information statement about a sensor's knowledge of a temporal feature of an autonomous input.
- **The §4a bound does not follow from Eq. 3.** The §4a bound in the [temporal change note](../03_Theory/Temporal%20change%20detection.md) is I(X_tX_{t−h}; Z_t) ≤ h·σ. Ohga et al. bound a normalised, short-lag correlation asymmetry by cycle affinity, which is an intensive quantity independent of rates. The §4a bound is a finite-window mutual information bounded by entropy production times window length, and it relies on signal autonomy.
- **Different targets.** The target X_tX_{t−h} is symmetric under the global flip. Its relevant correlations, such as ⟨Z_t X_t X_{t−h}⟩, are three-point correlations, not the two-point asymmetry that Ohga et al. treat.
- **Shared message.** Both results say that time-asymmetric statistics cost dissipation. Neither implies the other.
- Ohga et al. should be cited as related work on "thermodynamic cost of directed or temporal statistics", together with Roldán et al. 2015.
