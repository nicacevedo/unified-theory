# Project goal and targets

**30 November 2026 UTC. Reviewer proposal (second agent) for the user's decision; it does not replace the [Research statement](Research%20statement.md).** It narrows the long-term ambition into one checkable goal, two papers and a short list of targets. Each target has a completion test and a stop rule. The aim is to stop the drift into ever more S-numbered special cases.

## Diagnosis (what is weak so far)

1. **Too many results, no spine.** S1–S27 are mostly correct (see reviews of [b5ba058](../05_Research_Journal/Review%20of%20hybrid%20certificate%20and%20physical%20models%202026-11-29.md), [S11–S22](../05_Research_Journal/Review%20of%20S11-S22%202026-11-30.md) and S23–S26 below). Many are standard tools applied to one model:
   - PASTA/resolvent sampling;
   - log-sum convexity;
   - weighted-automaton equivalence;
   - k-wise independence;
   - Dechant's constrained transport.
   Several "reversals" or "symmetry breakings" were later qualified (S15, S22).
2. **Novelty is unproven for the core.** K8 combines a learning-rate dissipation term with Dechant's activity-constrained transport. The repo itself says no novelty is established.
3. **Exact versus practical.** S24 is an exact separation worth 2.2e-8 capacity units. Exact distinctions without tolerance or resource scaling do not answer "which system for which task".
4. **Resources stop at the interface.** Coupling strength, decoders, encoders and fabrication are unpriced, so design conclusions remain model-internal.

## Goal (one sentence)

**Determine, for a declared class of downstream physical contexts, how much of a physical mechanism's behavior an abstraction must retain to preserve task performance and resource cost within ε, and what physical resources a context must spend to exploit what the abstraction discards.**

This is the research statement's "candidate initial question" (when can one component replace another?), made quantitative. The existing results slot into it:

| Layer | Exact | Approximate (ε) | Resource converse |
| --- | --- | --- | --- |
| One-time decision at the device | posterior ensemble (S8a), K8 frontier | — | K8: W ≥ ℓ + H_A(V) |
| Serial readout | S16–S19: (U, T, W, A) | S18 TV bounds | S16 work contractions |
| Parallel / fan-out | S23 mixed laws; S24 no finite order | **S27: order k(ε, B), independent of n** | **S27 converse: B^{k+1}e^B/(k+1)! ≥ ε²** |
| Joint design | S22′/S26 operating speed | — | S26 |

## Two papers

**Paper 1 — restricted frontier (exists; needs gatekeeping, not new results).** K8 → S1–S3 → S7′/S12/S15 certified separations, with S22′/S26 as the co-design example.
- *Completion test:* one external referee and a theorem-by-theorem comparison against Barato–Hartich–Seifert (learning rate), Dechant 2022 §V, Shiraishi–Funo–Saito / Vo–Van Vu–Hasegawa (activity bounds), Ouldridge–Govern–ten Wolde (copying) and Boyd et al. (modularity).
- *Stop rule:* if the K8 frontier with attainment appears in that literature, reposition Paper 1 as an application (architecture separations) and do not claim the frontier.

**Paper 2 — abstraction order versus physical resources (new; the main research target).** Contents: S23/S24 (exact), S27/S27b (approximate, n-independent) and the targets T1–T4.
- *Completion test:* matching upper and lower bounds on the ε-sufficient abstraction order in terms of at least two physical resources (coupling and refresh rate or work), with a temporally realized lower-bound family.

## Targets (ordered)

