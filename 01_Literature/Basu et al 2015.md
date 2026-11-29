# Basu, Krüger, Lazarescu and Maes (2015): frenetic aspects of second-order response

**Source:** Urna Basu, Matthias Krüger, Alexandre Lazarescu and Christian Maes, "Frenetic aspects of second order response," *Phys. Chem. Chem. Phys.* **17**, 6653 (2015). Preprint [arXiv:1410.7450v2](https://arxiv.org/abs/1410.7450) (3 March 2015), read via ar5iv HTML.

**Reading status (29 November 2026).** Sections I–III (introductory examples; path-integral response formulas for jump processes, overdamped and inertial diffusion) and V (remarks) read through text extraction; examples in Sec. IV skimmed; appendices not read. Equation forms below are as extracted.

## Content

- Setup: perturbed path weight P(ω) = e^{−A(ω)} P_eq(ω), system starting in equilibrium; A = D − S/2 with S time-antisymmetric (entropic, excess entropy flux) and D time-symmetric (frenetic, excess dynamical activity). Jump rates k(x,y) = k_eq(x,y)[1 + εφ(x,y) + (ε/2)a(x,y) + O(ε²)] (Eq. 8), a = β[V(y) − V(x)] for a potential perturbation.
- **Eq. 5 (second-order Kubo for state observables):** ⟨O(x_t)⟩ − ⟨O⟩_eq = ε⟨S'₀ O⟩_eq − ε²⟨D'₀ S'₀ O⟩_eq. First order is purely entropic (the usual FDT); the frenetic term first appears at second order.
- **Eq. 7:** time-symmetric observables pick up frenesy already at linear order.
- Remarks: "when S'₀ = 0 there is no linear and no second order response"; second order can be the leading response when the linear response vanishes (unloaded ratchets, Sec. V.1); a displacement is odd in ε in reflection-invariant landscapes, so even responses need symmetry breaking.
- No information-theoretic quantity appears.

## Relation to this repository

- **H1.** The paper supplies the right *tool* — an explicit second-order response formula for a Markov jump device perturbed around equilibrium, with a decomposition showing that the second-order term depends on kinetic (frenetic) details that linear response does not see — but it does **not** state that information about even (sign-invariant) functionals of a random input is second order. The statement needed for H1 is a symmetry argument: if the input law is invariant under X → −X and the device's first-order response is a linear functional of the input history, then the first-order conditional law of Z given any flip-invariant target Y is unchanged, so p(z | Y) − p₀(z) = O(ε²) and I(Z;Y) = O(ε⁴) (information is quadratic in the response). This is our argument, analogous to the Volterra/Wiener-series fact that even functionals of a symmetric input are reached only through even-order kernels. It still needs a written proof in 03_Theory, including the bipartite random-input case (the paper treats deterministic perturbations).
- The frenetic dependence suggests that the coefficient of the second-order response, unlike the first-order one, is not fixed by the entropy production alone. Whether it can be bounded by dissipation is an open point for H1.

## Unresolved

Appendix A (time-dependent perturbations) is the relevant part for an input history and was not read. The companion paper Basu and Maes, "Nonequilibrium response and frenesy" ([arXiv:1507.01228](https://arxiv.org/abs/1507.01228)), was not read.
