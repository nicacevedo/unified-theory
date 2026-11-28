# A finite model for representation and composition

**Status:** Working analysis, 28 November 2026. The definitions, example and elementary lemma below are for clarification and literature comparison. No novelty is claimed. The model is not a physical theory and does not demonstrate an engineering advantage.

## 1. A deliberately restricted model

Let X and Y be finite sets. A one-step component is a stochastic kernel P(y|x): for each input x, P(·|x) is a probability distribution over outputs. A physical interpretation, if any, requires separate justification of input preparation, output readout, environmental conditions and the mapping from physical behavior to this kernel.

A task consists of an input distribution μ on X and a loss function ℓ(x,z) ∈ [0,1]. A fixed context is a stochastic kernel K(z|y) with a finite output set Z. It can represent a specified readout or postprocessing step. The resulting expected loss is

    L(P,K) = Σₓ μ(x) Σᵧ P(y|x) Σ𝓏 K(z|y) ℓ(x,z).

All probabilities and kernels are mathematical assumptions. This context sees the entire output y; it does not interact repeatedly, feed back into P, modify its inputs, or access hidden device state. Costs are not yet represented by this expression.

This setup intentionally does not decide when a physical process constitutes computation. It begins only after an input–output description and task have been chosen; Horsman et al.'s representational account adds separate questions about their physical realization.

## 2. Why marginal descriptions can fail under composition

Let a component have no meaningful input and two binary output ports (Y₁,Y₂). Consider two joint distributions:

- A outputs (0,0) or (1,1), each with probability 1/2.
- B outputs each of (0,0), (0,1), (1,0), (1,1) with probability 1/4.

Each individual output port is a fair bit for both A and B. An abstraction that records only the two individual output distributions therefore treats them as equivalent. Yet a context reading both ports and outputting 1 exactly when the bits agree returns 1 with probability 1 for A and 1/2 for B. For the task “produce 1,” their error probabilities are 0 and 1/2.

**Conclusion:** Equality of each marginal output distribution is insufficient for substitution in contexts that can observe correlations. This is a mathematical counterexample to that specific implication; it is not a new discovery or a claim about particular physical devices. It also does not show that all abstractions must preserve every microscopic detail: the required detail depends on the allowed contexts and tasks.

## 3. A basic positive guarantee

For two kernels P and Q on the same X and Y, suppose for every x,

    TV(P(·|x), Q(·|x)) ≤ δ,

where TV(p,q) = (1/2) Σᵧ |p(y)-q(y)| and 0 ≤ δ ≤ 1. Then for every input distribution μ, every common fixed context K and every loss ℓ in [0,1],

    |L(P,K) - L(Q,K)| ≤ δ.

**Proof.** For fixed x define gₓ(y) = Σ𝓏 K(z|y)ℓ(x,z). Since K is a probability kernel and 0 ≤ ℓ ≤ 1, we have 0 ≤ gₓ(y) ≤ 1. The difference between its expectations under P(·|x) and Q(·|x) has absolute value at most their total-variation distance, hence at most δ. Averaging over μ and using the triangle inequality gives the result. ∎

Consequently, if Q has expected loss at most ε, P has expected loss at most ε + δ, capped at 1. The same conclusion holds with P and Q exchanged. This is a standard consequence of total variation and stochastic postprocessing, included as a baseline; it is not a research novelty claim.

**Limits:** The assumption concerns the *joint* output distribution, not individual marginals. The guarantee is for a common fixed one-step context and expected bounded loss. It does not establish a bound for arbitrary feedback, adaptive protocols, repeated uses, different interfaces, hidden shared randomness or physical measurements. Extending it requires specifying those features and checking established stochastic simulation and refinement results first.

## 4. Resource accounting is a separate obligation

Let c(P) and c(Q) be known nonnegative worst-case component costs in a common unit, and let d(P,K), d(Q,K) be corresponding worst-case interface costs under the specified implementations. If these upper bounds are additive for the modeled execution, then the bounds are c(P)+d(P,K) and c(Q)+d(Q,K). A lower c(P) alone does not imply a lower total bound. Worst-case bounds need not be attained; a claimed actual total or a feasible budget also requires an admissible implementation and appropriate bounds for all other included operations.

For example, if exact costs in a stipulated toy model are 1+3 for P and 2+0 for Q, a budget of 2 permits Q but not P. This repeats the interface example in the exported discussion with explicit assumptions. No inference about electricity, optics or real energy follows from those numbers.

A combined substitution guarantee would need both a behavioral statement such as §3 and a valid end-to-end cost comparison for the *same* protocol and system boundary. Expected-cost statements cannot automatically be combined with worst-case budget requirements; correlations between costs and outcomes may matter for other objectives.

## 5. Research implications

1. Specify what contexts can see before deciding what an abstraction may discard.
2. Joint distributions and shared state can matter even when local descriptions agree.
3. Behavioral approximation and resource feasibility are distinct guarantees; neither automatically implies the other.
4. Compare any stronger claim against established probabilistic simulation and compositional abstraction literature, including [Lavaei et al.](../01_Literature/Lavaei et al 2017.md), and against [Censi](../01_Literature/Censi%202016.md) for design-level resource relations.
5. Before claiming physical relevance, specify how observed physical systems, encoding and decoding, control, interface cost and uncertainty support the chosen mathematical model.

## 6. Worst-case interpretation of the one-step bound

Under the assumptions of §3, and allowing all input distributions, all finite-output stochastic postprocessing contexts including the identity on Y, and all losses taking values in [0,1], the earlier bound is tight:

    sup_{μ,K,ℓ} |L(P,K) − L(Q,K)| = max_{x∈X} TV(P(·|x), Q(·|x)).

The upper bound is the argument in §3 with δ equal to the right-hand side. For the reverse inequality, choose an input x* attaining the maximum and put all input probability on x*. Choose K to be the identity and choose loss ℓ(x,z) = 1 when P(z|x*) > Q(z|x*) and 0 otherwise. The difference of expected losses is then the sum of the positive differences P(z|x*) − Q(z|x*), which equals their total-variation distance. Thus equality holds.

This is a standard finite-probability observation, not a novel result. It relies on a maximization over every bounded loss and a context that can expose all outputs. For a restricted task or context family the supremum may be smaller; total variation need not equal its task-specific difference.
