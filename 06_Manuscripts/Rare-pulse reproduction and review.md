# Rare-pulse paper: reproduction and review guide

Review package, 12 December 2026. This is not a peer-review endorsement. Theorems 1–3 are author proofs; Theorem 4 has an exact certificate and additional agent verification. The all-horizon result is a corollary. Mathematical scope frozen pending substantive objections.

## Primary reproduction (no third-party dependencies)

From the repository root at this review branch, run:

```sh
python --version
git hash-object 04_Experiments/check_reduced_certificate.py
python -I -S 04_Experiments/check_reduced_certificate.py
```

Tested in CPython 3.13.5, with isolated mode and site imports disabled. Do not use -O or PYTHONOPTIMIZE. Verified expected blob e12453699ed7f0a32e70f40af2547d4b5bcf429d. No installation required for this script. It covers 100 bias intervals per model (not samples of devices), then solves three six-state stationary generators with exact rational arithmetic. Every decision inequality is rational; displayed floats are for readability. Expected output:

```text
R bias cells 100 upper C 4.7425056205587593e-07 upper G0 2.4933537200640423e-07
C bias cells 100 upper C 4.834242826548937e-07 upper G0 2.5414564805176337e-07
R eta 1.0 P upper 9.996125287220671e-05 square 4.813189992545167e-07 G0 lower 2.528138840311375e-07 uniform gap 3.4785120247332885e-09
C eta 1.0 P upper 9.975073631666203e-05 square 5.362566531770707e-07 G0 lower 2.817375771992702e-07 uniform gap 2.6416185261088462e-08
C eta 0.99 P upper 9.966883798093308e-05 square 5.129584529351311e-07 G0 lower 2.6923815197115854e-07 uniform gap 1.476708514011868e-08
```

A successful run verifies the coded inequalities, not the validity of their analytical premises. Supplement F–G proves the domain cover, endpoint handling and log intervals; review it independently. The R and C cost accounting must not be interchanged. The script's upper bounds use the optimistic conditional outgoing marginal credit in C; its witnesses charge full incoming preparation and take no credit. Its rate ceiling is for effective state-changing hazards.

## Optional regression environment

The file [requirements-rare-pulse-regression.txt](../04_Experiments/requirements-rare-pulse-regression.txt) pins the numerical library versions documented in the earlier December 12 reproduction audit. The same versions are installed in the present runtime. This is a scoped direct-dependency version list, not a complete platform/transitive lockfile or a claim of a fresh full-suite run.

```sh
python -m venv .venv-pulse
. .venv-pulse/bin/activate
python -m pip install -r 04_Experiments/requirements-rare-pulse-regression.txt
python 04_Experiments/check_finite_power_separation.py
python 04_Experiments/check_three_state_finite_power.py
python 04_Experiments/check_collision_finite_power.py
python 04_Experiments/check_prediction_horizons.py
python 04_Experiments/sweep_finite_power.py /tmp/rare-pulse-sweep.json
```

These are optional, older checks; they are not all required to reproduce the primary Theorem 4 certificate. The sweep may take longer than the interactive execution limit; it is a grid of feasible candidates, not a global optimizer. The earlier 84-row sweep reproduction was in two parts. See the [consolidation audit](../05_Research_Journal/Pulse%20manuscript%20consolidation%20and%20collision%20certificate%202026-12-12.md) for tested hashes, variants and omissions. The present continuation reran only the reduced script plus three exact four-state joint-balance checks of the illustrative two-label construction; no fresh full-suite run. The local second-agent continuous envelope slack script was not accessible.

## Review map and claim checklist

| Claim | Manuscript | Supplement | Critical review question |
|---|---|---|---|
| Exact unrestricted region | §2, Theorem 1 | A–C | Are the cost inequality and uniform comparator valid over every admitted topology and size? |
| Fixed persistent order | §3, Theorem 2 | D and C | Do cuts, label counting and shared weights match exactly, including degenerate partitions? |
| Fixed kinetic cap | §4, Theorem 3 | E and C | Does uniformization yield an outer bound without granting a clock, and does strict slack suffice? |
| Positive-budget separation | §5, Theorem 4 | F–G | Do the necessary inequalities cover arbitrary finite rates, and do witness power and score comparisons use the same accounting? |
| All finite horizons | §5, corollary | F–G | Do both endpoint gaps remain positive for the same fixed witness? |
| Held-sensor contrast | Introduction and §3 example | C and D | Does the pulse access contract differ even under the same effective rate ceiling? |

