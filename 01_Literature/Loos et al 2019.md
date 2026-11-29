# Loos, Hermann and Klapp 2019 — a non-reciprocal delay line: sharper delay, quadratically growing entropy production

Sarah A. M. Loos, Simon M. Hermann and Sabine H. L. Klapp, *Non-reciprocal hidden degrees of freedom: A unifying perspective on memory, feedback, and activity*, [arXiv:1910.08372v1](https://arxiv.org/abs/1910.08372), 18 October 2019 (only version; no journal reference is listed on arXiv). A related paper, Loos and Klapp, *Irreversibility, heat and information flows induced by non-reciprocal interactions*, New J. Phys. **22**, 123051 (2020), [doi:10.1088/1367-2630/abcc1e](https://doi.org/10.1088/1367-2630/abcc1e), was found through Crossref. Whether it is the published form of this preprint was **not checked**.

**Reading scope (29 November 2026).** Abstract and §VI C (pp. 12–14: memory-cell chain, Fig. 10, the discrete-delay limit, Eqs. 34–35) only. Sections II–V, VII–VIII and the appendices were not read. The n² growth of entropy production is shown by analytical values with quadratic fits (Fig. 10). It is not stated as a theorem.

## Result

- **Model.** An overdamped Gaussian particle X₀ is coupled to a chain of hidden variables X₁,…,X_n. Each X_j follows X_{j−1} through one-way (non-reciprocal) coupling, and X_n feeds back on X₀ with strength k.
  - The chain is a driven delay line. As n grows, its memory kernel sharpens towards δ(T − τ) (§VI C).
  - The input X₀ is **not autonomous**, because of the feedback.
- **Fig. 10 and the text of §VI C.** The total entropy production grows approximately as n², while the heat flow of X₀ saturates. In the discrete-delay limit n → ∞ (Eq. 35) the entropy production diverges. The authors interpret this as an unbounded cost for "precisely storing a Brownian trajectory", whose information content is infinite.

## Relationship to the conjectures

- **Outside the frozen specification.** The signal is continuous and Gaussian (not a telegraph), it has feedback, and the device has several baths. Nothing transfers directly to A, B or C.
- **Qualitative consistency with A.** A driven device that holds an increasingly precise copy of the delayed signal pays increasingly more dissipation. This agrees with A's spirit, that delayed information has a dissipation price, but it is not a quantitative statement of that kind.
- **Relevance to C.** The non-reciprocal chain is the delay-line architecture suggested by the normal/non-normal contrast of [Ganguli et al. (2008)](Ganguli%20et%20al%202008.md). Its cost grows with the sharpness of the delay. Any search for counterexamples to passive optimality using driven cascades should charge this chain dissipation in full. The frozen specification's W_tot does so.
