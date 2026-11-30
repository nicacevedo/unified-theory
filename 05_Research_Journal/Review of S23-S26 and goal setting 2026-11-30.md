# Review of 713f071 (S23–S26), fixed-tolerance result S27, and project goal

**30 November 2026 UTC. Second-agent review; not external peer review.**

## Verification of 713f071
- `check_parallel_interfaces.py` passes (SymPy 1.14, Python 3.9; fairness_env).
- An independent referee subagent checked:
  - every S23–S25 claim, the hidden-state K8 projection and the S18 repeated-rate rule: **all correct**;
  - the n=3 witness, reproduced on explicit 384- and 768-state full chains.
- Convention fixes are recorded in [Parallel physical interfaces](../03_Theory/Parallel%20physical%20interfaces.md) under "Review revision".
- **S26** reproduced at 30 digits:
  - optimum G*=1.34827924626 (root of KN(G+l)(G−m)=D(G+λ)²), with KN>D;
  - w*=1.66293229849, total activity 0.73602875, against w=2.02653847 and activity 1.51866667 at G=3;
  - a grid search confirms the global minimum.
- The S22′ integral proof is valid; the pointwise inequality uses G+t<H0 because l<r. S26 makes the S22′ dominating device G′=17/6 (w=1.991463) obsolete as the "best" design.
- The worker's summary agrees with the repo for S23–S26.

## Assessment of the worker's claims
- **"Most important new finding" (S24) is overstated as a scientific advance.** It is correct, but the mathematics is the known k-wise-independence/HMM-order phenomenon. Its effect size is 2.2e-8 capacity units, or TV 7.3e-5. That parallel fan-out needs multi-time statistics is expected once readers sample a shared history.
- **The worker's stated boundary (fixed tolerance) now has a first answer.** See below.
- **Maturity scores** (4/5 etc.) are self-assessments and should not appear in research text.

## New: S27 noise-limited abstraction order
[Note](../03_Theory/Noise-limited%20abstraction%20order.md); [check](../04_Experiments/check_noise_abstraction.py).
- If two mechanisms agree to order k, every bank of noisy readers has TV ≤ sqrt(e_{>k}(a)) ≤ sqrt(Σ_{m>k}B^m/m!). The bound is independent of the number of readers, their rates and the sampling times.
- It is exactly tight for binary parity at n=k+1.
- S27b extends it to fan-out trees.
- S27c adds staleness: the risk difference is ≤ min(coupling bound, ½·sqrt(N)·Λ/(Λ+g)), with an exact product bound for the X-dependent part. Whether the risk itself obeys a product bound is open.
- The converse prices high-order temporal exploitation in coupling: B^{k+1}e^B/(k+1)! ≥ ε².
- Prior art: the mechanism is folklore (piling-up lemma; bounded independence plus noise; noisy-leakage masking). The project claims only the physical-abstraction interpretation.
- Codex adversarial check: S27/S27b/S27c confirmed; five corrections applied, recorded in the note.

## Literature audit (subagent, targeted; abstracts plus selected texts)
- **Q1 (order hierarchy):** known in automata/HMM theory; no physics "serial vs parallel" statement found.
- **Q2 (S27):** see above.
- **Q3 (K8 frontier):** no combined learning-rate plus activity-constrained frontier with attainment and posterior optimization found. The closest sources are arXiv:2509.21985 (Maekawa et al., information-flow trade-offs, bipartite Markov jump) and arXiv:2504.09981 (Matsumoto–Sasa–Dechant). Both must be read in full before any novelty claim.
- **Q4 (slower co-designed memory):** partial antecedents in Govern–ten Wolde 2014 and Malaguti–ten Wolde; no explicit readout-driven slowing found.

## Project goal
[Project goal and targets](../00_Research_Vision/Project%20goal%20and%20targets.md) sets:
- one goal: ε-sufficient abstraction versus the resources needed to exploit what it discards;
- two papers: Paper 1, the restricted frontier, needing review and a novelty gate; Paper 2, abstraction order versus physical resources;
- targets T1–T5 with completion tests.

S27/S27b/S27c are the first Paper-2 results. J-vs-P/H is deprioritized.

**Next decision for the user:** approve the goal and the Paper 1 / Paper 2 split. Paper 1 needs the full-text comparison with arXiv:2509.21985 and 2504.09981 plus an external referee. For Paper 2 the next target is T2: temporally realized lower bounds linking hidden state count to abstraction order.