| ID | Target | Completion test | Stop rule |
| --- | --- | --- | --- |
| T1 | **Rate–mixing damping.** Bound the *task-relevant* discrepancy for X_0 decisions by coupling × E[mixing factor at the newest sample]. For example, with upstream spectral gap g and total refresh rate Λ, a factor like Λ/(Λ+g), which turns refresh rate (hence S16 work) into the controlling resource. | Theorem plus an exact check on the S24 n=3 chain. | If no factorized bound holds, give a counterexample. |
| T2 | **Temporally realized lower bounds.** Upstream CTMCs with N hidden states, order-k agreement, and a (k+1)-th temporal parity moment not exponentially small in k. Alternatively, an upper bound on that moment in terms of N, rates and k. This links hidden state count to abstraction order (the S23 N₁+N₂−1 bound is the exact end). | Explicit family or inequality, checked exactly for k=2,3. | — |
| T3 | **Merging networks.** Extend S27b to multi-parent (merging) DAG nodes, or a counterexample where merging nodes recover high-order structure cheaply. | Theorem or counterexample. | — |
| T4 | **Price the coupling.** Relate reader coupling J (β = tanh(J/θ)) to a thermodynamic or preparation cost, so the converse is in work units. | Bound in work units, or an argument that coupling is a non-dissipative design resource and must be reported separately. | — |
| T5 | **Novelty gate.** Settle prior art for S24 (parity/k-wise processes), S27 (noise stability, bounded indistinguishability) and K8. | Literature note with exact theorem citations. | Precedes any manuscript claim. |

**Deprioritized:** J-versus-P/H under the common S15 readout, further numeric gap refinements, and new architecture-specific constants. These stay as applications in Paper 1.

## Working rules

- One theorem, one completion test, one review per target. No new S-number without a stated place in the table above.
- Report the size of an effect next to every exact separation.
- Prefer a result whose converse is in resource units over one that is only a counterexample.

## Target progress (30 November 2026, continuation)

[Quantitative interface continuation](../03_Theory/Quantitative%20interface%20continuation.md): T1 scoped completion for real fair-binary classification with autonomous telegraph X; arbitrary losses remain open. T2 partial completion: finite reciprocal driven phase process realizes an order-n moment discrepancy ≥3/8 and odd-n scheduled-sample classification gap ≥585/4096, with explicit growing physical resources. A matched exponential-refresh lower bound remains open. T3 scoped completion for finite merging DAGs with every root access through independent noisy first-layer events; the relevant budget counts those events, not queried nodes. Exact lag-memory RO4 lower proof also completed. T4 and T5 remain gates. No external peer review or originality claim.

## Autonomous lower family and work-price gate (30 November 2026)

[Continuation](../03_Theory/Autonomous%20refresh%20and%20pulse%20access.md) provides T2 autonomous binary-reader lower family with constant risk gap, but quadratic rather than matching linear coupling order. T4 scoped work conversion under known mixing and minimum rate, with counterexample to universal conversion. Reciprocal event-channel prediction has logarithmic cost even without a background rate cap; two memory states suffice, whereas a freely supplied timestamp gives linear information in acquisition power. The accounting conventions are separate, not equivalent physical implementations. T5 remains a gate; closest entropy-balance ingredients attributed.

## Agreed direction and integration milestone (1 December 2026)

The user endorsed prioritizing formal integration, novelty and substantive resource converses over further isolated examples. Keep the broad research statement unchanged. Use Goal-T1…Goal-T5 for project targets to distinguish the old tracking theorem IDs. The main deliverable is [Paper II working outline](../06_Manuscripts/Resource-constrained%20computational%20abstraction.md), grounded in [access-constrained computational equivalence](../03_Theory/Access-constrained%20computational%20equivalence.md): exact path/work substitution and an exact sharp multi-task asymptotic frontier supply the requested theorem-level bridge. This is a restricted milestone, not a universal theory. Next gate: adversarial proof review and theorem-level prior-art comparison before further extensions. Retain Paper I as a restricted posterior-frontier manuscript; reserve a focused rare-observation manuscript for a later decision. Goal-T2 matching autonomous complexity, Goal-T4 without minimum rate, and Goal-T5 remain open; FM1 is proved only for directed chains.

## Joint-resource milestone (2 December 2026)

[Bounded-bias joint frontier](../03_Theory/Bounded%20transition%20bias%20and%20joint%20resource%20frontier.md) establishes uniform matching small-power orders connecting local transition asymmetry, memory order, fixed kinetic ceiling and charged acquisition. Explicitly distinguish irreducible and freely prepared modes. This advances quantitative realization complexity; it does not resolve general temporal abstraction (Goal-T2), full novelty (Goal-T5), or exact finite-power optimization. Next: independent review, focused prior-art comparison and manuscript consolidation; only then extend to global driving/physical preparation constraints or sharper finite-budget guarantees.
