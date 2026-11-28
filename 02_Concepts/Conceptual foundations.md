# Conceptual foundations

**Status:** Working map, 28 November 2026. These concepts organize questions; they are not axioms, a universal definition of computation, or proof that each level can be derived from the preceding one. See the [glossary](Foundational%20glossary.md) for provisional descriptions.

## Questions and dependencies

1. **Physical mechanism and environment:** What system is under consideration, where is its boundary, and what interactions and conditions matter?
2. **Dynamical model:** Which variables and laws or stochastic rules describe its evolution? The model is an abstraction whose domain of validity needs justification.
3. **Representation and interface:** What can be prepared, controlled, observed and decoded? How are physical quantities related to abstract inputs and outputs? Representation is account-dependent; compare [Horsman et al.](../01_Literature/Horsman%20et%20al%202014.md) and the [mechanistic critique](../01_Literature/Mechanistic%20account%20and%20criticism.md).
4. **Capability:** Which behaviors can be achieved, with which protocols, readouts, accuracy and inputs? A measure such as [Dambre et al.'s capacity](../01_Literature/Dambre%20et%20al%202012.md) describes a particular restricted notion of capability, not all computation.
5. **Resources:** What time, energy, precision, control, preparation or other resources are required? Specify units, bounds and whether encoding, readout and interfaces are included.
6. **Task suitability:** Given a task, input conditions, loss, constraints and available protocols, how well can the system perform? A high aggregate capability need not imply low error on a specific task.
7. **Composition and design:** How do compatible systems and interfaces interact? What designs are feasible and Pareto-optimal within a stated design space? Component and system behavior need not coincide.

These questions interact rather than forming a mandatory one-way sequence: a task can determine which variables to model; available control and resources can change capability; composition changes boundaries and dynamics. Different physical models may support the same abstract behavior, and the same mechanism may support different representations.

## Assessment of existing concepts

- The glossary is a useful start, but most entries are deliberately project-level descriptions. “Information,” “capability,” and “physical computation” need source-specific definitions rather than a forced single meaning.
- The [finite stochastic model](../03_Theory/Finite%20model%20and%20limitations.md) starts with an abstract channel and task. It is useful for comparison, but it does not itself explain a physical mechanism or derive its energy requirements.
- The [co-design example](../03_Theory/Co-design%20worked%20example.md) models task success and cost as stipulated functionality and resource values; it does not infer them from physics.
- Dynamical capability, task suitability and physical costs require independent assumptions and should be connected explicitly, not treated as interchangeable.

## Immediate questions

How does a chosen physical model determine accessible state histories? Which tasks can a specified readout reconstruct? What changes with input distribution or noise? Which controls and physical resources are included? How do those answers change under interaction? These are questions for review and analysis, not established research gaps.
