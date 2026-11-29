# Mora and Nemenman (2019): concentration sensing in a changing environment

**Source:** Thierry Mora and Ilya Nemenman, "Physical limit to concentration sensing in a changing environment," *Phys. Rev. Lett.* **123**, 198101 (2019). Preprint [arXiv:1908.04057](https://arxiv.org/abs/1908.04057) (read via ar5iv HTML).

**Reading status (29 November 2026).** Main text read through text extraction (sections "Field theory", Gaussian approximation, bound, biochemical implementation; Appendix D skimmed through the extraction). Not audited in detail.

## Content

- Concentration c(t) = c₀e^{−φ(t)} with φ a random walk of timescale τ (Eq. 1); Poisson binding at rate 4Dac(t). Bayesian forward filtering (Eqs. 2, 5–6), Gaussian ansatz giving ODEs for mean and variance (Eqs. 7–8), linearised error dynamics for 4Dacτ ≫ 1 (Eqs. 10–12).
- **Eq. 13:** ⟨δc²⟩/c² ≈ (4Dacτ)^{−1/2}, i.e. δc/c ∼ (Dacτ)^{−1/4}, versus Berg–Purcell (DacT)^{−1/2} for a static concentration (Eq. 14).
- Biochemical network implementing the filter (Eqs. 16–19).

## Relation to this repository

- Despite being cited for "sensing in a changing environment", the paper estimates the **current concentration**, not its derivative or a change. It contains **no energy or dissipation analysis**. So it is not a source for the cost of temporal comparison. The derivative-sensing literature proper starts from Mora and Wingreen, "Limits of sensing temporal concentration changes by single cells," PRL 104, 248101 (2010), [arXiv:1002.3907](https://arxiv.org/abs/1002.3907) (not read; also has no energy accounting according to its abstract as seen in search results).
- The (Dacτ)^{−1/4} scaling is an analogue of the repo's tracking trade-off with binding events as the resource, not work.

## Unresolved

Mora–Wingreen 2010 and Malaguti–ten Wolde, eLife 10:e62574 (2021) (time-varying signals with resource costs, not read) are the closer sources for derivative sensing and resource cost.
