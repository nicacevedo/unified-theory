# Inubushi and Yoshimura (2017): reservoir computing beyond the memory–nonlinearity trade-off

**Source:** Masanobu Inubushi and Kazuyuki Yoshimura, "Reservoir Computing Beyond Memory-Nonlinearity Trade-off," *Scientific Reports* **7**, 10199 (2017) (article number from memory; DOI checked via search results). [doi:10.1038/s41598-017-10257-6](https://doi.org/10.1038/s41598-017-10257-6); open copy [PMC5579006](https://pmc.ncbi.nlm.nih.gov/articles/PMC5579006/).

**Reading status (29 November 2026).** Main text read through text extraction (task definition, variational-equation argument, mixture reservoir, Santa Fe and NARMA tests). The SI was not read directly; one SI statement below is as reported in the extraction.

## Content

- **Task:** y(t) = sin(ν s(t−τ)), s uniform on (−1,1). τ sets the memory demand, ν the target nonlinearity. Capacity C = 1 − NMSE.
- **Trade-off (empirical):** echo state networks with linear activation win for weakly nonlinear, long-memory targets; tanh networks win for strongly nonlinear, short-memory targets (log ν ≳ −0.5, τ ≲ 4).
- **Variational argument (Eqs. 4–5):** perturbations evolve as δ_n = (gJ)^n Π φ'[a(t₀+j)] δ₀. For a linear reservoir the product is 1; for a nonlinear one the input-dependent product acts like multiplicative noise, and a data-processing inequality argument says memory of δ₀ is degraded. Main text treats N = 1; general case in SI. The authors present this as support for a conjecture that nonlinearity always degrades memory; it is a heuristic, not a theorem with stated quantifiers.
- **Input scaling:** ε multiplies the input. Per the extraction, the SI states that the linear reservoir can be interpreted as the ε → 0 limit of the nonlinear one. The main parameter search uses ε ∈ [0.2, 6], so the weak-input regime is not studied.
- **Mixture reservoir:** replacing a fraction of tanh nodes by linear nodes beats both pure reservoirs over much of task space (Santa Fe, NARMA).
- No degree-2 products of distinct delayed inputs as targets; no energy or dissipation.

## Relation to this repository

- **H1.** The SI remark (weak input ⇒ effectively linear) is the reservoir-computing version of the qualitative half of H1: at weak drive, nonlinear (including product) capacity vanishes. It is not quantified as an order in ε and has no thermodynamic cost. Together with Dambre et al. Fig. 1–2 (capacity shifts to higher degree as input scaling grows), this is established folklore in RC, but not a cost statement.
- **H2.** The mixture result is an RC analogue of combining a linear memory component with a nonlinear comparison component. It is not a statement about two-state devices.
- The target class sin(ν s(t−τ)) depends on a single delay; it does not test cross-delay products like X_t X_{t−h}.

## Unresolved

SI proofs; whether any follow-up quantifies degree-2 capacity versus input scaling analytically (not searched).
