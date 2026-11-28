# One-step abstraction of behavior and resource use

**Question:** What must a one-step abstraction preserve to support both task and resource comparisons after a specified interconnection? This finite example extends the [existing channel baseline](Finite%20model%20and%20limitations.md) with a joint resource outcome. It is standard probability, not a new compositional theorem.

## Model and sufficient condition

Let X, Y and C be finite. For input x, a component produces observation y ∈ Y and a nonnegative resource outcome c ∈ C according to a **joint** kernel P(y,c | x). Another model uses Q on the same spaces. A common downstream context is a kernel K(z,d | y,c), with d ≥ 0 a downstream resource outcome; any access to c is an idealized interface assumption. Contexts that cannot see c are a restricted special case. Assume the context is conditionally independent of the component's unrecorded state given (y,c), and that its resource adds to the component resource: total cost is c+d. These are mathematical assumptions, not consequences of equal marginal statistics.

If P = Q for every x, then for any input distribution and any common K, the joint law of (input, y, c, z, d) is the same. Consequently every event and every integrable loss or resource functional of these variables has the same distribution and expectation under both models. This includes success and a total-budget event, or their intersection. The conclusion follows by multiplying the common kernels and summing; no special physical implementation is implied.

If instead maxₓ TV(P(·,·|x), Q(·,·|x)) ≤ δ, then for every common K and event E on the listed variables,

    |Pr_P(E) − Pr_Q(E)| ≤ δ.

For each x, the probability of E conditional on (y,c) is a function in [0,1]; the total-variation expectation bound and averaging over x give the result. The same bound applies to the difference in any [0,1]-valued expected loss, even when it depends jointly on output and resource. If 0 ≤ c ≤ C_max, component mean costs differ by at most C_max δ. A bounded total cost has an analogous bound using its own specified maximum.

Thus a probabilistic constraint Pr_Q(E) ≥ 1−ε transfers as Pr_P(E) ≥ 1−ε−δ, clipped at zero. This says nothing about whether a hard budget holds on every trajectory. Nor does it automatically preserve an entire achievable region: that additionally requires a matching admissible protocol in the other model, the same boundary and a cost-valid correspondence for each point.

## Why the joint resource law matters

For no input, let Y ∈ {success, failure} and C ∈ {0,2}. System A assigns probability 1/2 each to (success,0) and (failure,2); B assigns 1/2 each to (success,2) and (failure,0). Both have the same output law, cost law and mean cost, but the probability of success with cost at most 1 is 1/2 in A and 0 in B. Their joint kernels differ. This is the same counterexample analyzed and encoded in [joint success and budget](Joint%20success%20and%20budget%20encoding.md), not a claim that existing frameworks cannot represent the event.

An unbounded resource also defeats a mean-cost guarantee based solely on small TV: compare a model with cost always zero to one with cost H/δ with probability δ and zero otherwise. Their TV distance is δ, but their mean costs differ by H. Therefore an expected-cost bound needs a boundedness, tail or moment assumption in addition to probability closeness.

The joint law matters even when the context sees only the output. Let Y be a fair bit. In A set c = Y; in B set c = 1−Y. Both have the same output and component-cost marginals and mean component cost 1/2. If the common downstream context incurs d = 1−Y, total cost is always 1 for A, but is 0 or 2 with equal probability for B. Thus Pr(c+d ≤ 1) is 1 for A and 1/2 for B, even though both mean total costs are 1. This is a standard finite counterexample to preservation of a budget-tail constraint, not a novelty claim.

## Prior work and limits

[Turrini and Hermanns (2014)](../01_Literature/Turrini%20and%20Hermanns%202014.md) already study probabilistic cost-preserving and cost-bounding bisimulations with specified composition rules. [Censi (2016)](../01_Literature/Censi%202016.md) develops compositional functionality–resource design relations. The present one-step consequence does not replace their definitions or show a gap. It does not cover feedback, repeated use, shared randomness with the context, state-dependent interference, nonadditive work or arbitrary physical coupling; those require an expanded interface and an independently justified composition law.
