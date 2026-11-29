# Raux, Maier and Seifert 2026 — entropy production lower bound from correlation asymmetry at any lag

Paul Raux, Alexander M. Maier and Udo Seifert, *Lower bounds on entropy production from dynamical correlation functions*, [arXiv:2608.03619v2](https://arxiv.org/abs/2608.03619), v1 4 August 2026, v2 12 October 2026. This is a preprint; no journal reference is listed.

**Reading scope (29 November 2026).** The arXiv v2 PDF text was read for: abstract, §§I–III (setup, Eqs. 1–18; the intermediate bound, Eqs. 19–25; NESS bound, Eqs. 26–30; vanishing-lag bound, Eqs. 31–34). §§IV–V (saturation, optimization, examples) were not read.

## Result

- **Setting (§II).** An underlying finite Markov network with local detailed balance. Observables A and B may be coarse-grained.
- **Asymmetry (Eqs. 8–9).** χ_{A,B}(τ) = ⟨A(t)B(t+τ)⟩ − ⟨B(t)A(t+τ)⟩.
- **Derivation.** Cauchy–Schwarz on the two-time joint law (Eq. 19), then (a−b)²/(a+b) ≤ (a−b)ln(a/b)/2 (Eq. 23), then the log-sum inequality (Eq. 24). In a NESS the two-time KL divergence is at most τσ (Eq. 29).
- **Main NESS result (Eq. 30), valid for every lag τ.**

      2 χ_{A,B}(τ)² / D_{A,B}(τ)  ≤  τ σ,

  with D_{A,B} = C_{A²,B²} + C_{B²,A²} − 2C_{AB,AB} (Eq. 22).

## Relationship to the conjectures

- **This is the path-reversal route.** Eq. 30 comes from the two-time data-processing bound KL ≤ τσ. That is the route the [conjecture module](../03_Theory/Nonlinear%20retention%20conjecture.md#a-stronger-candidate-the-jeffreys-retention-conjecture-numerical-28-november-evening) already lists as failing, because its right side grows with the delay.
- **Applied to the frozen specification (derived here, not checked independently).** Take A = X and B = m_h(Z). Then A² = 1, D ≤ 4 and χ = C_h − e^{−rh}E[m₀m_h]. Eq. 30 gives

      C_h − e^{−rh} E[m₀ m_h]  ≤  √(2 rh · b).

  The bound grows like √h. It cannot produce a decaying factor such as G(rh) ~ 2/(e·rh) (large-delay asymptote derived from f_h at γ ≪ r and checked numerically here at rh = 10, 30 and 100), and it implies none of A, B or C.
- **What it adds.** It confirms, in a recent and general form, that lag-asymmetry bounds obtained purely by path reversal scale with the delay. [Van Vu et al. (2024)](Van%20Vu%20et%20al%202024.md) obtain an extra decay factor e^{−gτ}, but only by using spectral information about the generator.