Critical antecedents: Dobrynin–Stroujkova arXiv:2611.20248v1 S8/S9/S11, Gorle–Weissman arXiv:2610.27737v2 §12.3.1, Strasberg et al. 2017 Eq.107 (preprint version), Hellman–Cover and Leighton–Rivest. The [attribution review](../05_Research_Journal/Attribution%20and%20second-agent%20review%20disposition%202026-12-12.md) and previous originality notes document source-reading depth. A reviewer must separately assess originality, not infer it from the certificate. External expert review and target-journal editorial/typesetting decisions remain outstanding. The reviewer-provided local commits are not recovered by this branch.


## Optional explanatory figures

From the repository root, with NumPy 2.3.5 and Matplotlib 3.10.8 (tested CPython 3.13.5), run:

```sh
python 04_Experiments/plot_rare_pulse_review.py --out figures
```

The script executes the unchanged primary rational certificate and verifies that the reconstructed exact per-cell square-score maxima equal the certificate's original values. It writes two vector PDFs and PNG previews. Figure 1 explains the equal posterior partition and the two separate asymptotic coefficients (order-only and kinetic-only); the 90% thresholds are separate necessary conditions, not an attained joint frontier. Figure 2 displays the entire two-label posterior-bias domain, the rational cell upper bounds and illustrative floating-point evaluation of the analytical envelope, and the unchanged three-label witnesses on a zero-baseline scale. Horizontal witness lines do not depend on the two-label bias parameter; the shaded region is not an attainable set. Neither figure supplies additional proof, a new numerical optimization, or a new theorem. The old design-search sweep is deliberately not plotted as a frontier.


## Optional external-data and experimental-feasibility audit (13 December UTC)

See [external data validation and experimental feasibility](../05_Research_Journal/External%20data%20validation%20and%20experimental%20feasibility%202026-12-13.md). External synthetic benchmark dwell records and one repository-labelled biological current trace were directly analyzed. Three published benchmark generator configurations and 200 randomized joint models were checked numerically. These checks support implementation of the shared age/arrival identities and illustrate the importance of testing statistical assumptions; they do not prove the theorems or establish experimental thermodynamic validity.

```sh
python 04_Experiments/validate_external_pulse_models.py
python 04_Experiments/estimate_pulse_detection_effort.py 04_Experiments/check_reduced_certificate.py
# Optional, network required, Node >=18:
node 04_Experiments/analyze_public_pulse_traces.js
```

The first two Python scripts were run with committed-source hashes checked. The trace-statistics routines were run on pinned connector contents; the network wrapper was not run. The detection-effort calculation uses an exact stationary Poisson-equation variance and an illustrative asymptotic-normal confidence half-width, not a finite-sample guarantee. Real-data archives beyond the two accessible trace projects could not be downloaded in the research runtime. No empirical measurements of the actual certified pulse devices or their complete cost have been obtained. Primary mathematical scope, certificate and review PDF remain unchanged.

## Final author-review paper

Use [publication source and build guide](rare-pulse-publication/README.md). The 13-page draft includes the latest audit qualifications and additional optional `python 04_Experiments/check_pulse_collision_comparator.py` checks. The earlier review artifacts remain historical versions. The primary exact certificate and both figures are unchanged. No qualified independent review, public release, author declarations or submission performed.

## Referee-response revision (13 December 2026)

Supersedes the 13-page ca564d9 author-review draft. The revised 15-page paper addresses the supplied simulated referee's requests: numbered uniform comparator lemma; explicit normalized remainder and finite-net Hausdorff proof; high-label, tied-cut and telescoping Abel-error details; resource-boundary table; fixed finite irreducible background implies O(B²) for squared-mode benefit and MI, with kernels allowed to vary. This last remark follows directly from marginal mixing and the existing comparator, not a new principal theorem or an energy-span necessity theorem. All four principal theorem statements, finite-budget witness parameters, exact certificate and both scientific figures remain unchanged in substance. The illustrative external chain is now described as a fixed topology, not fixed frequency-independent rates.

Five Python computations rerun with CPython 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8: all output logs byte-identical to preceding release. Double pdfLaTeX build succeeds (15 pages), no overfull or unresolved-reference warnings; all pages rendered and layout checked. Local PDF SHA-256 094a225fd61e8f4557cfa9ddfa0ee64bf6b2ca1ae3e5206fdd13798f4f58a8a3. The revised optional Node script supports local original bytes named by the pinned Git blob SHA (no extension): node 04_Experiments/analyze_public_pulse_traces.js --offline-dir DIRECTORY. Local synthetic fixture and altered-byte rejection passed, Node 22.16.0. Raw external traces not retrieved or redistributed; no new experimental claims. No new literature search; earlier source comparisons retained. Author approval of attribution, licensing, archival identifier, declarations and submission remains outstanding, as does qualified independent specialist review. No merge or public submission.
