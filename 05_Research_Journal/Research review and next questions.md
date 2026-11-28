# Research review: foundations, precedent and next questions

**Date:** 28 November 2026. **Status:** Focused exploratory review, not a systematic survey. Sources are linked in the individual literature records. The review relies on selected sections, not an independent verification of every proof, and does not establish a novel gap.

## 1. What we can say so far

The research vision addresses a real conceptual and engineering question: how to relate models of physical processes to task behavior, resource requirements and composition. But several central pieces already have deep precedents:

- [Horsman et al.](../01_Literature/Horsman%20et%20al%202014.md) connect physical evolution and abstract computation through representation and tested theories, including a discussion of composition (§§7–10).
- [Jaeger et al.](../01_Literature/Jaeger%20et%20al%202023.md) propose fluent computing to model physical dynamics across levels. Their extended version explicitly identifies unfinished details, including synchronization between levels (§7.3); this is a source-specific observation, not proof that nobody has resolved it later.
- [Censi](../01_Literature/Censi%202016.md) formalizes functionality, implementations, resources and interconnections; §VII, Theorem 1 states closure of monotone co-design problems under interconnection. Co-design edges encode design constraints, not automatically signal-flow or physical dynamical coupling (§III-3).
- [Lavaei et al.](../01_Literature/Lavaei%20et%20al%202017.md) study compositional stochastic abstractions with probabilistic guarantees under specified conditions. Existing results already address much of the proposed abstraction-and-composition theme.
- [Dehghani and Caterina](../01_Literature/Dehghani%20and%20Caterina%202024.md) explicitly discuss physical-computation representation and compositionality in a categorical setting.
- [Miłkowski](../01_Literature/Mechanistic%20account%20and%20criticism.md) argues for a mechanistic perspective and criticizes the ability of mapping-based approaches to exclude trivial descriptions. His criticism and Horsman et al.'s account need to be weighed together, not resolved by citation alone.

**Assessment:** “Unifying physics, computation, composition and resources” is a motivation, not yet a research contribution. A useful contribution would identify a specific question, establish what the closest work already proves, and show a precise extension, limitation, counterexample or relationship that matters. A negative finding—that the proposed result is already known—would still improve the project.

## 2. Points of agreement and tension

**Representation:** Horsman et al. explicitly connect physical and abstract descriptions. Fluent computing uses formal observers and relationships across model levels. These terms serve different roles; do not equate Jaeger's modeled observer with Horsman's computational entity without a careful argument.

**Composition:** Component descriptions must account for properties visible to a context. The [two-port example](../03_Theory/Finite%20model%20and%20limitations.md) shows that equal marginal statistics need not preserve joint behavior. This is a basic illustration of why a compositional abstraction must specify what is observed, not an original theorem.

**Cost:** Censi's framework explicitly models resource constraints. A behavioral simulation guarantee and a resource guarantee need not coincide: the specific implementation, interfaces, accounting boundary and budget notion have to be matched. This suggests a possible comparison problem, but does not establish that existing theories cannot solve it.

**Abstraction:** Formal preservation is conditional on an abstraction relation and model assumptions. It does not prove that a particular physical device satisfies the model; the connection between mathematics and measurement remains a separate evidential task.

**Physical computation:** Representation-based and mechanistic accounts disagree on what makes a system computational. The project can initially formulate conditional mathematical results without settling that philosophical dispute, but should state which interpretation is used when drawing physical conclusions.

## 3. Theory-only result and what it actually shows

The [finite model note](../03_Theory/Finite%20model%20and%20limitations.md) defines a one-step stochastic component, a fixed downstream context and bounded task loss. It gives a hand-worked correlation counterexample and proves an elementary total-variation bound for fixed postprocessing. The bound is a known mathematical fact, not a new scientific result. It clarifies a possible bridge between abstraction error and task performance under explicit restrictions.

The note does **not** cover dynamic feedback, learning, arbitrary task classes, physical validation or general optimality. Cost accounting is separate; the note explicitly states what would be needed to connect it to a behavior guarantee.

## 4. Priority questions

1. **Exact prior-art comparison:** In the stochastic simulation literature, which interface, coupling, horizon and policy assumptions guarantee behavioral preservation? How does each guarantee compare with the simple finite example?
2. **Joint behavior and cost:** Can a single representation preserve the joint distribution of task-relevant behavior and resource use under a restricted context class? What do existing probabilistic refinement and resource-aware verification results already establish? This is an exploratory question, not a conjecture of novelty.
3. **Abstraction and design:** Can the behavior-preservation assumptions required for a stochastic abstraction be expressed as functionality and resource constraints in Censi's formalism without losing what matters to the stated task? Work through one small example before proposing a general result.
4. **Physical interpretation:** Which conditions make the mathematical inputs, outputs, correlations, cost labels and admissible contexts justified descriptions of a physical setup? Identify what evidence would be needed, without undertaking physical testing.
5. **Foundational plurality:** Which parts of the mathematical model remain valid under both representational and mechanistic accounts, and which depend on one account? Avoid declaring either account universally correct.

## 5. Work sequence and decision gates

1. Read the definitions and assumptions in Lavaei et al. §§II–IV and trace their cited proof. Write a side-by-side mapping of model, interfaces, error notion, context and conclusion; stop using the paper as a precedent where the hypotheses are unclear.
2. Read Censi §§III–V and VII–VIII with particular attention to functionality ordering, interconnection, monotonicity and the scope of the fixed-point result. Translate one finite task–resource example into the paper's notation, or document why translation fails.
3. Compare these two constructions with the finite model. If the proposed claim is already a consequence of known results, document the derivation rather than repackaging it as a theorem.
4. Investigate the joint behavior-and-cost question in resource-aware probabilistic verification and statistical decision theory. Search primary sources systematically before choosing a claim.
5. Proceed to a candidate proposition only if it is mathematically precise, plausibly useful and meaningfully distinguished from existing work. Otherwise revise the question. An integrative review is a valid direction if a new theorem is not justified.

## 6. Evidence and limitations

This review is selective and version-sensitive. A search across arXiv and publisher pages identified the cited primary sources; it is not a complete systematic review, and no exhaustive citation chaining or independent proof audit has been performed. The 2017 Lavaei note refers to arXiv v1; the Censi note refers to v7. Later work may change the assessment. No numerical or empirical validation was undertaken, and no performance or novelty claim is supported at this stage.
