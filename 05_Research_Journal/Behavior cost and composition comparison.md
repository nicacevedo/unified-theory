# Comparing behavior, cost and composition

**Status:** Targeted source comparison, 28 November 2026. This is not a systematic review or a proof audit. Primary sources and reading depth are in the linked notes.

## What the prior work already does

- [Lavaei et al.](../01_Literature/Lavaei%20et%20al%202017.md) compare abstract and concrete stochastic control systems. Their simulation functions and small-gain assumptions support output-trajectory guarantees and composition under specified interfaces.
- [Turrini and Hermanns](../01_Literature/Turrini%20and%20Hermanns%202014.md) explicitly combine probabilistic automata, cost-preserving or cost-bounding behavioral relations, and parallel-composition properties.
- [Kwiatkowska et al.](../01_Literature/Kwiatkowska%20et%20al%202013.md) use assume–guarantee reasoning for probabilistic automata, including expected cost or reward properties under their proof rules' assumptions.
- [Censi](../01_Literature/Censi%202016.md) studies functionality, implementation and resources as interconnected design constraints. Its interconnections are not automatically dynamical signal-flow connections.

Therefore, **a theory combining probabilistic behavior, resources and compositional guarantees is not by itself a new idea.** These sources do not all use the same notion of behavior, cost, interface or composition. It is not yet established whether a particular physical-computing question falls outside their reach.

## A small example: the joint distribution matters

Imagine a device with success indicator S and cost C. Both designs below have probability of success 1/2 and expected cost 1:

- A: (S,C) is (1,0) with probability 1/2 and (0,2) with probability 1/2.
- B: (S,C) is (1,2) with probability 1/2 and (0,0) with probability 1/2.

Their separate success and cost distributions are also identical. Yet, under the requirement “succeed with cost at most 1,” A succeeds with probability 1/2 and B with probability 0. Thus even knowing both marginal distributions can be insufficient for a joint task–budget requirement. This elementary example is illustrative, not a claim of novelty or a physical measurement. Both systems satisfy an expected-cost budget of 1; neither has worst-case cost at most 1.

This example does **not** imply that the cited papers cannot express or handle joint requirements. The question to investigate is which specification, state augmentation or reward construction each supports, and under which assumptions.

## Implications for the research direction

1. Replace a vague goal of “adding cost to probabilistic composition” with a concrete task and an exact distinction from the works above.
2. Decide whether the intended guarantee concerns expected cost, worst-case cost, a probability of exceeding a budget, or the joint event of satisfying task and budget. These are different statements.
3. Fix the modeled system boundary, observation and controller access, nondeterminism, shared randomness and context class. Results cannot be compared by their names alone.
4. Treat an energy or time label as a modeling assumption until its physical meaning and accounting are justified. A formal bound alone does not verify a real device.
5. Check whether the proposed finite example can be encoded in the existing models before proposing a new result. A successful encoding may make an integrative clarification more useful than a new theorem.

## Next questions

- In Turrini and Hermanns, do their precise equivalences preserve the joint success–budget event above, and for which scheduler and composition assumptions? Do not infer this from matching expected costs alone.
- In Kwiatkowska et al., can the joint event be expressed as a probabilistic property after explicitly incorporating accumulated cost into the state, and what restrictions would apply? Verify the formal definitions before answering.
- How does a task probability or a richer joint specification map to Censi's ordered functionality space? Does the relevant order satisfy the assumptions for the desired operations?
- If existing formalisms express the example, what specific cross-framework comparison or physical modeling condition would remain informative?

## Follow-up: expressibility checked

The [joint-event encoding](../03_Theory/Joint%20success%20and%20budget%20encoding.md) represents the finite example as both a probabilistic-automaton reachability property and a co-design functionality. Therefore it is incorrect to suggest that those formalisms cannot express this example. Preservation under a specific abstraction or interconnection is a separate question; no such guarantee is established by the encodings alone.

## Follow-up: preservation and uncertainty

The [worked encoding](../03_Theory/Joint%20success%20and%20budget%20encoding.md) now checks a concrete cost-probabilistic-automaton representation. Its two initial states are not strongly cost-preserving bisimilar: their visible success transitions have different costs. This supports the narrower conclusion that matching expected total cost does not establish that strong relation. Weak bisimilarity and general joint-event preservation remain open.

[Mertens et al. (2026)](../01_Literature/Mertens%20et%20al%202026.md) is a further direct precedent for compositional verification with uncertain transition probabilities and expected rewards. Its exact assumptions, counterexamples and relationship to the 2013 rules need review before using uncertainty as a proposed research distinction.

## Qualification: trace semantics in the 2013 account

[Mertens et al. (2026), Appendix E](../01_Literature/Mertens%20et%20al%202026.md), identify what they argue is a counterexample to a safety lemma and rule in Kwiatkowska et al. (2013), involving an infinite run whose observed projection is finite. A [small illustration](../03_Theory/Finite%20observation%20and%20safety.md) explains the issue without claiming to reproduce their full proof. Do not apply the 2013 safety rule as an unqualified result; establish the semantics and inspect the later paper's argument and any corrections first.
