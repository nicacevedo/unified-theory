# Wolpert et al. (2024): thermodynamic costs of computation

**Source:** David H. Wolpert and collaborators, “Is stochastic thermodynamics the key to understanding the energy costs of computation?”, *Proceedings of the National Academy of Sciences* 121(45), e2321112121 (2024). [DOI](https://doi.org/10.1073/pnas.2321112121); [open full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC11551414/); [article PDF](https://csh.ac.at/wp-content/uploads/2024/11/wolpert-et-al-2024-is-stochastic-thermodynamics-the-key-to-understanding-the-energy-costs-of-computation.pdf).

**Reading status:** Introduction and §§1–2 examined selectively. This is a research perspective synthesizing prior results; underlying theorems and technical hypotheses have not been independently audited. The article explicitly does not focus on analog signal-processing systems (§1 footnote), so applying it to the RC example requires additional work.

## Main argument

The authors propose relating the thermodynamic costs of a computational process to its physical constraints and other computational resources. They argue that an entropy-change bound alone often fails to explain the actual cost of a constrained physical implementation. Their examples include finite-time operation, restrictions on physical dynamics, modularity and dependence on input distributions (Introduction and §1.2).

A thermodynamic analysis distinguishes a chosen system's energy change, work, heat exchanged with its environment and entropy production. These quantities depend on the modeled physical process and boundary. A workload distribution and a protocol are relevant, not merely the abstract input–output function.

## What the paper does and does not establish for this project

- The paper is strong prior evidence for studying task, resource and physical-process relationships. It does not itself establish that our proposed broad synthesis is novel.
- Logical reversibility and thermodynamic reversibility refer to different properties (§2.1). Neither can be inferred merely by counting abstract operations.
- The authors discuss mismatch cost, speed limits and other contributions under particular assumptions (§1.2). Applying a particular bound requires its hypotheses; a difference in input distributions alone does not justify asserting a strictly positive mismatch cost in every model.
- The ideal RC note's expected signed source work is not automatically entropy production, heat, a Landauer cost or total system energy. Comparing these quantities requires a stochastic thermodynamic model, sign convention, system and bath boundaries, and initial and final distributions.

## Next reading

Read the original results behind mismatch cost and finite-time bounds, including their hypotheses and examples, before applying them. Separately examine stochastic thermodynamics of driven linear RC systems and measurement; do not assume an equilibrium variance gives a complete nonequilibrium energy budget. No reproduction of the cited numerical or experimental work is required for this theoretical project.
