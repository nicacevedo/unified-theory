# Finite acquisition and retention in an ideal RC sampler

**Status:** A restricted theoretical model, not a new circuit design or a measured prediction. It addresses the acquisition assumptions identified in the [research review](../05_Research_Journal/Assessment%20of%20RC%20research%20review.md). All signal and noise quantities are defined at a declared boundary; source, buffer, switch and reset costs are not fully accounted for.

**Sources:** [Mohammed et al., switched-capacitor sample-and-hold design](https://doi.org/10.1049/iet-cds.2013.0272), especially the discussion of sampling and noise; [Freitas et al. (2020)](../01_Literature/Freitas%20et%20al%202020.md) for stochastic circuit accounting. The formulas below follow from this note's simple idealized topology; they are not attributed as novel results to those sources.

## 1. Physical protocol and information access

A storage capacitor C_s > 0 is connected to ground through leakage resistor R_h > 0 at all times. During acquisition, an ideal switch connects its node through R_s > 0 to an ideal source held at a constant voltage Y for duration t_s > 0. During hold, that switch is open for duration t_h ≥ 0; only R_h remains connected. Both resistors are at the same fixed temperature T > 0, modeled with independent classical white Johnson noise. An ideal final voltage observer does not load the storage node. Initial storage voltage M₀ may be correlated with Y, but future resistor noises are independent of (M₀,Y).

The source holding Y is assumed to have already obtained the original circuit's earlier sample and to maintain it unchanged during acquisition. Its preparation, power supply and buffering, switch control, readout, resetting and source-work recovery are **outside** this storage-node boundary. Thus this is not yet a physically complete protocol: maintaining Y can itself require memory or an observation mechanism. Direct retention of the original input is a separate alternative and cannot be ruled out without a stated access policy.

## 2. Acquisition and hold

Set

    R_eq = (1/R_s + 1/R_h)⁻¹,
    γ = R_h/(R_s+R_h),
    α = exp[−t_s/(R_eq C_s)],
    b = exp[−t_h/(R_h C_s)].

When the switch is closed, the deterministic equilibrium voltage is γY, not Y, and the effective time constant is R_eq C_s. Under the stated equal-temperature classical noise model, the final acquisition voltage and held voltage are

    M_s = α M₀ + (1−α)γY + ε_s,
    M_h = b M_s + ε_h,
    Var(ε_s) = (k_B T/C_s)(1−α²),
    Var(ε_h) = (k_B T/C_s)(1−b²).

The two innovations are independent of each other and of (M₀,Y), because they come from disjoint intervals of the idealized bath model. For random (M₀,Y), these equations are conditional on their realized values. Define h = γ(1−α). Then

    M_h = bαM₀ + bhY + bε_s + ε_h.

In particular, a finite acquisition retains dependence on M₀ and has gain h. At long acquisition h approaches γ; a nonzero leakage load means γ < 1. The overall innovation variance is

    q = (k_B T/C_s)(1 − b²α²).

This expression combines two disjoint-stage noise contributions; it is not two independent full k_B T/C_s penalties. The starting state's own fluctuations must be included separately and can be correlated with Y. If M₀ already has variance k_B T/C_s and is independent of Y, the total storage-origin noise variance remains k_B T/C_s after the two stages.

## 3. A restricted task calculation

For a simple initialized one-shot example, set M₀ = 0 deterministically and let Y be the earlier sampled voltage y_{n−1} in the [thermal RC model](RC%20thermal%20fluctuations.md). Suppose the ideal source has this value available throughout acquisition and neither loads nor changes the original circuit. Let U = u_{n−1}, Var(U)=σ², Var(Y)=V and Cov(U,Y)=d=(1−a)σ². The storage noises are independent of U and Y. With only M_h available to the linear estimator,

    Cov(U,M_h) = bhd,
    Var(M_h) = b²h²V + q,
    capacity = (bhd)² / [σ²(b²h²V + q)].

This is the population normalized reduction in mean squared error, assuming a nonzero denominator. A deterministic M₀=0 is an ideal preparation, not a cost-free physical reset. A live time-varying input, back-action, correlated initial state or an additional measurement changes this formula. It cannot by itself establish an end-to-end advantage over direct input storage.

## 4. Source work during acquisition

Take positive work as delivered by the source, and current through R_s into the node as (Y−M(t))/R_s. The source work is

    W_s = ∫₀^{t_s} Y[Y−M(t)]/R_s dt.

Because R_h remains connected, W_s is **not generally** C_sY(M_s−M₀): some source current flows through leakage. Averaging over thermal noise and the joint law of (M₀,Y) gives

    E[W_s] = (1/R_s){(1−γ)t_s E[Y²]
                 − R_eq C_s(1−α)[E[YM₀]−γ E[Y²]]}.

No independence between M₀ and Y is assumed for this expression; the second moments must be finite. The cross-moment is needed for a reusable memory. Work is signed and may depend on the source's ability to recover energy; source electronics and control costs remain excluded.

For the storage capacitor, ΔU = C_s(M_s²−M₀²)/2. Net heat to both acquisition-stage baths can be defined by the first-law balance Q_net = W_s−ΔU under a compatible stochastic energetics convention. The division of heat between the two resistors and any ideal white-noise topology issues require the full framework of Freitas et al.; do not infer individual resistor heats by squaring white-noise currents. In the hold stage, W=0 within this boundary and net heat is U(M_s)−U(M_h), with fluctuating sign.

## 5. Checks and limits

- With t_s → 0, α → 1: the storage state remains M₀ and acquisition source work tends to zero.
- With t_h = 0, b = 1 and hold innovation variance is zero.
- With R_h → ∞ and finite t_s, γ → 1 and R_eq → R_s; the acquisition source work reduces to C_s E[Y(M_s−M₀)]. Hold leakage disappears in this ideal limit.
- With equal-temperature baths and a zero-mean independent equilibrium M₀ of variance k_B T/C_s, the storage noise remains at that variance; it must not be added again as a fresh full equilibrium variance after each phase.

Actual switches introduce finite bandwidth, charge injection, clock feedthrough, leakage and measurement noise. A physical design must also include the costs and disturbances of obtaining and holding Y, control, final observation and reuse. The fixed-Y source assumption makes the simple derivation tractable but prevents interpreting this as a complete comparison with the late-observation protocol.

**Next:** Define a time-consistent way of obtaining Y without assuming a free held copy; compare early, late and combined access under matching noise and source boundaries. Alternatively, document the limitation and move to the complementary capability-matrix and biological-sensing questions before extending the circuit further.
