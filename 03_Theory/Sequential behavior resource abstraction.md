# A finite sequential abstraction bound

**Question:** When can a one-step joint behavior–resource approximation be used repeatedly with an adaptive context? The following restricted bound is a standard coupling argument; it is not a new stochastic-refinement theorem.

## Setting

Fix a finite horizon n. At each step t, an adaptive context chooses an input from a common kernel depending only on the complete observed history so far. The component returns a finite-valued pair (Y_t,C_t). The history includes previous inputs, outputs and resource values; this assumes the context can access cost, and a cost-blind context is a special case. The same context policy is used with both component models.

For every step t, common history h and chosen input x, assume the **actual conditional** joint kernels satisfy

    TV(P_t(·,· | h,x), Q_t(·,· | h,x)) ≤ δ_t,    0 ≤ δ_t ≤ 1.

The conditional kernels must describe the complete effect of hidden state and previous interactions at that history; an unconditional single-use comparison does not suffice. Any additional downstream randomness is governed by the same specified conditional kernel in both systems. Context costs and any resource conversions must be included in the observed history or in that common downstream kernel. No physical additivity assumption is needed for the event bound below, provided the event is a function of the complete transcript.

## Transcript guarantee

Under these assumptions the total-variation distance between the two n-step transcript distributions is at most

    1 − ∏_{t=1}^n (1−δ_t)  ≤  Σ_{t=1}^n δ_t.

To see this, couple the two runs. While their histories agree, draw the context's next input identically, and use a maximal coupling of their joint output–resource kernels. Conditional on the histories still agreeing, the new pair agrees with probability at least 1−δ_t. Thus the probability that the entire transcripts agree is at least the product. For any coupling, the difference in probabilities of a transcript event is at most the probability of disagreement. The same bound applies to every [0,1]-valued transcript loss and to events such as exceeding a stated cumulative budget.

The product bound can be attained: take one model that always emits 0 and the other that independently emits 1 with probability δ_t at step t, with zero costs. The event that at least one 1 occurs separates them by exactly 1−∏(1−δ_t). This verifies the worst-case bound, not the behavior of the RC or biochemical systems.

## Why the conditional assumption matters

Consider two binary-output devices used twice, each producing a fair bit at each time. A emits independent fair bits; B chooses one fair bit and emits it on both uses. Their one-time marginal output laws agree exactly, but the event Y₁ = Y₂ has probability 1/2 for A and 1 for B. After the first observation their conditional kernels differ, exposing the shared hidden state. Equal single-use marginals cannot justify setting δ_t = 0 for adaptive or repeated use.

This result retains joint cost–behavior dependence only if the conditional kernel includes the relevant cost and context interface. It gives a probability or bounded-loss guarantee, not a bound on unbounded expected energy, an infinite-horizon guarantee, or a guarantee across different physical interventions. Existing probabilistic simulation and cost-aware bisimulation work, including [Turrini and Hermanns (2014)](../01_Literature/Turrini%20and%20Hermanns%202014.md), provides much broader established precedents; no research gap is claimed.
