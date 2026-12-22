# Resource-constrained computational abstraction and composition

Working outline, 1 December 2026. Not a submission or externally refereed manuscript. The scientific claim to evaluate is a restricted theory for stationary finite-state stochastic physical systems, not a universal account of computation.

## Central question

When can one physical mechanism replace another in a specified class of downstream contexts without impairing tasks or increasing physical resource requirements? Conversely, what physical information and dynamics must be retained to achieve specified performance?

## Common setup

Define source, physical memory, access channel O, admissible rates and marked transition accounting; tasks are posterior benefits or path losses; resources are separate mean work, activity, memory order, coupling, rate and latency coordinates. Upper images encode simultaneous feasibility. Source maintenance, preparation, fabrication and decoder costs must be included if a context claims to compare them; they are not automatically priced by these theorems.

## Core theorems

1. Fixed-posterior access-factorized realization and thermodynamic Blackwell substitution. State exact feasibility at fixed U, and prove identical unmarked paths, equal activity and no greater modeled mean heat when richer access is freely implementable at no greater acquisition cost. This is a concrete operational upper-image inclusion, not equivalence of marked paths or arbitrary hardware.
2. Exact context-dependent abstractions for compensated refresh composition (S16–S25): U and oriented pair resolvents for serial interfaces, mixed temporal laws for parallel/DAG contexts, operational converse with rich labeled work probes. No one-time posterior alone suffices for arbitrary downstream cost.
3. Approximate abstraction under bounded physical access (S27, Goal-T1, Goal-T3): independent noise, coupling-budget factorial tail, telegraph-classification age damping, noisy-access cut for merging graphs. State resource lower family and limitations explicitly: autonomous constant gap uses quadratic coupling, exponentially many latent configurations and large kinetic separation; it does not prove a matching general order.
4. Sharp rare-pulse worked theorem as evidence of quantitative realizability: matched-marginal O(f²) latest-event garbling; entropy-constrained selective recording; limiting downward convex hull of integrated task response vectors; finite-action tie distinction. Use the two-bit separate/joint access example to derive a strict simultaneous-task separation rather than assume integrated access always helps. Full rare-pulse proofs are in the theory note and can form a separate focused paper later.

## Evidence and boundaries

Principal proof: [Access-constrained computational equivalence](../03_Theory/Access-constrained%20computational%20equivalence.md). Existing exact and approximate results: [dynamical interfaces](../03_Theory/Dynamical%20interfaces%20for%20physical%20composition.md), [parallel interfaces](../03_Theory/Parallel%20physical%20interfaces.md), [noise-limited order](../03_Theory/Noise-limited%20abstraction%20order.md), [quantitative continuation](../03_Theory/Quantitative%20interface%20continuation.md). Author verification script check_access_unification.py is executed; independent review pending. Do not treat outline as a completed paper.

## Publication gates

Compare theorem statements, not just keywords, against Blackwell/Le Cam, Censi, stochastic realization and lumpability, thermodynamic coarse-graining and information flow, noise/masking, and age-of-information remote inference. Determine which new mathematical claims survive and which are applications. Independent external review, coherent accounting boundaries, and a matched resource-complexity result beyond the present restricted classes remain important. No universal cross-substrate dominance claim.

## New resource-realization milestone (2 December 2026)

[Bounded transition bias and joint resource frontier](../03_Theory/Bounded%20transition%20bias%20and%20joint%20resource%20frontier.md) supplies matching order bounds connecting physical state count, local entropy increment cap, positive fixed exit ceiling and mean power, uniformly in growing state count. Prepared ensembles and irreducible memories have different feasible scaling. This should be a focused worked theorem or separate pulse manuscript, not a claim that arbitrary physical co-design is solved. Independent audit and novelty review required.
