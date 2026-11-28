# Day 3: individual capabilities and task error

**Status:** Focused theoretical analysis, 28 November 2026. [Hülser et al.](../01_Literature/Hulser%20et%20al%202023.md) use task-weighted individual capacities to estimate normalized mean squared error; their estimate is approximate and depends on their modeling assumptions. No numerical experiment was run here.

## Why separate capacities can miss a mixed task

Let U and V be independent, zero-mean, unit-variance random variables. Two idealized systems each expose one scalar, with a linear readout and no bias:

    X₊ = (U + V)/√2,       X₋ = (U − V)/√2.

The available basis targets are U and V. For a target Z, define its population capacity as 1 minus the minimum expected squared error of a linear readout wX, divided by E[Z²].

For both systems, the capacity for U is 1/2 and the capacity for V is 1/2. For example, E[U X₊] = 1/√2 and E[X₊²] = 1, so the best coefficient is 1/√2 and the residual variance is 1/2. Changing the sign of the V correlation does not change its squared individual capacity.

Now use the mixed task Z = (U+V)/√2. For X₊, the readout w = 1 reconstructs Z exactly, so capacity is 1 and normalized error is 0. For X₋, E[ZX₋] = 0, so the optimal w is 0; capacity is 0 and normalized error is 1. Both systems have the same individual capacities, under the same input distribution and readout class, yet different mixed-task errors.

**Intuition:** Squared individual capacities discard the sign and cross-relationships between how different target functions project onto the readout. A mixed target can reinforce or cancel those projections. Thus matching the input distribution alone does not make a diagonal weighted sum of individual capacities an exact identity for every system and mixed task. This calculation is a standard linear-projection example; it does not refute the paper's explicitly approximate, assumption-dependent method, whose full supplementary derivation still needs review.

## Current assessment

The capability profile matters more than a single total, and even a list of individual capacities may be insufficient to determine every mixed-task performance without additional information. Record the task, input distribution, readout, normalization and approximation assumptions before comparing results. Neither capacity nor prediction error alone determines physical energy or other end-to-end costs.

## Next steps

1. Examine the supplementary derivation of Hülser et al. before specifying when its approximation is accurate.
2. Select a simple physical dynamical model with a justified input, readout and resource boundary. Work out an analytical capability–task relationship and label idealizations; do not infer measured efficiency.
3. Compare that physical case with the abstract examples and the existing stochastic composition work. Identify what each model includes and omits before claiming a new result.

## Follow-up: an explicit physical model

The [ideal RC example](../03_Theory/RC%20dynamics%20capability%20and%20cost.md) derives a sampled-state memory profile and a resistor-only expected dissipation from a specified circuit model. Its optimal time constant depends on the chosen memory task. The calculation deliberately excludes readout and other costs and assumes exact noiseless measurement; it is a conditional connection to physics, not evidence of real-system superiority.

## Follow-up: readout noise

The [noisy RC note](../03_Theory/RC%20readout%20noise%20and%20memory.md) adds independent fixed-variance measurement noise to the ideal circuit. In that specific model, the capacity for each delay is multiplied by the same noise factor, and the one-step optimum shifts to a smaller persistence parameter. Readout energy and the dependence of noise on physical design remain outside the model; the result is not a complete physical trade-off.

## Follow-up: physical noise model

The [thermal RC note](../03_Theory/RC%20thermal%20fluctuations.md) connects an ideal equilibrium noise scale to the one-sample memory task. It explicitly distinguishes time-correlated thermal fluctuations from independent measurement noise and distinguishes expected signed input-source work from total energy consumption. The model is conditional and excludes measurement overhead.

## Follow-up: restricted source-work budget

The [budgeted RC example](../03_Theory/RC%20source-work%20budget.md) analyzes a one-step memory task under an expected signed input-source work bound. It gives an explicit conditional accuracy expression and a unique optimal persistence parameter within its ideal design space. This is a mathematical example, not a universal thermodynamic limit or complete energy budget.
