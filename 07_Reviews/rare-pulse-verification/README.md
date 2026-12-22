# Rare-pulse paper: local independent verification entry point

Frozen scientific baseline: 59f2919eb8e9f5b65879e6e4cf15bafbf2c0c21f. The 15-page revised manuscript and its five TeX sources are unchanged. This directory adds review infrastructure only. Start here rather than assuming an earlier manuscript or historical experiment is authoritative. No submission, merge or claim of independent specialist approval.

## 1. Obtain the correct snapshot

Fetch origin, preserve any local unpushed work (including the previously reported reviewer commits 5ab119e and 2ceff4b if available), and use a separate worktree on the updated conversation-b/attribution-review-2026-12-12 branch. Do not reset, force-push or merge unrelated branches. Confirm that the frozen source pins match before any calculation. The manuscript is in ../../06_Manuscripts/rare-pulse-publication/. All five TeX files and all six executable inputs are pinned in source-blobs.tsv. Git blob IDs use Git's SHA-1 framing, not raw-file SHA-1. The historical complete proof supplement is ../../06_Manuscripts/Technical supplement - rare-pulse frontiers.md; the frozen TeX is authoritative for paper claims.

## 2. Run from repository root

```sh
python -I -S 07_Reviews/rare-pulse-verification/verify.py
# Full numerical environment, in a dedicated venv:
python -m venv .venv-rare-pulse
. .venv-rare-pulse/bin/activate
python -m pip install -r 07_Reviews/rare-pulse-verification/requirements.txt
python 07_Reviews/rare-pulse-verification/verify.py --build
# Optional original external inputs, once legally retrieved:
python 07_Reviews/rare-pulse-verification/verify.py --offline-dir /path/to/original-blobs
```

Default = exact standard-library certificate plus exact detection-effort calculation. --full adds the external-generator, collision and figure scripts. --build implies --full and runs pdfLaTeX twice in an output copy; ensure pdfLaTeX and required packages are installed. --out accepts a NEW directory; otherwise a temporary directory is created and printed. Per-child timeout defaults to 600 seconds. Never use -O; no installation or network calls occur in the runner. The optional offline trace run requires Node >=18. Output includes stdout/stderr, figures when requested, PDF when requested and report.json. PASS means requested commands and comparisons succeeded, not that the theorem statements are proved. DRIFT means successful execution but different reference text or targeted build warnings; inspect and explain differences, especially platform floating-point formatting. FAIL/ERROR/BLOCKED must not be treated as a successful reproduction. Missing optional tasks are not verification. A timed-out run is incomplete. The runner verifies source content, not a cryptographic signature or the whole repository. Do not silently repin changes.

Tested CPython 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8, pdfTeX 1.40.26, Node 22.16.0 (previous offline loader test). Direct pins, not a full platform/transitive lock. Use expected/ for byte comparisons on the reference stack. A different stack can yield harmless numeric or formatting differences; document them instead of weakening the exact rational assertions. PDF byte equality is not required due to metadata; review extracted text and page renderings.

## 3. Independently check the mathematics, not just the scripts

Read [proof-audit.md](proof-audit.md), [revision response](REVISION_RESPONSE.md) and [Lean plan](LEAN.md). Produce a finding for each obligation, with status, equation, assumptions, independent derivation or counterexample, severity and minimum correction. Include an explicit account of unverified claims. Independently rederive the signed/unsigned stationary equations and continuous upper bound, then compare to the rational code. No proof is established solely by running another copy of the author's program. Keep reviewer notes separate from manuscript edits. No requirement to expand the four principal theorems.

## 4. Source and empirical provenance

- Closest antecedents: Dobrynin–Stroujkova arXiv:2611.20248v1 S8/S9/S11 (held-sensor hierarchy; pulses excluded); Gorle–Weissman arXiv:2610.27737v2 §12.3.1 (ideal Poisson response); Strasberg et al. arXiv:1610.01829v3 Eq.107 (repeated interactions). Verify existence, exact version, section, assumptions and conclusions independently; the previous audits are evidence, not a substitute for reading. Historical finite-memory and thermodynamic comparisons are listed in the paper and attribution record.
- Detailed [external data audit](https://github.com/nicacevedo/unified-theory/blob/e3356c4f63e6f787346ec5479caad0f9efa91e4b/05_Research_Journal/External%20data%20validation%20and%20experimental%20feasibility%202026-12-13.md), [December 13 critical audit](https://github.com/nicacevedo/unified-theory/blob/e858fdf5678784a88f6de417c88c53f2add0f680/07_Reviews/2026-12-13%20Critical%20review%20of%20publication%20and%20external%20validation.md), and [attribution audit](https://github.com/nicacevedo/unified-theory/blob/59f2919eb8e9f5b65879e6e4cf15bafbf2c0c21f/05_Research_Journal/Attribution%20and%20second-agent%20review%20disposition%202026-12-12.md). The prior review supplied by the user reported a 70-digit alternative witness calculation and successful execution of all five Python scripts, no identified fatal flaw, and requested the comparator, normalization and partition clarifications. Its independent reconstruction code was not supplied; this is a simulated reviewer report, not a journal decision. The revision response records disposition.
- External inputs are optional for the principal proof. See [data-provenance.md](data-provenance.md). No raw third-party files are redistributed; optional original bytes must be legally retrieved, hash checked and compared to the recorded descriptive statistics. The runner checks only execution for this optional trace step, not numerical agreement to a stored log.
- No measurement of actual paper devices or complete physical apparatus costs exists. The synthetic source generators, real-trace diagnostic, numerical collision examples, variance estimates and design-specific energy penalty are supporting evidence, not empirical confirmation of an optimal frontier.

## 5. Exit conditions and delivery

Supply report.json plus raw logs, environment/platform and tool versions, exact source pins, independent proof-review table, source-reading record, unresolved claims and proposed minimal corrections. Where possible implement independent exact arithmetic and counterexample checks. Make any Lean verification report state which declarations are proved and their axiom footprints. Do not mark a theorem verified when only its finite arithmetic subclaim is checked. Preserve the frozen TeX; use a new branch or patch for substantive corrections if authorized. Authorship, public archive/license, original reviewer commit recovery and independent specialist review remain separate gates. See [baseline-run.md](baseline-run.md) for the actual trial of this harness.
