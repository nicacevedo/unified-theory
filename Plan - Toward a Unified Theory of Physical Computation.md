# **Research plan: Toward a Unified Theory of Physical Computation**

The entire research program should be built around one fundamental objective:

**Understand what physical systems can compute, under which conditions, at what cost, and how they can be organized to achieve optimal computation for a given problem.**

I would develop the theory from first principles, introducing increasingly specialized concepts only when they become necessary. The objective is to build a coherent mathematical foundation rather than simply aggregate existing theories.

# **1. Foundational conceptual hierarchy**

The order in which we define concepts matters. Each level should build upon the preceding ones.

1

**Physical reality**

Matter, energy, physical laws and constraints.

2

**Physical systems**

States, boundaries, environments and interactions.

3

**Dynamics**

Evolution, causality, time, stochasticity and stability.

4

**Information and representation**

Encoding, distinguishability, observability and interpretation.

5

**Computation**

Realization of abstract or functional behavior through physical processes.

6

**Computational capabilities**

The behaviors a system can realize under admissible protocols.

7

**Resources and constraints**

The requirements and limitations of realizing those behaviors.

8

**Computational tasks**

Required behaviors, performance criteria and operating conditions.

9

**Composition and architecture**

Organization and interaction of computational systems.

10

**Learning and adaptation**

Acquisition and modification of computational capabilities.

11

**Optimality and decision-making**

Feasible trade-offs, Pareto frontiers and preferred designs.

This is a conceptual construction order, not a claim that these concepts are mathematically independent or strictly sequential.

# **2. The fundamental questions**

I would organize the research around seven questions.

|Domain|Fundamental question|
|---|---|
|**Existence**|What physical systems and processes are possible?|
|**Realization**|Under what conditions does a physical process constitute computation?|
|**Capability**|What computational behaviors can a system realize?|
|**Resources**|What does realizing those behaviors require?|
|**Suitability**|How do system properties relate to problem requirements?|
|**Composition**|How do interactions modify capabilities and resource requirements?|
|**Optimality**|Which realizable systems or architectures are preferable, and why?|

Learning, adaptation, uncertainty and environmental interaction should be incorporated across these questions rather than treated exclusively as separate computational paradigms.

# **3. Full research roadmap**

## **Phase I — Foundations and critical review**

**Objective:** Establish what is already known and whether a new theory is necessary.

|Step|Research activity|
|---|---|
|1.1|Collect existing definitions of computation, information, physical systems and computational resources.|
|1.2|Identify their mathematical foundations, assumptions and domains of applicability.|
|1.3|Compare frameworks for equivalence, complementarity and incompatibility.|
|1.4|Identify fundamental concepts shared across computational paradigms.|
|1.5|Establish precisely which theoretical relationships remain unresolved.|

Primary foundations: physical computation theory, Fluent Computing, computability, dynamical systems, information theory, thermodynamics, resource theories and mathematical co-design.

**Deliverable:** A critical integrative review, a conceptual ontology and a justified set of research gaps.

**Completion criterion:** We can explain exactly why existing frameworks are sufficient or insufficient for answering our central question.

## **Phase II — Fundamental mathematical framework**

**Objective:** Establish the smallest sufficiently expressive mathematical representation.

Define the following objects rigorously:

|Object|What must be defined|
|---|---|
|Physical system \(S\)|States, dynamics, boundaries and environment|
|Protocol \(\pi\)|Admissible interactions, control, encoding and decoding|
|Computational behavior \(f\)|Realizable functional or interactive behavior|
|Task \(\tau\)|Desired behavior, evaluation criteria and conditions|
|Resources \(\mathbf r\)|Physical, informational and computational requirements|
|Performance \(L\)|Degree to which the task is satisfied|

The central mathematical object would be a realizability relation:

\[ \boxed{\mathcal R(S,\tau,\mathbf b,\epsilon)} \]

Meaning:

> System \(S\) can realize task \(\tau\), through an admissible protocol, within resource budget \(\mathbf b\) and error tolerance \(\epsilon\).

This relationship would become the foundation for the subsequent theory.

**Deliverable:** Definitions, assumptions, mathematical notation and mappings to existing theories.

