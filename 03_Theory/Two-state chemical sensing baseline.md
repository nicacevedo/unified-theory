# A two-state chemical sensor for the shared task

**Question.** Can a chemical reaction model produce the same linear filter used in the [shared temporal estimation baseline](Shared%20temporal%20estimation%20baseline.md)? Yes, approximately near a stable operating point. The mapping makes assumptions and resource differences visible; it does not establish equal performance of real devices or a new result.

## Mechanism and task

Take N independent molecules, each switching between inactive A and active B. Their rates are

    A → B at rate α(t) = α₀ + g U(t) per inactive molecule,
    B → A at rate β per active molecule,

where α₀, β > 0 and g ≠ 0. The external input U has the centered stationary process and variance S specified in the shared baseline. Write p(t) for the fraction in state B. The decoder sees the current p(t), not the input history, and estimates the current U(t) with an optimal affine readout under normalized mean-square error.

The signal controls the activation rate as an ideal external intervention; its generation and coupling are outside this model's resource boundary. The molecules do not interact, and readout of p is ideal and noninvasive. This is a minimal two-state model, not the receptor plus push–pull network analyzed by Govern and ten Wolde.

## Linearized dynamics and noise

Set λ = α₀ + β, p₀ = α₀/λ and K = g(1−p₀)/λ. The deterministic mean-field drift is α(t)(1−p) − βp. For small perturbations around p₀, it becomes

    dp ≈ [−λ(p−p₀) + g(1−p₀)U] dt + √[2λp₀(1−p₀)/N] dW.

The noise coefficient follows by adding the two baseline jump variances: each changes p by ±1/N, and the baseline total jump rate is N[α₀(1−p₀)+βp₀] = 2Nλp₀(1−p₀). We freeze this coefficient at the operating point and neglect the product U(p−p₀). The Brownian approximation is taken independent of the input innovation at this order. It is an approximation to the jump process, not an exact finite-N equation.

With X = (p−p₀)/K, the equation has the shared form

    dX = (U−X) dt/τ + √(2D) dW/τ,
    τ = 1/λ,    D = p₀(1−p₀)/(N λ K²).

The equilibrium-noise contribution to Var(X) is D/τ = p₀(1−p₀)/(N K²), consistent with the binomial stationary variance of p for constant rates. Therefore the shared capacity formula applies to this *linearized Gaussian model*, with the same S and input correlation time, not automatically to the exact chemical network.

## Validity and physical boundary

The local expansion requires fluctuations small enough that discarded nonlinear and state-dependent noise terms are negligible, and a sufficiently large population for the diffusion approximation to be useful. A Gaussian U is unbounded, so α₀+gU is negative with nonzero probability for any nonzero g and S. Consequently the literal affine-rate jump process is not globally well-defined under that Gaussian input. Treat the equation above as a local formal approximation to a model with positive bounded rates, or replace the input law and redo the task calculation. Small probability of a negative rate does not make it exactly zero. The stationary long-time accuracy of this approximation and its error have not been proved here.

At the reference point the total expected number of switching events per unit time is 2Nλp₀(1−p₀). This is a reaction-activity count, not a work or heat formula. Two observed coarse-grained rates do not specify the chemical reservoirs, affinities, reaction channels, input-driving work, observation, preparation or reset. In particular this model does not establish fuel consumption per event or the chemical energy cost of sensing.

## Relation to existing work

[Elf and Ehrenberg (2003), theory of the linear noise approximation](https://pmc.ncbi.nlm.nih.gov/articles/PMC403767/), derive noise covariances from linearized reaction dynamics and propensities. [Malaguti and ten Wolde (2021), Results: model and sensing error](https://doi.org/10.7554/eLife.62574), treat a richer receptor–readout network and time-varying sensing; their assumptions and resource accounting should not be assigned to this two-state model. The mapping above is an elementary application of standard linear-noise methods, with no claim of novelty.
