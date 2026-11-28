# Mertens, Quatmann and Katoen (2026): compositional reasoning under uncertainty

**Source:** Hannah Mertens, Tim Quatmann and Joost-Pieter Katoen, [arXiv:2603.29550v1](https://arxiv.org/abs/2603.29550), 31 March 2026; [full text](https://arxiv.org/html/2603.29550). The authors identify this preprint as an extended version of work presented at CONCUR 2025. This note refers to the preprint version.

**Reading status:** Abstract and introduction; formal results and appendix have not been independently checked.

The authors study assume–guarantee verification for probabilistic automata with uncertain transition probabilities. Their abstract describes parametric and robust models, probabilistic reachability and expected-reward objectives, and simulation-based rules. It reports limitations for direct application under certain uncertainty models, including non-convex uncertainty and memoryless nature. Those are claims about their stated settings and definitions, not a general impossibility of all compositional verification.

This is a relevant recent precedent when interpreting uncertain physical parameters. A shared parameter may affect several transitions simultaneously; independent uncertainty intervals can lose such dependencies. Whether a proposed physical model can legitimately be represented by the paper's parameterization and semantics requires a concrete mapping.

The preprint includes an appendix titled “Differences to Kwiatkowska et al. (2013)—Explained.” Its contents and implications for our earlier note remain to be examined; the heading alone does not justify a correction or criticism of the 2013 paper.

## Focused reading: Appendix E and the 2013 safety rule

Appendix E of this preprint explicitly argues that the definitions in Kwiatkowska et al. (2013) create a problem for their Lemma 1 and Theorem 1. The issue is that an infinite execution can have only finitely many actions in the alphabet used to define a safety property. Its projected trace can then be a finite, non-bad prefix, even though the original safety language contains only infinite words. The preprint supplies a proposed counterexample and states that the issue propagates through the lemma to the safety rule. This is **the later authors' technical criticism**, not a conclusion independently verified here or a claim about all results in the 2013 paper.

The preprint addresses this distinction using a safety-language definition containing finite and infinite words. Under its stated semantics, a finite projection is not automatically rejected merely because it is finite. The authors claim this avoids the illustrated issue. Check the full formal definitions and proof conditions in §§2–5 and Appendix E before relying on a particular corrected rule.

**Why this matters here:** Stating a composition guarantee requires specifying what a context observes, whether projected traces can stop, and whether fairness is assumed. These are not only terminology choices: different semantics can change a property’s truth.
