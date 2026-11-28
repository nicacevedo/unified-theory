# Encoding a joint success-and-budget event

**Question:** Can the earlier example be represented in existing probabilistic and co-design models? This note gives two simple encodings. It does not prove any new preservation theorem, or claim that these are the only possible encodings.

**Sources checked:** Kwiatkowska et al., [authors' manuscript](https://www.dcs.gla.ac.uk/~gethin/papers/ic-probag.pdf), §2, Definition 1 and §3; Censi, [arXiv v7](https://arxiv.org/html/1512.08055), §III, Definitions 10 and 13. Turrini and Hermanns, [journal article](https://lmcs.episciences.org/1050/pdf), §§4–5, inform the limitations below. This is a focused comparison, not an independent proof audit.

## The example

Let S ∈ {0,1} indicate success and C ∈ {0,2} be an abstract cost. A outputs (1,0) or (0,2) with equal probability; B outputs (1,2) or (0,0) with equal probability. Both have success probability 1/2, cost distribution {0: 1/2, 2: 1/2} and expected cost 1. But

    P_A(S = 1 and C ≤ 1) = 1/2,
    P_B(S = 1 and C ≤ 1) = 0.

The outcome–cost relationship matters. These are stipulated probability distributions, not physical measurements.

## Encoding 1: a finite probabilistic automaton

For each implementation build a probabilistic automaton with initial state s₀, terminal states t₁₀, t₀₂, t₁₂ and t₀₀, and a single action `step`. The subscripts represent the values of (S,C). From s₀ there is exactly one `step` transition:

- In A, its target distribution assigns probability 1/2 each to t₁₀ and t₀₂.
- In B, its target distribution assigns probability 1/2 each to t₁₂ and t₀₀.

Each terminal state has a deterministic self-loop, and only t₁₀ carries the atomic proposition `good`, meaning success with cost at most 1. The event “eventually `good`” has probability 1/2 in A and 0 in B. There is no meaningful nondeterministic choice in this example. Definition 1 of Kwiatkowska et al. permits state labels and probabilistic transitions; the paper discusses probabilities of ω-regular properties and reachability in §3.

**What this proves:** This particular finite joint event can be represented as a reachability property once the relevant cost information is included in state. We calculated the probabilities directly, without running a model checker.

**What it does not prove:** This is not a derivation from the authors' assume–guarantee rules, and it does not show that any specified abstraction or arbitrary composition preserves the property. The terminal state records a stipulated cost outcome. It does not derive cost from a device or from the paper's transition rewards.

For a bounded multi-step model, one can in principle add a bounded cumulative-cost counter and success status to the state, provided transition costs and updates are specified. The resulting state space grows with the counter range. Continuous or unbounded costs, infinite horizons, nondeterministic choices and the relevant scheduler and composition assumptions need separate treatment; no general finite-state encoding for all of them follows from this example.

## Encoding 2: a co-design functionality

Use Censi's design-problem-with-implementation structure. Let implementations I = {A,B}. Set the functionality space F = {0,1/2}², ordered componentwise, and the resource space R = {0,1} ordered normally. Define

    exec(A) = (1/2, 1/2),  exec(B) = (1/2, 0),
    eval(A) = eval(B) = 1.

The first functionality coordinate is success probability; the second is the probability of success with cost at most 1. The resource value is expected cost, in the same abstract units. For a required functionality f ∈ F and expected-cost budget r ∈ R, implementation i is feasible when f ≤ exec(i) componentwise and eval(i) ≤ r.

With f = (1/2,1/2) and r = 1, A is feasible and B is not. The joint event can therefore be **recorded** as a functionality in this finite instance. This is a statement about an explicit modeling choice. It is not a theorem that scalar summaries compose safely or that physical costs are independently determined. In particular, adding the joint event to F assumes its probability is already known; it does not calculate that probability from physical components or establish its value after they interact.

The two finite posets here have bottom elements, and every directed subset has a greatest member, so they are complete partial orders in Censi's sense. This alone is not an audit of all assumptions for any proposed composite co-design problem or a proof of a new fixed-point result.

## What about cost-preserving bisimulation?

Turrini and Hermanns' Definition 4.1 assigns a nonnegative cost to each transition, while their weak-transition treatment uses expected costs (§4). Their cost-preserving relations and parallel-composition results have specific matching and compatibility conditions (§5). The equal expected total costs in the example **do not establish** that A and B are bisimilar under those definitions. Conversely, the fact that A and B differ on the joint event does not alone prove that the paper's relations fail to preserve it: the answer depends on exactly how the systems, costs and observables are encoded and which relation is used.

## Assessment and next question

The claim “existing frameworks cannot express a joint success–budget event” is false for this finite example: both encodings above express it. The remaining useful question is narrower: **what assumptions allow a joint property established for components or abstractions to remain valid under a specified interconnection, including its costs?** Existing cost-aware bisimulation and assume–guarantee work are direct precedents. Examine their exact relation, scheduler and composition assumptions on an explicit example before claiming any gap or new theorem.

## A concrete strong-bisimulation check

We can answer a narrower version of the Turrini–Hermanns question for one explicit encoding. For each system, use states `start`, `success-ready`, `failure-ready` and `done`. From `start`, a single internal transition τ of cost 0 reaches `success-ready` and `failure-ready` with probability 1/2 each. From `success-ready`, the only transition is a visible `success` action to `done`; its cost is 0 in A and 2 in B. From `failure-ready`, the only transition is a visible `failure` action to `done`; its cost is 2 in A and 0 in B. The `done` state has no outgoing transitions. Costs are nonnegative and assigned to transitions, as in [Turrini and Hermanns, Definition 4.1](https://lmcs.episciences.org/1050/pdf).

In this encoding, the start states are **not strongly probabilistically cost-preserving bisimilar** under their Definition 5.1. To see why, suppose a relation related the two start states. The only matching τ transitions both put half their mass on their respective success-ready and failure-ready states. Distribution matching by relation classes forces A's success-ready state to share a class with a B state receiving positive probability. It cannot share a class with B's failure-ready state, since their enabled visible actions differ; therefore it must share a class with B's success-ready state. But their only `success` transitions have different costs, 0 and 2, violating the required cost equality. Thus the assumed relation cannot exist.

This does not answer whether another encoding or a weaker relation identifies the two devices, nor whether the paper's weak relation preserves all joint budget properties. It does show why equal average total cost is not enough to infer the paper's **strong** cost-preserving relation: that relation examines transitions and how their target distributions are matched, not just one aggregate number.
