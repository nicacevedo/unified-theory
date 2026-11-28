# Day 2: dynamics, capability and tasks

**Date:** 28 November 2026. **Status:** Focused conceptual review and initial source reading, not a complete literature survey or proof audit. This follows the proposed Day 2 tasks without treating the suggested time estimates or maturity scores as measurements.

## Main findings

- The [conceptual map](../02_Concepts/Conceptual%20foundations.md) separates physical mechanism, dynamics, representation, capability, resources, task evaluation and composition. The dependencies are iterative: task and resource constraints can influence modeling and design.
- [Dambre et al.](../01_Literature/Dambre%20et%20al%202012.md) quantify reconstruction of input-history functions using accessible system variables and linear readout. Their total-capacity bound and equality result have specific orthogonality, fading-memory and limiting assumptions. Their capacity is not a general measure of computational value or physical efficiency.
- The existing stochastic-channel example remains a useful baseline for representation and comparison, but it does not determine its own physical realization or costs.

## A hand-worked relationship: equal total, different task

Let inputs u_t be independent with mean 0 and variance 1. Suppose system A exposes x_t = u_t and system B exposes x_t = u_{t−1}. Each has one accessible scalar and uses a linear readout w x_t with no bias. Compare the two targets z₀ = u_t and z₁ = u_{t−1}. With population mean squared error, define capacity as 1 − min_w E[(w x_t − z)²]/E[z²].

For A, target z₀ is reconstructed with w = 1, so its capacity is 1; z₁ is independent of x_t, so the optimum is w = 0 and its capacity is 0. For B the values are reversed. Both sums over these two orthogonal targets are 1, but A is suited to the current-input task and B to the one-step-memory task.

This idealized example uses equal input variances and a specified input distribution; it is a standard projection calculation, not a new result or a comparison of physical devices. It explains why aggregate capability alone cannot determine suitability for a particular task. It does not imply that two arbitrary systems with equal total capacity are equally efficient or equally useful.

## Decisions and next steps

1. Keep two linked tracks: broad relationships between mechanisms, dynamics, tasks and resources; and restricted mathematical examples that test precise claims.
2. Read Hülser et al. on the relationship between individual capacities and task error, with attention to input distribution, derivation and limitations.
3. Study a tractable physical model and its encoding, dynamics and resource boundary using published sources. Treat any predictions as conditional on its assumptions; do not claim measured performance.
4. Review thermodynamic resource literature separately. Do not infer physical energy from a capacity number or treat information-processing capacity as Shannon capacity.
5. Retain the earlier composition work as one relevant component of the larger program. No novelty or universal theory claim follows from this day's examples.
