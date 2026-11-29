# Ganguli, Huh and Sompolinsky 2008 — memory of past inputs: normal versus non-normal linear networks

Surya Ganguli, Dongsung Huh and Haim Sompolinsky, *Memory traces in dynamical systems*, Proc. Natl. Acad. Sci. U.S.A. **105**(48), 18970–18975 (2008), [doi:10.1073/pnas.0804451105](https://doi.org/10.1073/pnas.0804451105); open access as [PMC2596211](https://pmc.ncbi.nlm.nih.gov/articles/PMC2596211/).

**Reading scope (29 November 2026).** The abstract and the PMC HTML main text were read through an automated extraction. In that rendering most display equations (Eqs. 1–2, 4–6, 8–9, 11–13) appear only as images and were **not seen**. Statements below come from the text around them. The SI Appendix, which contains the proofs, was not read. Treat this as abstract-plus-prose depth.

## Results (as stated in the text)

- **Model.** A discrete-time network x(n+1) = f(Wx(n) + v s(n) + z(n)) with N units, a scalar input s, |v| = 1 and white noise of variance ε (Eq. 1).
- **Memory measure.** The Fisher memory curve J(k) is the Fisher information that x(n) holds about an input pulse k steps in the past (Eqs. 2–3). For linear networks it does not depend on the signal.
- **Normal networks.** If W is normal, the total memory J_tot = Σ_k J(k) equals exactly 1, whatever W and v are (sum rule, Eqs. 4–5).
- **General networks.** For any W, J_tot ≤ N (Eq. 9). Reaching order N requires a non-normal, hidden feedforward ("delay line") structure with transient amplification. For a delay line with gain α > 1, J_tot ≈ N(1 − 1/α).
- **Resources.** The constraints are noise and, for saturating units, a dynamic range. No energy or dissipation budget appears.

## Relationship to the conjectures

- **A related problem with a different resource.** Both concern information in the current state about the input at a given delay. Here the budget is a noise level, not thermodynamic work. Nothing transfers directly to A or B.
- **An analogy relevant to C, and only an analogy.**
  - A passive (detailed-balance) device has a generator that is self-adjoint in L²(π), the stochastic analogue of a normal matrix.
  - The repository's weak-coupling result for passive devices bounds delayed retention by the best single relaxation mode.
  - Ganguli et al. show that, under a noise budget, non-normal feedforward dynamics can store far more delayed memory than normal dynamics.
  - This is a reason to test driven devices with delay-line structure, for example cascades with driven unidirectional transfer, as candidates against passive optimality at finite delay and coupling.
  - It is **not** evidence that C fails: the resource accounting differs, and amplification in a thermodynamic device costs work.

## Research implication

Use this paper as the non-thermodynamic reference point for "normal versus non-normal memory". If driven-device searches for conjecture C are extended, include delay-line (feedforward cascade) architectures.
