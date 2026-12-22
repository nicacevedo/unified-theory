# Revision response — 13 December 2026

**Paper:** Exact thermodynamic memory and kinetic limits for rare-pulse prediction  
**Reviewed baseline:** `ca564d99a4f151bd8d47dfcea69f9daa38978039`  
**Revised source:** `59f2919eb8e9f5b65879e6e4cf15bafbf2c0c21f`  
**Status:** Author-review revision responding to the supplied simulated scientific referee report; not a journal decision or qualified independent referee certification.

## Disposition of substantive requests

| Request | Revision | Status |
|---|---|---|
| Formalize the uniform matched-marginal comparator | Appendix A.1, Lemma 1: explicit first-order decorrelation, maximal-coupling transport, second contraction and Hölder score transfer | Addressed |
| Expand uniform convergence and Hausdorff argument | Appendix B: bounds on normalized weights and remainders for every feasible acquisition rate; continuity at zero, budget-matching roots, downward closure and finite tolerance nets | Addressed |
| Explain high-posterior partition, ties and Abel error | Appendix C: discard low and beyond-extremum scores, retain their appropriate high arrival weights, include all tied labels in threshold cuts, telescope the error and retain the K−1 label restriction | Addressed |
| Make resource accounting explicit | Table 1 identifies charges and exclusions for R and C | Addressed |
| Clarify physical scope of varying designs | Discussion: fixed finite irreducible background implies O(B²) upper bounds for squared-mode and mutual-information benefit, uniformly over kernels. This is not a necessity theorem for diverging energy span | Addressed |
| Support offline trace data | Optional Node script accepts a directory containing the original bytes named by pinned Git blob SHA, checks content hashes before analysis | Implemented; raw trace inputs not redistributed or reprocessed |
| Permanent archival identifier and licensing | Source is versioned by immutable Git commit; downloadable checksummed package supplied | Public archive and license pending author approval |
| Further literature comparisons | Prior theorem-level comparison with held-sensor and ideal filtering results retained; no new claim of complete priority | Qualified originality review pending |
| Authorship and declarations | Author and affiliation information remains unassigned; no invented funding, conflicts, contributions or disclosure statements | Requires author approval |
| Joint frontier / finite-duration implementation | Outside the four principal results, explicitly left open | Deferred, as optional research |

## Verification

Theorems 1–4, the all-horizon corollary, witness parameters, exact rational certificate and numerical values are unchanged. The added fixed-background remark is a scoped deduction from existing source-mixing bounds and fixed-background marginal mixing, not a fifth principal theorem.

The five Python computations were rerun using CPython 3.13.5, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. All completed; all five textual result logs are byte-identical to the previous release. The offline Node loader passed a synthetic fixture and changed-byte rejection check (Node 22.16.0); this does not verify the original external-trace results. The revised LaTeX source double-compiles to 15 pages with no reported overfull boxes or unresolved references. All pages rendered for layout inspection. Four edited source blobs match the committed versions. No new physical measurements, exhaustive literature search, public submission or qualified independent mathematical endorsement.

The next publication step is qualified independent specialist review and author-approved release metadata. The revised version does not claim the optional joint frontier or complete physical apparatus costs.
