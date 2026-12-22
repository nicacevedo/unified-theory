# Rare-pulse prediction — publication-format local review candidate

13 December 2026. Source snapshot 69fcd15f51c27ead52484d81fe491ba69c70478a. Baseline scientific branch e3356c4f63e6f787346ec5479caad0f9efa91e4b. Journal-neutral local review, not submission or peer review. Theorems 1–3 remain author proofs awaiting qualified independent review; Theorem 4 has an exact computational certificate and additional agent verification. The all-horizon result is a corollary. No principal theorem, witness parameter or mathematical scope changed.

## Build from repository root

```sh
python -I -S 04_Experiments/check_reduced_certificate.py
python -I -S 04_Experiments/estimate_pulse_detection_effort.py 04_Experiments/check_reduced_certificate.py
python 04_Experiments/validate_external_pulse_models.py
python 04_Experiments/plot_rare_pulse_review.py --out 06_Manuscripts/rare-pulse-publication
cd 06_Manuscripts/rare-pulse-publication
pdflatex -interaction=nonstopmode -halt-on-error rare_pulse_paper.tex
pdflatex -interaction=nonstopmode -halt-on-error rare_pulse_paper.tex
```

Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8, pdfTeX 1.40.26 tested. Only standard library needed for primary certificate and detection-effort script. Plot and numerical dependencies are optional for the primary certificate; no full transitive lock. Do not disable assertions. Optional trace diagnostics: node 04_Experiments/analyze_public_pulse_traces.js from root (network required; HTTP wrapper not previously executed). Figure PDFs generated from the committed script, not checked-in binaries.

## Final verification and provenance

All five TeX files were retrieved again from GitHub and matched the exact locally compiled Git blob hashes:

| File | Git blob |
|---|---|
| rare_pulse_paper.tex | bfdbd27c3c4efa91ee335d7b82e59fcc19fc533c |
| paper_main.tex | 6b98f28c6e5f92d2a611d1d5a1d95e206bf6dbab |
| paper_proofs.tex | 8b4c5a81ab9f1df696b3d89a8c3a6595f73c191c |
| paper_backmatter.tex | 077c1af582005f070be9466ccd7ed83abfc173af |
| validation_appendix.tex | 3b28d66a7fe374076c9621982fe92d9daba4d73d |

Fresh exact certificate and Poisson-equation diagnostic reruns passed; external-generator numerical output and detection-effort output byte-identical to prior logs. Plot regeneration reruns certificate and exact cell maximum checks. Executed local script Git blobs match the previously verified repository blobs: e12453699ed7f0a32e70f40af2547d4b5bcf429d (certificate), 7d279b39509c11cca7a1e3510f0c758bb583aad8 (plot), 0359d8064a35dff296f7db103df52f9e670919f3 (models), e8967046c2b261f515ae2678a947de402c58ee70 (effort). No full historical suite rerun. Compiled twice after source split, 12 pages, no unresolved references or overfull warnings; rendered all pages and inspected layout. Final local PDF SHA-256 e0d9c6fc85a504236af459208873efddba10f462b7de3b83c34d7faa437a27ab. Standalone 19-file source/figures/scripts/logs/PDF review ZIP SHA-256 59e35ca3262d18f86fa81b2f563a857611cf61df59fa275137c4e3763697eb2d. Binary artifacts delivered in conversation rather than checked into Git. Rebuilds can have different PDF metadata timestamps; source and calculations are pinned.

Added appendix E on external synthetic generators, a descriptive model-mismatch diagnostic using a repository-labelled biological trace, 200 randomized checks and exact stationary variance for experimental planning. It is supplementary evidence, not an experimental demonstration of thermodynamic optima. Discuss slow coefficient approach and modest physical overhead margins. Reconfirmed source metadata for Götz et al. (2022), Celik et al. (2020), and the pinned Dobrynin–Stroujkova v1 / Gorle–Weissman v2 records; no new full proof or priority audit. See [external-data audit](../../05_Research_Journal/External%20data%20validation%20and%20experimental%20feasibility%202026-12-13.md).

## Local review gate

