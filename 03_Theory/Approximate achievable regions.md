# Approximate achievable regions and budget slack

**Question:** When does an abstraction preserve a task–resource optimum? Even with close outcomes, exact hard-budget optima can change abruptly. The useful conclusion is a budget-slack guarantee under an explicit protocol correspondence.

## Assumptions

Consider two finite-horizon model families P and Q with admissible protocol sets Π_P and Π_Q. For each protocol, the resulting transcript has a task loss ℓ ∈ [0,1] and total resource C ∈ [0,B], where B > 0 is a common deterministic bound. The task, units, time horizon, observation rules and accounting boundary are shared. Protocol-dependent decoding and control costs must already be included in C. Let R_P(π) = (E_P[ℓ], E_P[C]) and likewise for Q.

Assume that for **every** protocol in either family there is an admissible matched protocol in the other family whose transcript distribution has total-variation distance at most ε, with 0 ≤ ε ≤ 1. The matching need not be unique or reversible as a function, but coverage in both directions is required for a two-sided comparison of the entire regions. A fixed common adaptive context satisfying the conditional assumptions of the [sequential note](Sequential%20behavior%20resource%20abstraction.md) provides one way to obtain such a bound for that particular protocol; it does not by itself establish coverage for all admissible protocols.

By the total-variation bound on bounded functions, every matched pair satisfies

    |E_P[ℓ] − E_Q[ℓ]| ≤ ε,
    |E_P[C] − E_Q[C]| ≤ Bε.

Thus each point in either achievable region lies within these coordinatewise tolerances of a point in the other region. This is a statement about **expected** costs and losses; chance constraints or worst-case budgets require their own transcript events or assumptions.

## What follows for an expected-cost budget

Define v_P(b) = inf{ E_P[ℓ] : π ∈ Π_P and E_P[C] ≤ b }, using +∞ if no protocol is feasible, and analogously v_Q. Then whenever the Q feasible set at b is nonempty,

    v_P(b+Bε) ≤ v_Q(b)+ε.

The reverse inequality with P and Q exchanged follows from coverage in the other direction. To prove the displayed statement, match each Q-feasible protocol to a P protocol: its cost is at most b+Bε and its loss at most ε larger. Taking an infimum proves the bound even if the optimal protocol is not attained. The comparison uses budget slack; it does not imply v_P(b) and v_Q(b) are close at the **same** budget.

## Why the slack matters

Fix b = 1 and 0 < η < 1. Each family has a fallback protocol with cost 0 and loss 1, and a perfect protocol with loss 0. In Q its cost is 1−η; in P its cost is 1+η. The corresponding resource values differ by only 2η, but v_Q(1) = 0 while v_P(1) = 1. The resource discrepancy can tend to zero while the same-budget optimum differs by 1. To obtain this example from the TV assumption above, the pointwise cost difference alone is **not** enough: deterministic unequal costs have TV distance 1 when cost is included exactly in the transcript. It instead illustrates the broader consequence of any coordinatewise approximation in expected loss and cost. A metric or coupling that regards nearby cost values as close may be appropriate for that formulation.

No physical conclusion follows from the toy costs. A precise design comparison must declare whether budgets constrain expected, worst-case or tail costs; whether exact feasibility or an allowed margin is required; and how a protocol correspondence handles interfaces and resources. [Censi's co-design framework](../01_Literature/Censi%202016.md) is a close established precedent for functionality–resource relations and interconnections. This bounded finite-horizon observation is not a claim of novelty or a replacement for its definitions.
