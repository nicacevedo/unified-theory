# Szymańska-Rożek, Villamaina, Miękisz and Walczak 2019 — delayed information in non-steady-state two-state circuits

Paulina Szymańska-Rożek, Dario Villamaina, Jacek Miękisz and Aleksandra M. Walczak, *Dissipation in Non-Steady State Regulatory Circuits*, Entropy **21**(12), 1212, published 10 December 2019, [doi:10.3390/e21121212](https://doi.org/10.3390/e21121212) (metadata checked through Crossref, 29 November 2026); open access at [MDPI](https://www.mdpi.com/1099-4300/21/12/1212) and [PMC7514557](https://pmc.ncbi.nlm.nih.gov/articles/PMC7514557/). Preprint: [arXiv:1911.03032v1](https://arxiv.org/abs/1911.03032), 8 November 2019 (only version).

**Reading scope (29 November 2026).** The arXiv v1 PDF text was read, 16 pages: §§I–VI (model, information, dissipation, optimization set-up and results), §VIII (discussion) and Appendix E (learning rate). §VII (bursty gene expression) and Appendices A–D were skimmed only. Equation numbers refer to arXiv v1; the journal version was not compared. No numerical result was reproduced.

## Model and results

- **Model (§II, Fig. 1).** The two-binary-variable circuits of [Mancini et al. (2013, 2015)](Mancini%20et%20al%202015.md). The input z flips at rate u; the output x aligns at rate r = 1 and anti-aligns at rate s (model S, no feedback). Model F adds input rates that depend on the output (feedback, rates α, y).
- **New ingredient: the initial condition.** The initial joint law is parametrized by μ₀ ∈ [−1, 1]. It is either the stationary law (models S, F) or optimized (models S̃, F̃).
- **Task (Eqs. 3–4).** Maximize I[x_τ; z₀] at a delay τ measured in units of the slowest relaxation time.
- **Resource (Eqs. 11–16).** The constraint is on the *steady-state* entropy production σ̂_ss (Eq. 13). For model S, Eq. 15 is the same expression as Mancini et al. 2015, Eq. 13. Eq. 14 adds the time-averaged dissipation Σ_avg(τ_p) up to a reset time, so that the relaxation cost of a non-stationary start is counted.
- **Results (§VI, Figs. 3–8).** All results are numerical.
  - Optimized initial conditions (μ₀ → 1) raise the information at short delays.
  - The extra relaxation cost τ_p(Σ_avg − σ̂_ss) is reported to be small relative to the steady-state cost (Fig. 8).
  - The ordering I(S) < I(S̃), I(F) < I(F̃), I(S) < I(F) and I(S̃) < I(F̃) holds at finite σ̂_ss (end of §VI B).
- **Learning rate (§VIII, Appendix E, Eqs. E5–E6).** For the no-feedback model, l_x = u(s−1)/(s+2u+1)·log[(u+s)/(u+1)] and η = l_x/σ_x = log[(u+s)/(u+1)]/log s ≤ 1. The authors state that "calculating a time delay dependent learning rate would be more informative" (§VIII). They do not do this.

## Relationship to this project

- **Model S at stationarity.** This repeats the delayed single-bit problem of Mancini et al. 2015. It adds no new analytical result about delayed information per unit dissipation.
- **η ≤ 1 for model S.** This is the subsystem second law for this two-state device. Using r_ours = 2u, J₀/4 = l_Z/r and b = σ/r, it is exactly the h = 0 case of conjecture A for this device (dictionary checked here).
- **Outside the frozen specification.**
  - Models S̃ and F̃ use a prepared, non-stationary initial law. The [frozen specification](../03_Theory/Nonlinear%20retention%20conjecture.md#frozen-specification-28-november-2026-late) requires a stationary law and charges no preparation cost.
  - Models F and F̃ let the output act on the input, so the signal is not autonomous.
  - Neither case bears on conjectures A–C as stated.
- **Caution.** Their observation that an optimized start buys extra delayed information cheaply depends on accounting only for relaxation dissipation after the start. Preparation work is not counted. This supports keeping stationarity in the specification. It also suggests that any future non-stationary version of A must charge preparation.
- **What the paper does not contain:** any bound over devices, any delay-dependent factor, multi-state devices or driven devices with an autonomous input.

## Research implication

This follow-up does not change the prior-art assessment in the [Mancini et al. note](Mancini%20et%20al%202015.md). No class-wide delayed-information bound was found in it.
