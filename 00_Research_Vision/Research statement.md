# Research statement

*Living document · Initial version: 28 November 2026 · All formulations are provisional.*

## Working title

**Toward a Unified Theory of Physical Computation**

The title describes a long-term ambition, not an established theory or a claim of originality.

## Motivation

Physical computing systems connect physical processes with computational tasks, but their capabilities and costs depend on how they are represented, controlled and connected. Existing research examines these questions from different perspectives. We want to understand how those perspectives relate and whether they can support more precise comparisons across systems.

The extent to which existing theories already answer these questions remains to be established through literature review.

## Major goal

Develop a theoretical understanding of how physical systems realize computational behavior and how their capabilities and resource requirements can be characterized, compared and composed for specified tasks. A longer-term goal is to understand task-dependent design trade-offs and optimality within explicitly defined design spaces.

## Research questions

**Guiding question:** What makes a physical system computationally suitable for a given task under specified conditions and resource constraints, and why?

**Foundational question:** Under what assumptions can a physical process be said to realize an abstract computation?

**Candidate initial question:** Under what conditions can one modeled component replace another in a specified class of contexts while preserving task performance and resource guarantees?

The initial question is a possible tractable entry point, not a commitment to a result. The literature review may suggest a different or narrower question.

## Methodology

Use an integrative theoretical review, explicit mathematical definitions, analytical derivation, proofs and counterexamples. Compare proposed claims with existing results and state assumptions and limitations. Use hand-worked examples to clarify or challenge definitions. Numerical simulation, hardware construction and new physical measurements are not required for the current research scope.

A proof establishes a conclusion within its model and assumptions. Claims about real systems require a justified connection to physical evidence; theoretical analysis alone does not establish an empirical performance advantage.

## Initial scope

Begin with classical, open, finite-state stochastic input–output systems under explicitly specified interfaces, protocols, tasks, error criteria and resource accounting. This is a mathematical starting point, not a claim that all physical computation fits this model. Do not commit to a particular physical substrate.

Continuous, spatial, adaptive, biological, chemical and quantum systems remain possible later extensions. Their inclusion requires additional definitions and justification.

## Working commitments

- Distinguish physical processes, their abstract representations, and the tasks used to evaluate them.
- State system boundaries and account for encoding, control, communication and readout where relevant.
- Compare systems only under stated tasks, conditions, error criteria and resource budgets.
- Treat capability, dominance and optimality as relative to the chosen model, contexts and design space.
- Distinguish established results, interpretations, conjectures and illustrative examples; verify novelty before claiming it.
- Revise definitions and scope when literature or counterexamples require it.

## Immediate next steps (updated 29 November 2026)

The initial literature and finite stochastic investigations are complete enough to support a restricted formal core: [unified computational theory](../03_Theory/Unified%20computational%20theory.md), [Track I audit](../03_Theory/Track%20I%20frontier%20audit.md), and [task structure and physical interaction](../03_Theory/Task%20structure%20and%20physical%20interaction.md). The central research objective is unchanged. Audit the new theorems, evaluate prior art, develop multi-task resource regions and account explicitly for physical input interactions, control, readout and reuse. Use the existing exact results as benchmarks, not as claims of universal physical optimality. See the [research priorities](../05_Research_Journal/Research%20priorities.md) for current work packages.
