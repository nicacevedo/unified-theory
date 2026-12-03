# Repository-wide critical assessment — 2 December 2026

**Scope.** Every note, theorem and script on all three lines of work:
- `main` at 6c4780d;
- `research/interface-continuation-20261130` at a7ce0db, 13 commits ahead of main (draft PR #1);
- `conversation-a/foundations-2026-12-02` at 731a960, 5 commits ahead.

Both branches fork from 6c4780d. Neither is merged. Together that is about 300k words, 243 commits and about 70 numbered results.

**Method.**
- Nine fresh reviewer agents, all read-only, one per cluster: Track I; retention/change detection/passive–driven; foundational framework; RC/cross-substrate; multitask manuscript; dynamical interfaces/abstraction order; rare-observation/pulse; conversation-a; literature.
- Each read its cluster in full, re-derived the main proofs by hand and wrote its own numerical or symbolic checks rather than rerunning the authors' scripts.
- The literature audit resolved 58 arXiv IDs and 78 DOIs and checked 20 attributed claims against primary text.
- A reproducibility sweep ran all 32 check scripts on both branches.

**Limits of this review.**
- The reviewers are AI agents (Claude), the same family as several of the authors. They are independent of the authoring sessions, but they are **not** human expert referees.
- Items each reviewer did not check are listed in its report. These include the I3 interval witness, the RO4 exact moments, the D4 boundary lemma, D7, the S9/S10/S13 details, the full general proof of K8 §2, and the Access-constrained §3 comparator.
- Nothing here upgrades any result to "refereed".

## 1. Bottom line

1. **Correctness is high.** No result-breaking mathematical error was found in about 60 re-derived results. Exact constructions reproduce to rational or 1e-15 precision: S3, S7′, S12, S15, S16, S24, K8, T4, RO1, FM1 and the conversation-a relaxed frontier. The problems found are about scope, interpretation, stale text and numerics.
2. **Novelty and significance are modest.** Most results combine established tools competently:
   - the learning-rate second law (Horowitz–Esposito 2014; Barato–Hartich–Seifert 2014);
   - Dechant 2022 fixed-activity minimum entropy production, including its detailed-balance minimizer (his Eq. 42b equals the K8 attaining energies);
   - Blackwell sufficiency, Carathéodory/time-sharing, and resolvent sampling;
   - Tzeng/HMM equivalence and the L² Fourier-tail argument.

   The notes mostly say so. The genuinely new content is narrow: specific frontiers, certified separations, the rare-pulse coefficient package, and RO1/RO2.
3. **A "unified theory of physical computation" has not been delivered**, and the repository should not be read as one:
   - The framework layer has no composition operator or algebra.
   - "Capability" means the achievable set.
   - The implementation question (when does a process compute?) is cited and then sidestepped.
   - What exists is the information thermodynamics of *stationary inference of an exogenous Markov source by finite Markov memories*.
4. **Physical relevance is weak**, for three reasons:
   - The interaction Hamiltonian, decoder, branch preparation, input maintenance, clocks and insulation hardware are free.
   - Several frontiers are attained only by prepared non-ergodic mixtures (ensemble time-sharing).
   - Effect sizes are small (≈5 %, 2e-8, 0.004/3.59) or live in extreme asymptotic regimes (f/r ≲ 1e-9).
5. **The process has two sides:**
   - *Weaknesses:* very high velocity (190 commits on 28 November); proliferating IDs, with collisions; self-audits by same-family agents labelled "independent"; stale text left behind after corrections.
   - *Strengths:* a real correction culture, explicit scoping, exact certificates, and an honest literature base with no fabricated citations.

## 2. Assessment by line of work

| Line | Correct? | Significance | Novelty (closest prior work) | Verdict |
| --- | --- | --- | --- | --- |
| Track I (T1–T4, K1–K9, I1–I3) | Yes. 3000 random devices, 300 non-reversible K8 constructions exact to 3e-13 | Modest | T1 = learning rate + Jensen. K8 = learning rate + Dechant Eq. 38/42b + stationarity. Missing: information design / rational inattention (Kamenica–Gentzkow, Caplin–Dean, Morris–Strack) | K8 is a clean convex design tool; I2 (modulation-capped passive region) is the most physical. The gating/sentinel "architecture" story is time-sharing. The jump-vs-diffusion "separation" is unsupported |
| Retention, change detection, passive vs driven (R, M, D, P) | Yes; R1 coefficients match to 7 digits; D6, P3 witness reproduced | Modest; conjecture A is the real open problem | Mancini–Marsili–Walczak 2015; Bo–Del Giudice–Celani 2015 (D6 corollary); Mehta–Schwab 2012 | R1's proof covers only kinetics whose input dependence vanishes with ε; R5's "weak coupling proved" is too broad. "No numerical evidence remains" is too strong (driven leads 0.25–2.4 %; optimizer error ≈5 %) |
| RC / cross-substrate | Yes; source-power Monte Carlo 0.1802 ± 0.0008 vs 0.18 | Mostly textbook; T4 is the exception | Still et al. 2012; Barato–Hartich–Seifert 2014 (not cited in the main note) | T4's lesson is that a constant posterior magnitude is optimal at fixed Jeffreys divergence, not "bits beat RC". About half the ~31k words can be archived. "Cross-substrate" overstates a Gaussian-linear vs binary-sensor comparison |
| Framework (Unified theory, U1–U4) | Yes; U2 8-state witness rebuilt | Bookkeeping plus one neat access theorem (U2) | Censi co-design; Blackwell/Le Cam; resource theories; Kolchinsky–Wolpert 2021 protocol constraints | No framework-level theorem. The "formal core" is definitions plus known lemmas, with a changelog appended. "Locality imposes a multiplicative cost for nonlinear tasks" is proved only for parity |
| Multitask manuscript (S1–S15) | Yes; S3 exact (½ln(205/39) = ½ln5 + atanh(1/40)); 691-box certificate sound | Modest; the gap is ≈0.047 kT per correlation time (≈5 %) | Ngampruetikorn–Schwab–Stephens 2020; Boyd et al. 2018 | Demands are ensemble averages, so specialists time-share (≈38 % local, 62 % parity). Leakage tolerance ≈1.6e-3 (numerical). The S15 reversal is against the J0 subfamily only. Not acceptable as written; a focused rewrite fits PRE / J. Stat. Mech. |
| Dynamical interfaces and abstraction order (S16–S27, Goal-T1–T4) | Yes; S16 on a full chain, S24 on 384/768-state chains, S27 random tests | Modest | Resolvents (Meyn–Tweedie); Tzeng 1992; observable-operator models; S27 is the folklore L² Fourier tail (Haramaty–Lee–Viola) | S16–S17 are best read as full abstraction / testing equivalence for an insulated context class: closure holds *because* insulation is assumed (Del Vecchio–Ninfa–Sontag). S24's effect is 2.15e-8 capacity (7.3e-5 risk). The Θ(1/ε) and Θ(log 1/ε) state complexities are classical approximation in physically vacuous regimes. The Paper 2 completion test is not met (coupling n vs n²) |
| Rare observation / pulse (RO, FM1, sharp coefficient, bounded bias, global cycle) | Yes; ln2 − π²/24 re-derived two ways; FM1 1 − 1/K by brute force | **Strongest line** | Dobrynin–Stroujkova arXiv:2611.20248 (mechanism, log law); Gorle–Weissman arXiv:2610.27737 (ideal constant); Strasberg et al. 2017 (arrival KL); Hellman–Cover 1970; Leighton–Rivest 1986; Maes–Netočný; Owen–Horowitz | Details below |
| conversation-a (A–D) | Math yes; relaxed frontier reproduced at 40 digits | The most direct attack on the central question | Esposito–Van den Broeck 2011; information reservoirs; finite-time Landauer; ratchets (all uncited) | Not merge-ready (see §4). Fixed-rate gap conjectured Θ(1/K) (numerically ≈0.52/K) |
| Literature base | No fabrication; 57/58 arXiv IDs and 77/78 DOIs correct; 20/20 claims accurate | — | — | Deep but narrow (gaps in §6). The finite-memory antecedent search is essentially Petkov's bibliography |

Notes on the rare-observation / pulse line:
- **RO1/RO2** answer the two open questions that the preprint's Supplement S11 states verbatim. The preprint is real (v1, 15 Nov 2026). RO2 matters only at η = 1.
- **FM1** (posterior-cut exact K-state coefficient) is the most original mathematics in the repository.
- **The sharp coefficient** equals the known ideal age-information integral divided by θ. It applies only at f/r ≲ 1e-9 and converges like L^(−1/2).
- **Bounded bias** depends on the chosen representation. "Free prepared modes" and "slow bridge" are accounting artefacts.

## 3. Ranked contributions

**Most valuable**

1. **RO1 (+RO2).** Short, correct, sharp-constant answers to explicitly posed open questions in a current preprint. Each is a half-page modification of the preprint's own proofs. The natural route is to contact the authors or post a short note; this requires the user's decision.
2. **A focused rare-pulse paper:**
   - the sharp-coefficient converse with uniform remainders;
   - FM1 (exact K-state lower-Riemann-sum coefficient, 1 − 1/K for the squared score);
   - the kinetic ceiling;
   - the local-bias versus global-cycle orders.

   It is publishable in PRE or J. Stat. Mech. only with full credit (Dobrynin–Stroujkova, Gorle–Weissman, Strasberg, Hellman–Cover, Leighton–Rivest, Maes–Netočný, Owen–Horowitz, Liang et al.) and an upfront statement of the regime.
3. **K8 as a convex posterior-ensemble design program, with I2.** It has a constructive passive attainment and is credited as learning rate + Dechant + stationarity.
4. **S3/S7′ as a fully certified worked example of an interaction-access separation.** It needs the per-run version described in §5.
5. **The conversation-a relaxed power–modulation frontier W_rel(B) = w + D(t*(B))**, with its finite-speed separation. This is likely a new formula, but the numerics must be fixed first.
6. **S16–S17**, restated as a restricted full-abstraction theorem.
7. **Conjecture A** (J_h/4 ≤ G(rh)·b). A worthwhile open problem with proved special cases and no counterexample in thousands of devices.

The repository also has methodological strengths: exact rational, Bernstein and interval certificates; negative controls; and explicit withdrawal of artefacts.

**Weakest or most inflated**

- The "unified theory" framing and the "integration theorem" language (Unified theory:1, :134; README).
- S27 presented as a pillar of Paper 2.
- S24 presented as a finding.
- The Θ(1/ε) state complexity framed as a "necessity result".
- The activity "jump vs diffusive" claim.
- The RC comparator/hysteresis digressions.
- Optimizer frontier tables without error bars.
- "Proved, audited" / "independently refereed" labels on same-family AI checks.

## 4. Concrete defects found (to fix)

1. **Unpropagated correction.** `03_Theory/Constructive resource-preserving reduction.md:30` says the stationary projection "need not minimize the exact projected path KL". Conversation-a §1 proves this sentence wrong: q̄ uniquely minimizes the forward projected-path KL among homogeneous Markov macro models. The text is still uncorrected on main and on the research branch; theorem register line 201 and the historical audit line 143 are unannotated.
2. **Conversation-a D8 numerics.**
   - Where: `Stationary power coupling frontier and finite speed price.md:132`.
   - Mismatch: the proof uses δ = η^{3/4} (so η/δ → 0), but every listed run has η/δ ≥ 1.25. For example η = 0.0625 with δ = 0.05, whereas η^{3/4} = 0.125. I confirmed this against the note.
   - Second target fails: with the note's schedule, the reviewer's second target, g_0 = [[0,2],[1,0]], g_1 = [[0,1],[3,0]] with q = 1, gives path error 0.13–0.18 and power 0.10–0.19 against w = 0.236.
   - In the proof's regime: it converges, but slowly.
3. **Stale or overstated text:**
   - `Rare observations without rate caps.md:72` says the third state is necessary at arbitrary speeds. That holds only for memory-only readout; joint readout needs two states.
   - `Sharp pulse asymptotics.md:14–16` omits that the constant is the known ideal benchmark and omits the regime.
   - `Joint posterior-dynamical design.md:137` states a superseded claim.
   - `Noise-limited abstraction order.md:5` overstates its wording.
   - `Task structure and physical interaction.md:73` says "nonlinear task" where only parity is proved.
   - Residues of the withdrawn fuel claim:
     - `Passive versus driven separation.md:129`;
     - `Retention falsification search.md:65, 88–92`;
     - `Change detection search.md:50`;
     - `Theoretical synthesis.md:41`.
   - `Weak-coupling retention.md:15–16` versus register R5: the proof covers less than "weak coupling" in general.
4. **Certificates.** `certify_interfaces.py:91–93` does not assert positivity of D, D(1+3t) and N̄. These quantities are in fact positive, so the result stands.
5. **Bibliography:**
   - Benvenuti–Farina DOI should be 10.1109/TAC.2004.826715.
   - Das et al. PRE 95 062410: journal author order and title.
   - Censi's year is inconsistent (2015/2016).
   - Missing authors: Ngampruetikorn–Schwab–Stephens 2020; Tasnim–Freitas–Wolpert 2024.
   - The telegraph-filter density should be credited to Horsthemke–Lefever, not Frydel 2022.
   - `Tracking and activity frontiers.md:38`: 0.11677 should be 0.11676.
   - Restricted comparison: θ is used for two different quantities.
6. **Audit vocabulary.** For example `Thermodynamic tracking bound.md:20` and register K2–K7. Relabel as "author-side check by a second agent".
7. **Reproducibility.**
   - There is no requirements or environment file; the local `unified-theory` conda env lacks numpy and sympy.
   - `check_joint_design.py` and `check_temporal_transport.py` import a sibling script, so they must be run from `04_Experiments/`.
   - With numpy, sympy, mpmath and scipy installed, all 32 scripts pass.

## 5. Reviewer observations worth following up (not yet certified)

- **S3 under per-run demands.**
  - If every run must meet all three quarter-capacity demands, local devices need w ≥ 2F(1/2) = 1.2465. I verified this arithmetic.
  - That is against the integrated witness's 0.8297, a much larger and more meaningful separation than 0.83 vs 0.876.
  - A single hybrid reaches ≈1.04 (uncertified).
  - The integrated work-only optimum is ≈0.805 (grid), so the separation does not need finite activity.
- **The 20 kT episode, reinterpreted.**
  - P3 gives passive b ≤ δ/4. An energy cap therefore caps δ, and so caps passive b.
  - The withdrawn "driven beats passive" records were in effect a fixed-modulation-range comparison. That is arguably the *more* physical comparison, since cap-free passive winners need tens to hundreds of kT of input-induced modulation.
  - Better reading: "fuel substitutes for modulation range", not "fuel never helps".
  - Next step: compare at fixed δ of 5–20 kT.
- **Digital baseline.** A sketch (not rigorous) applying the learning-rate / Sagawa–Ueda bound suggests a sampled digital comparator cannot meet the S3 budget, needing w ≳ 1.47.
- **Conversation-a.** The fixed-rate frontier gap appears to scale as 1/K, while the proved bound gives only K⁻². This is a concrete next question.

## 6. Cross-cutting critique

- **Accounting boundary.** Recurrent free resources:
  - input maintenance (for passive devices all of W is supplied by whatever switches the input);
  - decoder and readout;
  - prepared branch labels;
  - arbitrary input-dependent energies and topologies;
  - kinetic gating;
  - clocks and triggers;
  - insulation.

  Headline frontiers K3, S3, bounded-bias prepared modes and the global-cycle slow bridge all rely on ensemble averages over prepared or slowly mixing components. Per-run and per-device versions are largely missing.
- **What "computation" became.** The repository treats computation as stationary inference. There is no on-demand function evaluation, erasure/reuse cycle, computational complexity, finite-time protocol or learning. Of the Plan's seven questions, none is fully answered and about four or five are touched in narrow models.
- **Literature gaps before any novelty claim:**
  - Still 2020 (PRL 124 050601);
  - past–future information bottleneck (Bialek–Nemenman–Tishby; Creutzig–Globerson–Tishby; Sachdeva et al.);
  - Marzen–Crutchfield;
  - Parrondo–Horowitz–Sagawa 2015;
  - Wolpert 2019 and Kolchinsky–Wolpert;
  - Boyd–Crutchfield ratchets;
  - Ito–Sagawa 2015;
  - information design / rational inattention;
  - positive realization (Anderson, Benvenuti–Farina, Picci);
  - testing equivalence (De Nicola–Hennessy, Larsen–Skou);
  - physical computing hardware.

  The scanned Hellman–Cover readings need human confirmation.
- **Organisation.** About 70 IDs across overlapping schemes (T1–T4 tracking vs Goal-T1–T5, P1 vs conjecture P1). README and synthesis are chronological accretions. Review logs and commit hashes appear inside the manuscript. Register cells hold both a claim and its retraction. The project's own 30 November rule ("no new S-number without a place in the table") was not followed.

## 7. Recommended decisions and next steps

1. **Freeze result generation.** Consolidate before adding cases.
2. **Re-scope the title and claims honestly**, for example: "Thermodynamic resource frontiers for stationary inference by finite stochastic memories". Keep "unified theory" as a long-term aim only.
3. **Get a human expert referee**, mandatory before any submission. Every verification layer so far, including this one, is AI.
4. **Publication path, in order:**
   - (a) RO1/RO2: decide whether to contact Dobrynin–Stroujkova or post a short note (user decision; repo rules forbid contact without approval).
   - (b) The focused rare-pulse paper (contribution 2).
   - (c) The Paper 1 rewrite: posterior program + S3/S7′ + per-run version + certified leakage threshold, with no §8. Paper 2 (interfaces) only after a genuine framework theorem.
5. **For the unifying ambition, aim for one framework-level theorem:**
   - either the converse "thermodynamic Blackwell" (does dominance at equal heat and activity force a garbling?) with a Le Cam-deficiency approximate version;
   - or a typed composition semantics with a full-abstraction theorem.

   Also price the parity interaction and decoder, and add one non-inference computation.
6. **Housekeeping:**
   - fix §4;
   - add `requirements.txt`;
   - unify IDs;
   - split the register into current claims and history;
   - archive about half of the RC material;
   - move review logs out of the manuscript.
7. **Branches.**
   - Decide on draft PR #1 (research branch) and on conversation-a. Main has not received results since 30 November.
   - Conversation-a needs the §4 items 1–2 fixes, links into the register, citations, and removal of the "Conversation A" framing before merging.

The nine reviewer reports, the reviewers' check scripts, the chat summary and per-branch action lists are in [`07_Reviews/2026-12-02 Repository-wide assessment/`](../07_Reviews/2026-12-02%20Repository-wide%20assessment/README.md) (added 3 December 2026). Correction to the branch attribution in §2: RO1/RO2 are on main (commit 1b404cc); the sharp-pulse, FM1, bounded-bias and global-cycle results are on the research branch only.
