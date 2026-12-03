# Repository-wide assessment, 2 December 2026

This folder holds an external critical review of the whole repository and of both open branches. It is intended for the workers on each branch. **Nothing in it changes any result note.** Fixes are listed below for the owner of each branch to make.

## Provenance and limits

- **Who reviewed:** nine AI reviewers (Claude Opus 5.5 subagents, run read-only) and a coordinating session. None of them took part in the authoring sessions.
- **Not a human review:** the reviewers come from the same model family as several of the repository's authors. Treat this as a careful second reading, not as an independent human referee report. Do not cite it as "independently refereed".
- **Snapshots reviewed:**
  - `main` at 6c4780d;
  - `research/interface-continuation-20261130` at a7ce0db (main 6c4780d plus 13 commits; draft PR #1);
  - `conversation-a/foundations-2026-12-02` at 731a960 (main 6c4780d plus 5 commits).
- **Status of the findings:**
  - Items under "Defects" were checked against the source text.
  - Items under "Follow-ups" are uncertified reviewer observations. Verify them before relying on them.

## Contents

- [Assessment summary](Assessment%20summary.md): the conclusions as given to the project owner.
- [Long-form assessment](../../05_Research_Journal/Repository-wide%20critical%20assessment%202026-12-02.md): bottom line, ranked contributions, defects with file and line references, critique and recommendations.
- [`reports/`](reports/): one referee report per cluster.
- [`checks/`](checks/): the reviewers' own check scripts and lookup outputs. They need Python 3 with numpy, scipy, sympy and mpmath. They were written against the snapshots above, so they may need paths or constants adjusted if the notes change. Downloaded PDFs, extracted paper text and vendored libraries were not committed.

| Report | Cluster | Branch it mainly concerns |
|---|---|---|
| [A](reports/A%20-%20Track%20I%20tracking%20and%20activity%20frontiers.md) | Track I: tracking bound, K8, I2, activity frontiers | main |
| [B](reports/B%20-%20Retention,%20change%20detection,%20passive%20vs%20driven.md) | Retention, multi-horizon, change detection, passive vs driven, Conjecture A | main |
| [C1](reports/C1%20-%20Foundational%20framework.md) | Unified computational theory (U1–U4), framework claims | main |
| [C2](reports/C2%20-%20RC%20model%20and%20cross-substrate%20comparison.md) | RC model, cross-substrate comparison, shared benchmark | main |
| [D](reports/D%20-%20Multitask%20architecture%20separations%20(Paper%201).md) | Paper 1: S1–S15, S3/S7′ certificates | main |
| [E](reports/E%20-%20Dynamical%20interfaces%20and%20composition%20(Paper%202).md) | S16–S27 interfaces, composition, abstraction order | main and research branch |
| [F](reports/F%20-%20Rare%20observations%20and%20pulse%20memories.md) | RO1/RO2 (on main, commit 1b404cc); sharp pulse asymptotics, FM1, bounded-bias and global-cycle frontiers (research branch only) | main and research branch |
| [G](reports/G%20-%20Branch%20conversation-a.md) | Passive realization, relaxed power–modulation frontier, finite-speed price | conversation-a |
| [H](reports/H%20-%20Literature%20reliability%20audit.md) | Literature base: citations, IDs, claimed findings | all |

## Actions by branch

The long-form assessment §4 has the full defect list. Here each item is assigned to the branch whose files it touches. Both branches contain main's files, so the main-branch items also apply there until the branches are merged.

### main (and inherited by both branches)

1. `03_Theory/Constructive resource-preserving reduction.md:30` says the stationary projection "need not minimize the exact projected path KL".
   - Conversation-a §1 proves this wrong: q̄ uniquely minimizes the forward projected-path KL among homogeneous Markov macro models.
   - Correct the sentence, and annotate theorem register line 201 and historical audit line 143. Coordinate with conversation-a, which holds the proof.
2. Stale or overstated text:
   - `Joint posterior-dynamical design.md:137`: the claim was superseded.
   - `Noise-limited abstraction order.md:5`: the wording is overstated.
   - `Task structure and physical interaction.md:73`: "nonlinear task" should be "parity".
   - `Weak-coupling retention.md:15–16` and register R5: the proof only covers devices whose input-dependent kinetics vanish at weak coupling.
3. Leftovers of the withdrawn "fuel helps" claim:
   - `Passive versus driven separation.md:129`;
   - `Retention falsification search.md:65, 88–92`;
   - `Change detection search.md:50`;
   - `Theoretical synthesis.md:41`.
4. `03_Theory/Rare observations without rate caps.md:72` (RO1/RO2, on main): says the third state is necessary at arbitrary speeds; that holds only for memory-only readout (joint readout needs two states). Contacting Dobrynin–Stroujkova about RO1/RO2 is the project owner's decision.
5. `04_Experiments/certify_interfaces.py:91–93`: assert positivity of D, D(1+3t) and N̄. They are in fact positive, so the result stands.
6. Bibliography (report H):
   - Benvenuti–Farina DOI should be 10.1109/TAC.2004.826715.
   - Das et al. (PRE 95 062410): author order and title.
   - Censi: the year is given as both 2015 and 2016.
   - Missing authors: Ngampruetikorn–Schwab–Stephens 2020 and Tasnim–Freitas–Wolpert 2024.
   - The telegraph-filter density should be credited to Horsthemke–Lefever, not Frydel 2022.
   - `Tracking and activity frontiers.md:38`: 0.11677 should be 0.11676.
   - Restricted comparison: θ is used for two different quantities.
7. Audit vocabulary, for example `Thermodynamic tracking bound.md:20` and register K2–K7: relabel same-model-family checks as "author-side check by a second agent".
8. Reproducibility:
   - Add a `requirements.txt` (numpy, scipy, sympy, mpmath).
   - Note that `check_joint_design.py` and `check_temporal_transport.py` must be run from `04_Experiments/`.

### research/interface-continuation-20261130 (draft PR #1)

1. Everything under main above.
2. `Sharp pulse asymptotics.md:14–16`: state that the constant (ln2 − π²/24)/(rθ) is the known ideal benchmark (Gorle–Weissman) divided by θ. Also state the regime: f/r ≲ 1e-9 with L^(−1/2) convergence.
3. Before any outreach on the rare-pulse line, credit the antecedents in full and state the regime up front. Contacting Dobrynin–Stroujkova is the project owner's decision; do not do it without approval.
4. The finite-memory search follows the bibliography of Petkov (Hexagon), which is AI-assisted and unrefereed. Check its primary sources directly (report H).

### conversation-a/foundations-2026-12-02

1. **The D8 numerics run outside the proof's regime** (`Stationary power coupling frontier and finite speed price.md:132`).
   - The proof sets δ = η^{3/4}, so η/δ → 0. Every listed run has η/δ ≥ 1.25; for example η = 0.0625 with δ = 0.05, whereas η^{3/4} = 0.125.
   - With the note's schedule, a second target fails: g₀ = [[0,2],[1,0]], g₁ = [[0,1],[3,0]] with q = 1 gives path error 0.13–0.18 and power 0.10–0.19 against w = 0.236.
   - In the proof's regime the runs converge, but slowly.
   - Rerun on the proof's schedule and report the second target (report G, `checks/G/`).
2. Propagate the §1 correction to main's `Constructive resource-preserving reduction.md:30` (see the first main item).
3. Before merging: link the results into the theorem register, add citations, and remove the "Conversation A" framing.
4. Open question: the fixed-rate frontier gap appears to scale as 1/K, while the proved bound gives only K⁻².

## Follow-ups (uncertified)

- **S3 with per-run demands.** If every run must meet all three demands, local devices need w ≥ 2F(1/2) = 1.2465 (arithmetic verified), against the integrated witness's 0.8297. A single hybrid reaches ≈1.04 and the integrated work-only optimum is ≈0.805; both are uncertified.
- **S3 leakage tolerance.** The separation survives leakage up to about 1.6e-3. This is numerical only; certify it before stating it.
- **The withdrawn 20 kT artefact.** Passive b ≤ δ/4, so an energy cap is in effect a cap on the modulation range δ. The right reading is "fuel substitutes for modulation range". Next step: compare at a fixed δ of 5–20 kT.
- **Digital baseline.** A sketch suggests a sampled digital comparator needs w ≳ 1.47 to meet the S3 budget. It is not rigorous.

## Decisions reserved for the project owner

- Whether and how to contact Dobrynin–Stroujkova (RO1/RO2).
- What to do with draft PR #1 and the conversation-a branch, including the merge order.
- Whether to freeze new numbered results, re-scope the title, and seek a human expert referee before submission. All three are recommended.
