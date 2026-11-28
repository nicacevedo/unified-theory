# Restricted work–accuracy comparison

This note compares the [ideal RC filter](Shared%20temporal%20estimation%20baseline.md) and the [driven molecular family](Molecular%20switch%20driven%20energy%20levels.md) under the same bounded telegraph input and current-input linear-estimation task. Their reported controller work has an explicit, incomplete boundary; this is an illustrative mathematical comparison, not a ranking of complete devices.

## Fix the admissible designs

For the electrical family, fix R, bath temperature T, input variance S and input correlation time τᵤ, while allowing C > 0 to vary. Assume ideal non-loading voltage access. For the molecular family, fix its kinetic and input parameters, bath temperature and energy-level protocol while allowing only integer N ≥ 1 to vary. Observe the instantaneous active fraction without cost. In both cases, exclude generation and maintenance of the external telegraph process, controller overhead, preparation and decoding. We compare mean delivered work rates, not peak power or total device energy.

The common input law and loss make the performance numbers comparable for the stated linear readouts. They do not make the two control interfaces physically identical or show that omitted costs are equal. The chemical family has discrete attainable work rates; the electrical family is continuous in this idealized design space.

## Electrical family under a work-rate budget

Write θ = RC and D = k_B T R. Under the assumptions above D is fixed as C varies. The mean source work rate is

    P_RC(θ) = Sθ/[R(τᵤ+θ)],    0 < P_RC < S/R.

It is strictly increasing in θ. For 0 < P_max < S/R, the budget P_RC ≤ P_max is equivalent to

    0 < θ ≤ θ_max = P_max R τᵤ/(S−P_max R).

For P_max ≥ S/R all finite θ > 0 are admissible. The unconstrained capacity has the unique maximum at θ* = τᵤ √[D/(Sτᵤ+D)]. Therefore the budget-optimal parameter is min(θ*,θ_max) when the bound is finite, and θ* otherwise. Equivalently, once P_max reaches P_RC(θ*), a larger allowed work rate does not improve the optimum within this family. At P_max = 0 there is no admissible positive C; θ = 0 is only a limiting idealization.

For the molecular family, the corresponding optimum over N is given in the driven-energy note: N = floor(P_max/c) if P_max ≥ c, and no design in that family is admissible otherwise. Its limiting accuracy as N grows need not equal the RC family's limiting or optimal accuracy.

## What this does and does not say

Each work–accuracy curve follows from different fixed design choices. Varying R instead of C in the RC circuit changes D; varying molecular rates instead of N changes response, sensitivity, noise and work together. Finite allowed component ranges, readout noise and other control mechanisms also change the feasible sets. A genuine physical comparison needs explicit costs and constraints for signal coupling, observation, control, initialization and any changes of design, as well as a justified common task and parameter ranges. These are not provided by the present model.
