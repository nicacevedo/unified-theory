# Turrini and Hermanns (2014): cost-preserving bisimulations

**Source:** Andrea Turrini and Holger Hermanns, “Cost Preserving Bisimulations for Probabilistic Automata,” *Logical Methods in Computer Science* 10(4:11), 2014. [Journal record and full text](https://lmcs.episciences.org/1050), [DOI](https://doi.org/10.2168/LMCS-10(4:11)2014).

**Reading status:** Abstract, introduction and concluding remarks. Definitions, precise composition assumptions and proofs require closer reading; this is not an independent proof audit.

The authors augment probabilistic automata with transition costs. They study cost-preserving and cost-bounding versions of probabilistic bisimulation and report compositionality results for parallel composition. In the introduction, they describe cost-preserving weak probabilistic bisimulation as a congruence and the minor-cost version as a precongruence under their definitions. They also discuss decision algorithms. Weak-transition cost uses an expected-cost interpretation; it should not be silently equated with a pathwise energy bound or the full distribution of resource use.

**Relevance:** This is a close and important precedent to behavioral abstraction with cost guarantees preserved by composition. It rules out claiming that the broad combination is new. It does not by itself determine whether a specific physical implementation, conversion cost, worst-case budget, uncertainty model or task is covered; those require checking the definitions and a concrete mapping.

**Next reading:** §§3–6 and the relevant appendix proofs. Record what costs mean, what schedulers and parallel composition permit, exact assumptions, and the direction and guarantees of minor-cost refinement.

## Focused check of the example

Definition 4.1 associates a nonnegative cost with each transition. Definition 5.1 requires related states to match each challenged transition with an appropriate combined transition, matching both the probability distribution over relation classes and its cost. Proposition 5.4 states parallel-composition preservation under compatibility and cost-combination conditions; those conditions cannot be dropped. The [worked encoding](../03_Theory/Joint%20success%20and%20budget%20encoding.md) shows that our two examples are not strongly cost-preserving bisimilar in one explicit model, despite equal expected total cost. This does not settle weak bisimilarity or arbitrary encodings.