**Completion criterion:** Fundamentally different computational systems can be represented consistently without hiding computational costs in their encoders, decoders or external controllers.

## **Phase III — Computational characterization and comparison**

**Objective:** Understand why different physical systems possess different computational capabilities.

Develop mathematical relationships connecting:

\[ \text{Physical properties} \longrightarrow \text{Dynamics} \longrightarrow \text{Computational capabilities} \]

and:

\[ \text{Capabilities}+\text{Resources}+\text{Task} \longrightarrow \text{Achievable performance} \]

Investigate equivalence, dominance, expressivity, complexity, robustness, precision and resource–performance trade-offs.

**Deliverable:** Capability regions, comparison relations, theoretical bounds and explanatory results.

**Completion criterion:** The framework can explain why one system is preferable to another for a specified class of problems, rather than merely reporting that it is.

## **Phase IV — Composition and heterogeneous computation**

**Objective:** Understand how computational systems behave when combined.

Introduce mathematical descriptions of interfaces, connectivity, communication, physical coupling, synchronization, feedback and shared resources.

The central questions are whether:

- System-level capabilities can be derived from component-level capabilities.
    
- Component-level dominance is preserved under composition.
    
- Heterogeneous systems can outperform homogeneous alternatives.
    
- Interfaces and interactions impose fundamental limitations.
    

**Deliverable:** Composition rules, compatibility conditions, mathematical theorems and counterexamples.

**Completion criterion:** The framework can predict, under stated assumptions, how combining systems changes their computational behavior and resource requirements.

## **Phase V — Learning, adaptation and evolution**

**Objective:** Extend the framework from static computational systems to systems whose capabilities change over time.

Distinguish three forms of evolution:

**State evolution**

Computation and information processing.

**Parameter evolution**

Learning, plasticity and reconfiguration.

**Structural evolution**

Architecture, morphology and physical organization.

These distinctions are modeling choices; they need not be separable in every physical system.

Incorporate artificial learning, physical plasticity, chemical adaptation, biological self-maintenance and environmental interaction.

**Deliverable:** A generalized representation of adaptive computational systems and their lifecycle resource requirements.

**Completion criterion:** The framework distinguishes the cost of performing computation from the cost of acquiring, maintaining and modifying computational capabilities.

## **Phase VI — Unified computational optimization**

**Objective:** Integrate the preceding results into a constructive theory of computational design.

Given an admissible design space \(\mathcal Z\), define an objective vector:

\[ \mathbf J(z,\tau)= (L,E,T,M,C,\ldots) \]

representing task loss, energy, time, memory, cost and other relevant objectives.

Then characterize the achievable Pareto frontier:

\[ \boxed{ \mathcal P(\tau)= \operatorname{Min}_{\preceq} \{\mathbf J(z,\tau):z\in\mathcal Z_\tau\} } \]

The framework should support different perspectives:

|Perspective|Objective|
|---|---|
|Problem-oriented|Find the best systems for a problem.|
|Substrate-oriented|Find the problems best suited to a physical mechanism.|
|Architecture-oriented|Find the best organization of computational components.|
|Resource-oriented|Maximize achievable capabilities under resource constraints.|
|Learning-oriented|Find the most advantageous mechanisms for acquiring capabilities.|
|Decision-oriented|Select preferred solutions from feasible trade-offs.|

**Deliverable:** A unified design framework, Pareto frontiers, optimization methods and computational design-regime maps.

**Completion criterion:** The framework identifies preferred computational designs and explains the physical and computational reasons for their suitability.

## **Phase VII — Validation and generalization**

**Objective:** Establish the usefulness, consistency and limitations of the theory.

Start with mathematically tractable examples and progressively increase their complexity.

|Domain|Initial case study|
|---|---|
|Digital|Discrete logical and arithmetic computation|
|Analog|Continuous linear and nonlinear transformations|
|Photonic|Physical matrix transformations|
|Dynamical|Temporal prediction and reservoir computation|
|Neuromorphic|Event-driven information processing|
|Chemical|Reaction-network computation|
|Biological|Resource-constrained sensing and adaptation|
|Heterogeneous|Coupled systems with interface costs|
|Quantum|Subsequent extension to nonclassical computation|

