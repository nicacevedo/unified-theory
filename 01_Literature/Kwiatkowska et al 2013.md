# Kwiatkowska et al. (2013): compositional probabilistic verification

**Source:** Marta Kwiatkowska, Gethin Norman, David Parker and Hongyang Qu, “Compositional probabilistic verification through multi-objective model checking,” *Information and Computation* 232, 38–65 (2013). [DOI](https://doi.org/10.1016/j.ic.2013.10.001); [authors' manuscript](https://www.dcs.gla.ac.uk/~gethin/papers/ic-probag.pdf).

**Reading status:** Abstract, introduction and statements of Theorems 1–2 in the authors' manuscript; definitions and full proofs have not been independently audited.

The paper models probabilistic and nondeterministic systems with probabilistic automata augmented with cost or reward. It develops assume–guarantee proof rules for classes of probabilistic and quantitative properties, including expected total rewards or costs. Theorem 1 treats a stated class of safety properties with alphabet constraints; Theorem 2's more general quantitative rule uses a fairness condition. These premises matter: the statements are not unconditional guarantees for every composition or every resource objective.

**Relevance:** Prior work already combines probabilistic behavior, compositional reasoning and cost/reward specifications. A theoretical project can study these results without running model-checking software. Expected total cost is not automatically a worst-case cost, a tail bound, or a complete joint cost–output distribution. Whether a particular question lies outside these formalism's scope remains unverified.

## Important qualification from later work

[Mertens, Quatmann and Katoen (2026), Appendix E](https://arxiv.org/html/2603.29550), present a proposed counterexample to this paper's Lemma 1 and Theorem 1 as stated, based on infinite executions whose projection to a property's alphabet is finite. They propose a safety-language definition that includes finite as well as infinite words. We have examined their explanation and example but have not independently audited all definitions and proofs or determined whether further published corrections exist. Do not use the 2013 safety rule as an unqualified guarantee until this issue and applicable semantics are resolved. This qualification should not be taken to invalidate every result in the paper.
