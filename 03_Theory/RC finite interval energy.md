# A finite-interval first-law check for the RC model

**Status:** A conditional calculation for the ideal single-bath model. It is not a full thermodynamic treatment of a measurement device or a universal energy limit. [Freitas et al. (2020)](../01_Literature/Freitas%20et%20al%202020.md) discuss stochastic energetics and why white-noise heat accounting needs care.

## Boundary, protocol and signs

Consider the noisy RC circuit of the [thermal note](RC%20thermal%20fluctuations.md), with fixed R, C and bath temperature T. During a single interval of duration Δ, an ideal source holds a deterministic voltage u. Define positive source work W as work delivered to the capacitor–resistor system, and positive Q as heat delivered to the bath. The capacitor is the only modeled energy-storage element:

    U(v) = C v²/2,        ΔU = W − Q.

The source work during the constant-voltage interval is

    W = C u (v_Δ − v_0),        Q = W − ΔU.

The equality for work uses the capacitor charge change and constant u. Q here is **defined by the first-law balance for this one-source, one-bath boundary**; its interpretation as stochastic heat requires the appropriate continuous-time stochastic convention. This avoids squaring ideal white noise. Source switching, input generation, measurement and component parasitics remain outside the boundary.

## A checkable finite protocol

Assume the starting voltage v_0 has mean m and variance k_B T/C, and the future thermal noise is independent of v_0. Let a = exp(−Δ/(RC)). The linear stochastic dynamics give

    E[v_Δ] = u + (m−u)a,
    Var(v_Δ) = k_B T/C.

The variance remains at its equilibrium value even though the mean relaxes toward u. Therefore

    E[W] = C u(u−m)(1−a),
    E[ΔU] = (C/2){[u+(m−u)a]² − m²},
    E[Q] = (C/2)(u−m)²(1−a²).

The first and second moments suffice; no Gaussian assumption for v_0 is required for these mean expressions if the stated moment and independence conditions hold. The result does not say that each fluctuating trajectory dissipates this nonnegative mean amount.

**Check:** In the noiseless limit with deterministic starting voltage v_0 = m, direct integration of the resistor's ordinary current squared gives Q = (C/2)(u−m)²(1−a²), agreeing with the mean expression. At u = m, the initial distribution is centered at the source voltage and E[W] = E[ΔU] = E[Q] = 0, although thermal exchange still fluctuates.

For a different initial variance s₀², the final variance is a²s₀²+(1−a²)k_B T/C. Then E[ΔU] includes an additional term (C/2)(1−a²)(k_B T/C−s₀²); the earlier heat expression no longer follows unchanged. Initialization is therefore part of the result.

## Connection to the stationary workload

In the earlier i.i.d. stationary task, the input u_n is independent of the previous total voltage. The signal contribution has Var(x_{n−1}) = σ²(1−a)/(1+a), and the thermal contribution has variance k_B T/C. Averaging the conditional first-law balance yields

    E[W_n] = Cσ²(1−a),
    E[ΔU_n] = 0,
    E[Q_n] = Cσ²(1−a).

This is equality **on average in this stationary one-source, one-bath model**, not trajectory by trajectory; a single interval can have either sign of heat. It does not include the physical cost of producing the input sequence, reading the output, resetting, control, or maintaining the bath. Finite-time startup or a different initial ensemble changes the accounting.

## Next check

Verify the modeled source and resistor topology against the exact conditions in Freitas et al.; then analyze whether a more complete input/readout protocol changes the task–resource comparison. Do not infer entropy production solely from mean heat without defining the system entropy and its change.
