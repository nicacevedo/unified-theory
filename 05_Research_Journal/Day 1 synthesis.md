# Day 1: theoretical synthesis

**Date:** 28 November 2026. **Status:** Initial reading and synthesis, subject to correction on deeper study. Sources: [Horsman et al. (2014)](../01_Literature/Horsman%20et%20al%202014.md); [Jaeger et al. (2023)](../01_Literature/Jaeger%20et%20al%202023.md).

Horsman et al. ask when a physical process counts as performing a given abstract computation. In their account, a physical device's evolution is useful for computation when it participates in an appropriately represented and tested compute cycle: an abstract problem is encoded, physical evolution occurs, and a result is decoded. They require a computational entity responsible for representation, but do not require it to be human or conscious (§§7 and 9). Their framework also shows how simulation uses a computation to investigate a model of another physical system (§10). This is a substantive account, not an uncontested answer to every possible definition of computation.

Jaeger et al. ask how to build a formal theory that can guide the design of systems exploiting diverse physical dynamics. Their perspective contrasts symbolic, stepwise processing with continuing, coupled signal processing, while acknowledging intermediate cases. They use hierarchical models connecting tasks to machine interfaces and propose fluent computing as a bottom-up direction (Abstract; “Aligning and contrasting algorithmic and cybernetic computing”). Their focus is not identical to Horsman et al.'s criterion for an individual physical computation.

Both papers connect physical behavior to abstract descriptions and recognize that modeling choices matter. Their emphases differ: the first examines representation and the conditions for computing; the second emphasizes temporal dynamics, abstraction levels and engineering guidance. It would be premature to assume that either framework subsumes the other without comparing their formal details.

For this project, the immediate challenge is to make task, context, error and resource accounting precise while respecting these different accounts. Neither paper alone establishes whether the desired combination of resource-aware comparison and compositional guarantees is new or absent from existing literature. A finite-state model may be a useful starting point, but it omits the continuous-time structure emphasized by Jaeger et al.; any later extension needs explicit justification.

## Decisions and next steps

1. Keep the research statement provisional and theory-only. Do not claim a general definition or a novel gap.
2. Revisit Horsman et al. §§7–10, especially representation, computational entities and composition; work through the diagrams and examples.
3. Read the fluent-computing formalization and its extended preprint; record exact definitions, assumptions and claims.
4. Read a relevant source on compositional refinement or co-design before proposing a substitution theorem. Compare its definitions and guarantees with the intended research question.
5. After that review, specify a small finite model and seek a counterexample to a clearly stated replacement claim. Separate mathematical cost labels from empirically justified physical quantities.

## Further precedent checked

A preliminary review of [Censi's co-design paper](../01_Literature/Censi%202016.md) shows that functionality–resource relations, composition and Pareto-oriented design are already formalized in a substantial framework. The relationship of our proposed question to that framework is unresolved. The next step is to compare exact assumptions and results, not to assert that their combination is novel.
