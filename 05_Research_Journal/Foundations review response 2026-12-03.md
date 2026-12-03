# Foundations review response — 3 December 2026

Reviewed snapshot 731a960 and [Report G](../07_Reviews/2026-12-02%20Repository-wide%20assessment/reports/G%20-%20Branch%20conversation-a.md), [assessment summary](../07_Reviews/2026-12-02%20Repository-wide%20assessment/Assessment%20summary.md), and the framework and interface reports. Repository-wide assessment is a read-only second-session AI review, not a human referee. No new numbered results in this revision.

## Action taken on the foundations branch

- Propagated the stationary forward path-KL correction into the reduction note, theorem register and historical audit; linked the exact proof.
- Registered the existing physical-realization drafts and section-specific evidence status; removed conversation framing from their introductions. Added internal prior-art links to Track I audit and P1.
- Labelled the original D8 schedule exploratory and superseded as general convergence evidence. Its ratio eta/delta does not tend to zero. The reviewer is correct.
- Added reproducible D4 reruns on both A5 and the reviewer's second target (G2). The earlier D6 estimate provides a conservative K^(-2) lower scaling, not the conjectured sharp K^(-1).
- Shared review folder unchanged. No changes to main or research/interface-continuation; KL correction still needs to be propagated to them in a coordinated commit/merge. No outreach or merge performed.

## Reproducibility and corrected results

Run `python 04_Experiments/check_efficiency_review_revision.py A5` and `python 04_Experiments/check_efficiency_review_revision.py G2`. This adapts the existing author script to both targets. It computes the stationary marginal TV plus expected total absolute projected rate discrepancy times H=1, a conservative upper bound on full-path TV by coupling. The reviewer reports pair TV at lag 0.5, not a path bound. All runs below passed the existing stationary balance, detailed balance, opposing drift, and split cost checks. Floats, no interval verification.

| Target | eta | delta | L | N device | H=1 path bound | W/theta |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A5 exploratory | .125 | .08 | 3000 | 18003 | .00839423 | .852824499 |
| G2 exploratory | .125 | .08 | 3000 | 12002 | .59634205 | .112679613 |
| A5 | .06 | .121230930 | 1500 | 9003 | .00214066 | .859125991 |
| A5 | .03 | .072084342 | 3000 | 18003 | .00156849 | .856890331 |
| A5 | .015 | .042861606 | 6000 | 36003 | .00351952 | .855080228 |
| A5 | .0075 | .025485664 | 12000 | 72003 | .00772752 | .853099308 |
| A5 wider | .06 | .121230930 | 3000 | 18003 | .00166983 | .859428358 |
| A5 wider | .03 | .072084342 | 9000 | 54003 | .000462490 | .857487493 |
| A5 wider | .015 | .042861606 | 18000 | 108003 | .000149076 | .856615760 |
| G2 | .06 | .121230930 | 1500 | 6002 | .07722634 | .226087851 |
| G2 | .03 | .072084342 | 3000 | 12002 | .07906208 | .222261984 |
| G2 | .015 | .042861606 | 6000 | 24002 | .03884519 | .229126742 |
| G2 | .0075 | .025485664 | 12000 | 48002 | .02958633 | .230192476 |

A5 target w=.856188203, Bcrit=5.137129215, K0=11/3. Last wide A5 cap=3.863919; last G2 cap=3.220802; G2 target w=.235757825, Bcrit=log(6), K0=3. Corrected runs use delta=eta^(3/4). Boundary mass for A5 can increase despite larger L when drift weakens; neither schedule is guaranteed monotone. Larger widths recover convergence in these runs, but state counts are high and no practical size bound or universal numerical conclusion follows. G2 under old schedule is a genuine failure of numerical generalization, not a counterexample to the theorem's asymptotic quantifiers. We must not confuse near-target work with exact or low-error behavioral realization. These are author-side reruns, not human review or certified simulations.

## Research decisions recommended

1. Freeze new numbered results while correcting and consolidating the existing record. Preserve the broader unified theory as a research ambition, not the title or conclusion of current technical manuscripts.
2. Highest-priority foundations proof audit: C3, B4, D4 boundary concentration, D7, C5 compactness and A4; complete the closest-prior-art comparisons in Report G. Read original papers, especially hidden pumps/ratchets, stochastic driving, information reservoirs, path irreversibility, finite-time thermodynamics, and relevant positive realization/testing equivalence. No novelty clearance yet. Recent citations and secondary indexes need source checks. Report G's recommendation that D6 may scale like 1/K is a conjecture.
3. Do not mistake the fixed-rate frontier for a solved problem. It is worthwhile after the audit, but not the sole path to a general theory. A genuine composition theorem with physically priced interaction, a positive-realization theorem and an explicit controlled computation/reuse task would address the original project more directly than another special-case stationary sensor coefficient.
4. The author review regards the relaxed frontier as promising but the branch is not yet publication-ready. Unpriced kinetic gating, input maintenance, graph degree, energy span and preparation/fabrication remain limitations; model scope and approximation order must be prominent. Seek qualified human critique before submission.

Remaining branch-wide and inherited fixes are recorded in the shared review README. Main-branch cleanup (including RO1/RO2 memory-only qualification) should be coordinated with other workers; merge order and outreach remain project-owner decisions.
