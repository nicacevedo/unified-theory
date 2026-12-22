# Typeset rare-pulse review draft — 12 December 2026

Baseline c9c0e79baff6d0af6caf9923a5d015f7e1ceb6b6. This pass implements a publication-format review draft, not a new theorem or independent peer review. Mathematical scope frozen. Original publication branch remains 459d44e; local reviewer commits 5ab119e and 2ceff4b still not recovered.

## Proof and assumption clarification

Reopened the manuscript and full proof supplement. In commits f019b134cc2ba87347958482f4343e45d30615f8 and c5d51ceb5afee51376e165deffd96c79a0c16c53 made explicit the fixed finite observation alphabet, fresh conditional marks, global Hölder regularity on the entire source probability simplex (the actual posterior need not lie in the comparator hull), local flatness near the prior on the closed accessible hull, stationary-law rather than initialization guarantees, and resource counting of all persistent labels including disconnected components. The common proof uses source mixing on occupied support, matched marginals and Jensen for the concave power t^beta. These are clarifications of the intended hypotheses, not an extension to infinite alphabets or arbitrary initial preparations. No new failure identified in this targeted author-side inspection; no claim of independent verification of Theorems 1–3.

## Review artifact

Created a nine-page journal-neutral LaTeX draft with numbered theorems, numbered equations, two certificate tables, references, and four appendices: shared cost and uniform comparator; unrestricted converse and attainment; fixed-order and kinetic proofs; finite-budget converse and witnesses. It preserves the explicit held-sensor/pulse distinction, the separate R/C accounting, the three-label certificate and elementary horizon corollary. Includes full R witness heat formula and C preparation formula. It condenses the original supplement and retains the repository Markdown versions as the canonical, more detailed research record. Author list and journal deliberately unassigned. Compiled twice with pdfLaTeX and visually inspected nine pages; final log contains no unresolved citation/reference or overfull-box warnings. Bibliography in the typeset version is a focused subset of the manuscript references; no new claim of exhaustive source verification. Source/PDF are delivered as conversation artifacts, not committed binaries or a remotely retrievable TeX file; their exact hashes are provided for provenance:

- rare_pulse_review.tex: Git blob hash 4e13c53659730910ae1bb1c1d137d76e5d6d23ab; SHA-256 ce53d04a6233dd92532eb86aa2e27f19cebd9e391fcc516182db3c3926a6f885.
- rare_pulse_review.pdf: SHA-256 48fcffdeea52dfc8b0b1a65423c1a846e0b36a8184384f79886b4d2e4e3d34e9.

The direct GitHub connector takes text content, not the generated local artifact paths. The Markdown manuscript and supplement are committed; the typeset files are supplied separately in the conversation review package for author review and later versioning.

## Validation and source checks

Reproduced primary reduced certificate with CPython 3.13.5, python -I -S, Git blob e12453699ed7f0a32e70f40af2547d4b5bcf429d; all assertions passed and all displayed results identical to the reproduction guide. No full historical suite rerun. Reconfirmed the pinned arXiv landing pages for Dobrynin–Stroujkova v1 and Gorle–Weissman v2, Hexagon Petkov v1 provenance, and selected bibliographic metadata for Garner, Nagase–Sagawa, Chatterjee–Guryev–Hu, Boyd–Mandal–Crutchfield, Monte–Said, Leighton–Rivest, Tjalma et al. and the Wolpert et al. correction. These were metadata/abstract checks, not a fresh full-PDF theorem audit; earlier theorem-level comparison remains in the attribution note.

Remaining: reconcile local reviewer commits, preserve the delivered LaTeX source in the chosen publication branch after author approval, qualified external proof and priority review, final reference completeness and authorship/journal decisions. No external contact, merge, submission, novel theorem or new optimization.


## Two strictly relevant figures — continuation

Added a main-text figure of the equal posterior partition and separate exact normalized order and kinetic coefficients, and an appendix figure of the reduced finite-budget squared-score envelope in each model. The plot shows all 100 exact rational cell upper bounds per class, the smooth analytical envelope in floating point (illustrative), and the three unchanged feasible witnesses. Relative square margins remain 1.49%, 10.93%, 6.11%; axes start at zero. No new optimization, global finite-power claim, or theorem. No convergence-sweep figure: earlier tested families are not global optima and might mislead readers. The existing table and proof suffice for mutual information and the horizon corollary.

The [plot script](../04_Experiments/plot_rare_pulse_review.py) was executed with CPython 3.13.5, NumPy 2.3.5 and Matplotlib 3.10.8; blob 7d279b39509c11cca7a1e3510f0c758bb583aad8 matches the executed local file. It reruns the exact certificate (unchanged blob e12453699ed7f0a32e70f40af2547d4b5bcf429d), and verifies both exact maxima of its reconstructed cell heights against the original certificate. All assertions passed. The primary certificate retains no third-party dependencies; plotting is optional.

The updated ten-page conversation PDF and source bundle were compiled twice and rendered for visual inspection, with no overfull boxes or unresolved-reference warnings. Source bundle contains TeX, both figure PDFs, plotting script and exact certificate. SHA-256 of rare_pulse_review_with_figures.tex: 9c894b40d02a515dd962e642d6e2e7002f837cfb94615d541883119e6653fe56; PDF: cb12a4c2dd7793bf1f7d5677f05f46b59469733dc97dfcffcfa231e4cd244bfa. These typeset artifacts are delivered in conversation; not remote binaries. Canonical mathematical statements unchanged. No further literature audit or historical suite rerun. Original publication branch and unrecovered reviewer commits untouched.