For each case, investigate whether the theory recovers established results, produces useful predictions, reveals previously overlooked trade-offs or exposes its own limitations.

**Deliverable:** Analytical results, reproducible simulations, comparative studies and documented limitations.

# **4. The fundamental mathematical structure**

I would aim to construct the entire theory around a relatively small number of mathematical relationships.

From this structure, we should aim to derive:

|Theoretical result|Purpose|
|---|---|
|Realizability conditions|Determine what is possible.|
|Capability bounds|Determine what a system can achieve.|
|Resource bounds|Determine what computation requires.|
|Equivalence relations|Identify computationally comparable systems.|
|Dominance relations|Identify preferable or substitutable systems.|
|Composition laws|Determine the behavior of combined systems.|
|Optimality conditions|Determine the best achievable designs.|
|Impossibility results|Establish fundamental limitations.|

These results—not the generality of the notation—would constitute the substantive theory.

# **5. How to develop each individual concept**

To maintain rigor and consistency, I would use the same research methodology for every foundational concept.

1

**Literature**

Identify existing definitions and established results.

2

**Critical analysis**

Identify assumptions, contradictions and limitations.

3

**Abstraction**

Extract the essential common mathematical structure.

4

**Formalization**

Define objects, relations and admissible operations.

5

**Derivation**

Establish properties, propositions, bounds and theorems.

6

**Validation**

Recover known results and investigate counterexamples.

7

**Integration**

Connect the concept to the rest of the framework.

This should be an iterative process. Later results may expose deficiencies in earlier definitions and require their revision.

# **6. Proposed publication structure**

The research could eventually produce six connected contributions.

|Paper|Working title|
|---|---|
|I|**Foundations of Physical Computation: An Integrative Theoretical Review**|
|II|**A General Framework for Resource-Constrained Computational Realizability**|
|III|**Computational Capabilities and Task-Dependent Suitability of Physical Systems**|
|IV|**A Compositional Theory of Heterogeneous Physical Computation**|
|V|**Adaptive Physical Computation: Learning, Plasticity and Structural Evolution**|
|VI|**Pareto-Optimal Design of Physical Computational Systems**|

These are research modules, not a commitment to six separate publications. Their eventual organization should depend on the originality and strength of the results.

# **7. Where I would actually begin**

Given your theoretical focus and limited experimental resources, I would initially restrict the formal investigation to **classical, open, finite-state stochastic computational systems**.

This allows us to study representation, dynamics, noise, computation, resource consumption, interfaces and composition using tractable mathematics.

The first substantive theorem I would target is:

> Under what conditions does an abstract representation of a physical computational system preserve its computational capabilities and resource-based dominance when composed with other systems?

This is particularly valuable because it connects the foundational definition of computation to the eventual objective of architecture optimization.

It also creates opportunities for rigorous counterexamples: showing precisely when an apparently adequate abstraction fails because it omits physical interfaces, correlations, timing or shared resources.

I would then generalize to continuous, spatially distributed, chemical, biological, adaptive and eventually quantum systems.

# **8. Overall research vision**

# **01**

**Understand**

Establish the fundamental nature of physical computation.

# **02**

**Characterize**

Relate physical properties to computational capabilities.

# **03**

**Compare**

Establish meaningful performance and resource relationships.

# **04**

**Compose**

Understand how computational systems interact.

# **05**

**Optimize**

Derive task-dependent optimal computational designs.

# **06**

**Generalize**

Extend the theory across physical and computational paradigms.

The proposed hierarchy, initial scope and publication structure are methodological choices, not established scientific necessities. The literature review must precede any claim of novelty, and the framework must remain open to the possibility that existing theories can be integrated without introducing a fundamentally new one.

Ultimately, I would retain three guiding principles throughout the project:

**Maximum conceptual generality. Minimum necessary mathematical complexity. Maximum explanatory and predictive power.**

The ambition is not merely to unify the vocabulary of computation, but to develop a theory capable of explaining **why particular forms of computation are advantageous, what their fundamental limits are, and how better computational systems can be derived from that understanding.**