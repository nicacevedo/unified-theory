# A shared temporal estimation baseline

**Question:** Which comparison can be made across an electrical circuit and a chemical sensor without assuming that their physical costs are equivalent? This note defines one abstract task and solves a simple model. It is a proposed comparison baseline, not yet a derivation of either complete physical device.

## Common task and model

Let U(t) be a centered stationary Ornstein–Uhlenbeck input with variance S > 0 and correlation time τᵤ > 0:

    Cov(U(t),U(t−s)) = S exp(−|s|/τᵤ).

At time t, estimate the *current* U(t) using only the current scalar observation X(t), with a population-optimal linear readout. Define normalized mean-square error as E[(U−Û)²]/S and capacity as one minus that error. Both candidate devices must face the same input law, target, observation time and loss. Input history and other observations are unavailable to the decoder unless explicitly included in a different comparison.

Consider the idealized stationary filter

    dX = (U−X) dt/τ + √(2D) dW/τ,

where τ > 0, D ≥ 0, and W is independent of the input's driving noise. Here U and X share units and D has units of U² × time. The additive white-noise input and its independence are assumptions; they are not automatic properties of real circuits or chemical networks. A nonzero input mean can be subtracted or restored by an intercept.

## Result

Put A = S τᵤ/(τᵤ+τ). Stationary covariance equations give

    Cov(X,U) = A,
    Var(X) = A + D/τ,
    capacity = A² / [S(A + D/τ)].

To check the first identity, stationarity gives 0 = −Cov(X,U)/τᵤ + (S−Cov(X,U))/τ. For the second, apply the variance equation 0 = 2(Cov(X,U)−Var(X))/τ + 2D/τ². The optimal coefficient is Cov(X,U)/Var(X). Since S > 0 and τ is finite, Var(X) > 0 even if D = 0.

Long integration suppresses the additive white-noise contribution D/τ but reduces the correlation with the present input. When D = 0, capacity is τᵤ/(τᵤ+τ); when D > 0, it tends to zero as τ approaches either zero or infinity. Therefore a finite interior optimum exists for D > 0. This describes a specific current-input estimation task, not the delayed-input task in the existing RC note. At fixed D, differentiating the reciprocal of capacity yields the unique optimum

    τ* = τᵤ √[D/(S τᵤ + D)].

Indeed, the reciprocal equals (1 + τ/τᵤ) + (D/S)(1/τ + 2/τᵤ + τ/τᵤ²), whose second derivative is 2D/(Sτ³) > 0. This optimum varies τ while holding S, τᵤ and D fixed; a physical design may impose dependencies among these quantities, parameter bounds or additional costs.

## What a physical comparison requires

The RC case can have an exponential response, but matching this model requires deriving its actual noise intensity, input coupling, readout and any external measurement noise under the chosen boundary. A chemical push–pull network can exhibit an exponential response near a specified operating point, but its receptor and reaction noise need not be independent white noise; a linearization and a noise derivation are needed. [Malaguti and ten Wolde (2021)](https://doi.org/10.7554/eLife.62574), Results, analyze time-varying sensing and distinguish sampling error from dynamical error in a more detailed chemical model.

Even if both devices yield exactly the same S, τᵤ, τ and D, the calculation establishes only equal performance for this specified observation and linear task. It does not establish equal energy, molecular count, reliability, nonlinear performance or full protocol cost. Physical resource constraints must be derived separately and the family of admissible designs must be stated before any optimality comparison.

## Mapping one ideal RC circuit

For an ideal resistor R > 0 and capacitor C > 0 driven by the same voltage input U, with a resistor in equilibrium with a bath at temperature T, the standard overdamped voltage model is

    dX = (U−X) dt/(RC) + √[2 k_B T/(R C²)] dW.

If the input process is independent of the resistor's thermal noise and the voltage is observed without loading or measurement noise, the shared model applies with τ = RC and D = k_B T R. The stationary thermal voltage variance is D/τ = k_B T/C. This is a mathematical mapping of the ideal model, not a measurement of a device.

For an ideal voltage source supplying this stationary zero-mean input, the mean source power delivered into the modeled circuit is

    P_source = E[U(U−X)]/R = (S−A)/R = S C/(τᵤ + RC).

The expectation of the source's thermal-noise work is zero under the stated independence and standard stochastic convention. This is signed mean power at the source–circuit boundary; generating U, observing X, maintaining the source and operating any decoder are excluded. It is not total implementation power or a comparison with chemical fuel consumption. In particular, the abstract optimum above keeps D fixed: varying R at fixed C changes both τ and D, while varying C at fixed R leaves D fixed. Those are different design problems.