Report each objection by theorem/equation/page, explicit assumption or missing step, counterexample where possible, severity (blocking / substantive / editorial), and minimum correction. Independently derive the R/C resource identities; uniform comparator and remainder; label partition and kinetic uniformization/attainment; reduced two-state bounds and rational cell cover; exact witness feasibility, horizon corollary, and variance diagnostic. Compare close primary sources theorem by theorem. Check the publication candidate against the [canonical manuscript](../Exact%20thermodynamic%20memory%20and%20kinetic%20limits.md) and [full supplement](../Technical%20supplement%20-%20rare-pulse%20frontiers.md). A passing script does not prove its analytical premises. Author-approved authorship, affiliations, contributions, funding, conflicts, AI-use disclosure as applicable, data/code licensing and public archiving, journal selection and formatting still outstanding. Do not add more results unless resolving a substantive defect. Preserve local reviewer commits 5ab119e and 2ceff4b before reconciliation; they have not been recovered. No merges, external contact or submission performed.

## Final author-review revision, 13 December 2026

This source directory is the authoritative paper draft for author and technical referee review. The preceding build and hash record describes the historical 12-page candidate, superseded by this 13-page version. The mathematical scope, parameters, two figures and primary certificate are unchanged. Incorporates the December 13 audit (commit e858fdf): explicit source-dependent comparator constant, precise collision boundary and charge signs, extra 180 bijective-collision tests, benchmark energy-span and ratio qualifications, detection-power caveat and minor notation/typesetting corrections. No independent expert endorsement or exhaustive novelty clearance.

Also run `python 04_Experiments/check_pulse_collision_comparator.py` from the root. All five numerical scripts (primary certificate, detection effort, external models, collision comparator and plot regeneration) reran successfully; external-model and detection outputs match the earlier logs. Primary certificate remains unchanged. CPython 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. Double pdfLaTeX build produced 13 pages, no unresolved references or overfull boxes; rendered all pages for visual layout check. The final local PDF SHA-256 is d84114c9db19b010e3732a67450ea386d07a30da420788a7439a3857f679d73d. PDF timestamps can vary on rebuild. The publication source is versioned; PDF and standalone bundle delivered separately. No physical measurements or full historical suite rerun. Primary arXiv version metadata and selected bibliographic metadata rechecked; earlier source-level audit remains the basis for detailed comparisons.

Remaining before external submission: approve author identities/affiliations/contributions and declarations, licensing and public archival, journal choice, qualified proof and priority review, and preserve/reconcile unrecovered local reviewer commits. Theorems 1–3 remain author proofs; the finite-budget exact certificate and analytical premises remain distinct. Do not merge other research branches or submit without author authorization.

## Referee-response revision (13 December 2026)

Supersedes the 13-page ca564d9 author-review draft. The revised 15-page paper addresses the supplied simulated referee's requests: numbered uniform comparator lemma; explicit normalized remainder and finite-net Hausdorff proof; high-label, tied-cut and telescoping Abel-error details; resource-boundary table; fixed finite irreducible background implies O(B²) for squared-mode benefit and MI, with kernels allowed to vary. This last remark follows directly from marginal mixing and the existing comparator, not a new principal theorem or an energy-span necessity theorem. All four principal theorem statements, finite-budget witness parameters, exact certificate and both scientific figures remain unchanged in substance. The illustrative external chain is now described as a fixed topology, not fixed frequency-independent rates.

Five Python computations rerun with CPython 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8: all output logs byte-identical to preceding release. Double pdfLaTeX build succeeds (15 pages), no overfull or unresolved-reference warnings; all pages rendered and layout checked. Local PDF SHA-256 094a225fd61e8f4557cfa9ddfa0ee64bf6b2ca1ae3e5206fdd13798f4f58a8a3. The revised optional Node script supports local original bytes named by the pinned Git blob SHA (no extension): node 04_Experiments/analyze_public_pulse_traces.js --offline-dir DIRECTORY. Local synthetic fixture and altered-byte rejection passed, Node 22.16.0. Raw external traces not retrieved or redistributed; no new experimental claims. No new literature search; earlier source comparisons retained. Author approval of attribution, licensing, archival identifier, declarations and submission remains outstanding, as does qualified independent specialist review. No merge or public submission.
