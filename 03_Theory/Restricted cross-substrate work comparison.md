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

## Delayed binary task: a matched ideal-work comparison

The [delayed-input benchmark](Shared%20temporal%20estimation%20baseline.md#common-delayed-binary-input-benchmark) supplies a more directly matched task. It uses the same stationary X ∈ {−1,+1}, switching rate λ = r/2, target X_{t−h}, current-state observation and affine decoder for the RC element and the direct binary memory. Fix the common response rate γ, bath temperature T > 0, input rate r and horizon h. Write θ = k_B T and q = γ/(γ+r).

For the binary memory, assign energy E(M,X) = −θ atanh(η) MX with 0 < η < 1. At each fixed X the specified memory flip rates satisfy detailed balance for this energy. If changes in X are imposed by an ideal external controller, the work on the memory at an X flip is the energy change. Its stationary mean signal-work rate is

    P_M/θ = r q η atanh(η).

For the electrical source V_in = AX, γ = 1/(RC), and s = A²C/θ > 0, the corresponding mean signed source-work rate is

    P_RC/θ = r q s.

The memory formula uses E[MX] = ηq and the input flip rate r/2; the electrical formula follows from E[X V] = Aq. Both are mean work rates delivered into their declared elements. Signal generation, external controller operation, readout, decoding, initialization and reuse remain outside both boundaries. Equal reported rates therefore do not establish equal full-system costs, and the physical input interfaces still differ.

The equal-work relation extends to the [stationary sign-symmetric binary inputs](Shared%20temporal%20estimation%20baseline.md#what-extends-beyond-the-telegraph-input) in the shared baseline, provided input jumps have finite expected activity per unit time and do not coincide with memory flips. With q_X = E[X_tY_t] = E[Y_t²], stationarity of MX gives

    P_RC/θ = γs(1−q_X),
    P_M/θ  = γη atanh(η)(1−q_X).

For the memory, the mean energy injected by input jumps is −θ atanh(η) times the mean of M dX; stationarity gives E[M dX]/dt = −E[X dM]/dt = −γη(1−q_X). For the RC element, use its ideal source current and independent thermal noise. Thus, if q_X < 1, equal modeled mean work again means s = η atanh(η), even when X is non-Markovian. This equality is specific to the assumed ideal coupling and energy assignment; it does not include the physical generation or readout of X.

For these inputs and any target with nonzero covariance with Y, the equal-work affine RC score exceeds the memory score exactly when (1−q_Xη²)atanh(η) > η. The target-dependent covariance cancels. At zero covariance both affine scores are zero. This is a restricted information-and-work comparison; the binary-memory decoder is optimal for its one-bit state, but the RC's unrestricted decoder can differ.

For the memory, the ideal-work boundary can be stated more explicitly. Treat (X,M) as a four-state jump model with E = −θ atanh(η)XM. Memory flips exchange heat with one bath and satisfy detailed balance at fixed X. For each symmetric X flip, assume an ideal, state-dependent pure-work channel supplies the change in E; the X-flip rate is r/2 in each direction and its associated bath heat is zero. This reproduces the stipulated one-way rates without claiming an actual actuator or chemical network has been built. The stationary probabilities are

    Pr(X=x,M=m) = [1+ηq xm]/4.

Under these assumptions, stationary mean heat into the memory bath equals the modeled mean signal work P_M, and the entropy-production rate of this **four-state ideal model** is

    Ṡ_tot/k_B = P_M/θ = r q η atanh(η).

The result follows from the stationary first law and the resolved-channel entropy balance: the system Shannon entropy has zero mean rate, the memory bath receives the stated heat, and the pure-work channel carries no assigned entropy. The benchmark script independently checks the four-state stationary current formula for one parameter choice. It is not the entropy production of the controller or of any full physical realization; maintaining a state-dependent ideal work source, producing the signal and reading the output remain unmodeled. Nor does this assignment determine peak work, work fluctuations, the energy needed to instantiate the physical states, or chemical fuel expenditure.

At a positive ideal work-rate budget W, let w = W/θ. Restrict the RC design to varying s and the memory design to varying η, with γ,r,T,h fixed. Both affine scores increase monotonically with their respective design parameter. Thus their restricted budget optima use

    s = w/(rq),       η atanh(η) = w/(rq),

where the latter has one solution η ∈ (0,1). Their optimal normalized errors are 1−C_RC(h) and 1−C_M(h), using the formulas in the shared baseline. These curves are conditional achievable frontiers for these two specified families, not global Pareto frontiers over physical hardware.

For example, choose γ = r = 1, h = 0 and work in units where θ = 1 and the unit of time is fixed. Then q = f₀ = 1/2. At equal work 0.137326536 per unit time, η = 0.5 and s = η atanh η; the optimal affine capacities are approximately 0.060373 for RC and 0.062500 for memory. At equal work 0.870095891, η = 0.95 and the corresponding capacities are approximately 0.232634 for RC and 0.225625 for memory. These are model-conditional reversals for the **affine** comparison, not rankings of complete devices. The memory's single-bit decoder is also Bayes optimal; an unrestricted RC decoder could do better than the affine RC score.

For an explicitly delayed target with the same parameters but h = 1, f₁ = 3/(2e). At the first work rate the capacities become approximately 0.073535 for RC and 0.076126 for memory; at the second they become 0.283352 and 0.274815. The ordering is the same here because γ is held fixed in both systems. The two physical observations need not contain the same information despite yielding comparable scores on this one target.

### Optimal RC decoding for the current target

For h = 0 and γ = r, the unrestricted current-voltage decoder can be computed without assuming Gaussian signal statistics. Write Y for the normalized **noise-free** filtered signal V_signal/A and N for independent thermal voltage noise normalized by A. The observed voltage is V/A = Y+N, with Var(N) = 1/s. In the stationary telegraph model, Y has the arcsine density ρ(y) = 1/[π√(1−y²)] on (−1,1), and E[X_t | Y=y] = y. One way to derive this is to solve the stationary two-state transport equations: zero net probability flux gives P(X=+1 | Y=y) = (1+y)/2, and the remaining equation gives the arcsine density when λ/γ = 1/2. Related stationary distributions for telegraph-driven harmonic systems are established in the literature; see, for example, [Frydel (2022)](https://arxiv.org/abs/2207.08695). We have not reproduced that paper's full results.

Consequently, with φ_σ the Gaussian density of variance σ² = 1/s,

    D(v) = ∫₋₁¹ ρ(y)φ_σ(v−y)dy,
    N(v) = ∫₋₁¹ y ρ(y)φ_σ(v−y)dy,
    E[X_t | V/A=v] = N(v)/D(v),
    C_RC,Bayes(0) = ∫ N(v)²/D(v) dv.

The decoder is generally nonlinear. The standard-library calculation `python3 04_Experiments/rc_bayes_current.py` evaluates these integrals using the substitution y = cos(φ) and midpoint quadrature. At η = 0.5 it gives RC Bayes capacity ≈ 0.060641 versus binary-memory capacity 0.062500; at η = 0.95 it gives RC Bayes ≈ 0.242055 versus memory 0.225625. Thus both selected current-target orderings persist when **both** single-observation decoders are unrestricted. The integrals are approximate; grid refinement and captured mass were checked, but no rigorous numerical error bound has been established. This calculation does not determine the unrestricted RC decoder or the ordering for h > 0, other parameters or full implementation costs.

### Delayed-target posterior: numerical approximation

The delayed target is different: the current-input identity E[X_t | Y_t] = Y_t cannot be substituted for E[X_{t−h} | Y_t]. The separate script `python3 04_Experiments/rc_bayes_delayed.py` approximates the joint law of X_{t−h}, X_t and the noise-free filtered voltage with a conservative nearest-neighbor upwind Markov approximation, then convolves with the independent thermal Gaussian and computes the conditional mean. It initializes the stationary input–voltage law analytically and checks its h = 0 result against the independent current-target integral. The calculation assumes γ = r = h = 1 in the chosen time units.

At 800 voltage-state cells, the approximate RC Bayes capacities are 0.073871 for η = 0.5 and 0.295483 for η = 0.95. The corresponding exact binary-memory capacities are 0.076126 and 0.274815. Results at 100, 200, 400 and 800 cells show numerical refinement toward these values, suggesting the same two orderings for the delayed task with unrestricted current-state decoders. This is **numerical evidence, not a certified inequality**: the grid, time step and voltage quadrature introduce approximation error, and no rigorous bound on that error is supplied. The estimated values, even if exact, would apply only to the declared ideal-work boundaries and selected parameter sets.

### Matching a one-bit output interface

The previous comparison gives the RC decoder a real-valued voltage and the memory decoder a bit. To examine a common alphabet, suppose an ideal, noiseless zero-threshold comparator exposes only B = sign(V) for the RC system, while the memory exposes M. For the symmetric model, B and the target Z are fair signs. Every function of B is affine, and the optimal single-bit squared-error capacity is [E(ZB)]². Conditional on noise-free normalized voltage Y and independent Gaussian noise N of standard deviation σ = 1/√s,

    E[ZB] = E[Z erf(Y/(√2 σ))].

The delayed-posterior script computes this expectation from the same approximate joint law, using no output-voltage quadrature. At h = 1 and 800 cells, the RC one-bit capacities are approximately 0.049825 at η = 0.5 and 0.229466 at η = 0.95, compared with the binary-memory values 0.076126 and 0.274815. In both selected cases the memory now scores higher on the one-bit comparison. This is evidence that the apparent ordering depends on the observation interface; it is not proof that zero threshold is the best possible one-bit RC encoder or that the numerical inequalities are certified.

The comparator, its threshold stability and output reading are idealized and have no assigned resource cost. Matching an output alphabet does not make those costs equal to those of reading the binary memory, or make the two conditional output channels identical. Input control and generation remain excluded as before.

### What a real comparator changes

As a concrete scale check, take the earlier η = 0.5 equal-ideal-work example with γ = r = 1 s⁻¹, T = 300 K, and choose C = 1 pF. Then R = 1 TΩ and s = A²C/(k_B T) ≈ 0.27465 imply A ≈ 33.7 μV and thermal voltage standard deviation √(k_B T/C) ≈ 64.4 μV. The modeled mean electrical source work rate is approximately 5.69 × 10⁻²² W. These values describe the ideal model, not a demonstrated physical circuit; leakage, parasitics, component realizability and source generation require separate investigation.

For scale only, a continuously powered [TLV3691](../01_Literature/TLV3691%20comparator%20example.md) at 1.8 V and the datasheet's 75 nA typical quiescent current would have a nominal quiescent supply contribution of 135 nW, about 2.4 × 10¹⁴ times the modeled source-work rate above. This multiplication assumes the device is powered continuously and that the typical quiescent specification applies; it is not a measured system power, a guaranteed lower bound or a fair comparison with a particular binary-memory readout. Output switching, supply and reference circuitry add further workload-dependent effects. Its typical offset and hysteresis are also much larger than this illustrative input amplitude, while its quoted propagation delay is measured at a different supply and much larger overdrive. Calibration or a different readout could change the result, but cannot be assumed free.

The datasheet also lists a 30 pA typical input-bias current at 25 °C under its stated test conditions. For scale, A/R in this ideal circuit is approximately 3.37 × 10⁻¹⁷ A, far smaller. A real connection therefore cannot be assumed non-loading merely because its specified bias current is called small. This is a comparison of nominal scales, not a calculation of the actual connected circuit: bias current depends on operating conditions, voltage can vary, and buffering or compensation changes both the dynamics and the resource boundary.

#### A minimal loading model

To see how an interface can alter the physical system, add an ideal grounded input capacitance C_in ≥ 0 and a constant current sink I_b to the original capacitor node. Let C_T = C+C_in and U = AX, with zero-mean stationary telegraph X. The explicitly assumed linear circuit has

    C_T dV = [(U−V)/R − I_b]dt + √(2θ/R)dW.

Here the current sink and added capacitance are a **hypothetical** readout model; C_in is not a TLV3691 specification. The constant-current model need not remain valid across the actual comparator's input range. If I_b is constant, the shifted state Ṽ = V+RI_b has the same ideal dynamics as an unloaded RC element with capacitance C_T. Thus γ_eff = 1/(RC_T), the thermal variance is θ/C_T, and the previous affine formulas apply to Ṽ using s_eff = A²C_T/θ. An affine decoder with an intercept may remove the known mean shift; a fixed-threshold bit readout generally cannot do so without a corresponding threshold adjustment.

With an ideal zero-mean input voltage source and thermal noise independent of X, its mean delivered work rate in this model is A²(1−q_eff)/R, where q_eff = γ_eff/(γ_eff+r). This is only the **input-source** term. The current sink, its supply, the additional capacitor, comparator activity and any reference or compensation circuit have separate energy boundaries. In particular a prescribed current sink is an active idealization and can exchange signed power; it must not be treated automatically as a passive energy cost.

For an illustrative—not datasheet-derived—choice C_in = C = 1 pF, with R, A, r and T fixed at the earlier η = 0.5 example, γ falls from 1 to 0.5 s⁻¹. The ideal current-target affine score changes from approximately 0.06037 to 0.05159, while the modeled input-source work rate rises from about 0.13733θ/s to 0.18310θ/s. These changes arise before comparator decoding. They are predictions of the stipulated loading circuit, not measurements of the selected part. If the datasheet's nominal 30 pA bias were naively treated as constant through 1 TΩ, RI_b would be 30 V, outside the example's low-voltage operating range; that inconsistency is a reason not to extrapolate the constant-current model, not a prediction that the actual input voltage becomes 30 V.

For energy accounting in this **constant-current model**, let the physical source be U = U₀+AX relative to ground. At stationarity, E[V] = U₀−RI_b. Define positive P_U as power delivered by the voltage source, positive P_load as power transferred from the node into the current sink, and positive Q̇ as heat transferred from the modeled resistor to its bath. The expected first-law balance gives

    P_U    = U₀I_b + [A²/R](1−q_eff),
    P_load = I_b(U₀−RI_b),
    Q̇      = P_U−P_load = [A²/R](1−q_eff)+RI_b².

The thermal-noise contribution is included in the net heat via the stochastic first law; it is not obtained by squaring a white-noise current. The identities assume the stated constant current, independent thermal noise and stationary state. P_load is a **signed interface transfer**, not necessarily dissipation: the sink and its supply are outside this boundary, and its power can be negative. Adding an independently modeled readout-supply cost without accounting for this interface could double-count energy.

For example, use the original C_T = 1 pF parameters, U₀ = 0.9 V and a *hypothetical* I_b = 10 aA, not a datasheet value. The DC source contribution U₀I_b is 9 × 10⁻¹⁸ W, far above the 5.69 × 10⁻²² W ideal signal-work term, but most is transferred across the load interface in this model rather than dissipated in the resistor. This illustrates why a source term, an interface transfer and total implementation dissipation must be distinguished; it does not predict an actual comparator's current, loading or power.

The added capacitance also has a non-monotone effect on current-target accuracy. Hold R, A, r, θ and the input law fixed, with r,A,θ > 0, and vary C_T ≥ C; assume ideal affine observation of the shifted node voltage and no readout cost. Write α = A²/θ and β = rR. Then q_eff = 1/(1+βC_T), and the normalized affine capacity and signal-source power are

    C_aff(C_T) = αC_T / [(1+βC_T)(1+(α+β)C_T)],
    P_signal(C_T) = (A²/R) βC_T/(1+βC_T).

Differentiation shows that capacity rises up to C_T* = 1/√[β(α+β)] and falls afterward, whereas signal-source power strictly rises. Thus, within this specific one-parameter family, values C_T > max(C,C_T*) are dominated by max(C,C_T*): they use more modeled signal work and have worse affine accuracy. When C < C_T*, added capacitance can improve accuracy but requires more modeled signal work. This is a restricted family comparison, not an optimum over circuits or over physical readout implementations. The fixed bias-current model adds U₀I_b to source power, independent of C_T, and does not change that conclusion under the same boundary.

For R = 1 TΩ, r = 1 s⁻¹, T = 300 K and A = 33.7283 μV, C_T* ≈ 0.886 pF. Hypothetically starting with C = 0.2 pF, increasing total capacitance to this value raises affine capacity from 0.03648 to 0.06059 and signal-source power from 0.04578θ/s to 0.12901θ/s. Starting instead with C = 1 pF, every positive addition lowers capacity and raises that power. The example varies the circuit's dynamics and fluctuation scale along with the capacitance; it is not an estimate of a particular comparator.

The same family gives an explicit accuracy–work feasibility test. Put p = P_signal/(A²/R) = βC_T/(1+βC_T), d = β/α > 0, and p₀ = βC/(1+βC). Then 0 < p₀ ≤ p < 1 and

    C_aff(p) = p(1−p)/(p+d).

For required capacity c > 0, define D = (1−c)²−4cd. If c ≥ 1 or D < 0, the requirement is infeasible. Otherwise set p₋,p₊ = [(1−c) ∓ √D]/2. The capacity requirement holds exactly for p ∈ [p₋,p₊]. A signal-power cap W ≥ 0 is feasible precisely when

    max(p₀,p₋) ≤ min(p₊, WR/A²)  and  max(p₀,p₋) < 1.

If feasible, the left-hand endpoint gives the least signal-source power within this family. With the preceding numerical parameters, C = 0.2 pF, c = 0.05 and W = 0.1θ/s, one obtains p₋ ≈ 0.26625 and a minimum C_T ≈ 0.363 pF, with signal power ≈ 0.07313θ/s. This boundary concerns expected signal-source power only: adding fixed DC-source power changes the budget, while capacitance-dependent readout or control costs require a different feasible set. Uncertainties and physical component limits are not included in this illustrative calculation.

This example shows why an ideal source-work frontier alone does not determine a practical design ranking. It does not establish which architecture is more efficient after **both** systems' readout and control costs are modeled.

#### A physical scale ambiguity in the ideal RC frontier

The ideal comparison has a useful scale invariance. At fixed θ, γ and telegraph input, transform the circuit parameters for any k > 0 as

    A' = kA,     C' = C/k²,     R' = k²R.

Then R'C' = RC, s' = A'²C'/θ = s, and both the ideal signal-work rate and all affine target capacities in this benchmark are unchanged. Indeed, if the same input and Brownian path are used, the stationary voltage transforms as V'_t = kV_t; an ideal decoder can undo that scale change. This is a mathematical equivalence within the noise model, not evidence that the transformed components exist or have equal implementation costs.

A fixed physical readout generally breaks the equivalence. A comparator's threshold, offset, input current, capacitance, supply and switching behavior do not automatically scale with k. For example, multiplying A by 1000 in the earlier illustrative C = 1 pF, R = 1 TΩ circuit changes the ideal parameters to A ≈ 33.7 mV, C = 1 aF and R = 10¹⁸ Ω, while keeping the ideal source-work and normalized accuracy fixed. The nominal thermal voltage standard deviation scales from 64.4 μV to 64.4 mV, changing the ratio of a fixed 8.5 mV illustrative threshold to that noise scale by a factor of 1000. The transformed extreme component values are an algebraic example, not a feasible design or a prediction for the cited comparator.

Therefore the ideal loss–source-work frontier alone cannot determine the effect of a fixed readout or the complete implementation cost. A physical comparison must constrain absolute voltage, capacitance, resistance and readout interfaces in addition to the dimensionless s and response rate; it must also justify the circuit model within those ranges.

#### Adding explicit component constraints

One can see how those constraints change feasibility without claiming a particular commercial implementation. At fixed γ and θ, suppose a design family **stipulates** independent positive ranges A ∈ [A_min,A_max], C ∈ [C_min,C_max] and R ∈ [R_min,R_max], with γ = 1/(RC). The capacitance must lie in

    C_L = max(C_min, 1/(γR_max)),
    C_U = min(C_max, 1/(γR_min)).

If C_L > C_U, no design in this family has the specified response rate. Otherwise the achievable dimensionless coupling s = A²C/θ is the full interval

    s_L = A_min² C_L/θ,     s_U = A_max² C_U/θ.

The interval follows because the admissible rectangle in (A,C) is connected and s is continuous and increasing in both variables. With an ideal-source mean work-rate budget W and w = W/θ, a design is feasible if min(s_U,w/(rq)) ≥ s_L. The best affine score in this restricted family is obtained at s = min(s_U,w/(rq)); its score remains f_h²/(q+1/s). These expressions impose component constraints but still exclude loading, input generation, observation and control costs.

For a scale example, take γ = r = 1 s⁻¹, T = 300 K, A_min = 1 mV, C_min = 1 pF, C_max = 1 nF, R_min = 1 GΩ and R_max = 1 TΩ. These are **hypothetical design constraints**, not limits inferred from a datasheet. They give s_L ≈ 241 and a minimum ideal-source rate w ≈ 121 s⁻¹. The prior η = 0.5 equal-work budget has w ≈ 0.137 s⁻¹, so no RC design in this particular constrained family is feasible at that budget. This does not show that the physical RC technology is generally infeasible, that the binary alternative satisfies comparable constraints, or that the selected amplitude is sufficient for a real comparator.

An idealized *static* offset already changes the one-bit task. Let B = 1{V > b}, let Z ∈ {−1,+1} be fair, and define u = Pr(B=1 | Z=+1), v = Pr(B=1 | Z=−1), and p = (u+v)/2. For 0 < p < 1, the optimal current-bit squared-error capacity is

    C_bit = (u−v)²/[4p(1−p)].

This follows by projecting Z on the binary B; it is not the symmetric-threshold formula unless p = 1/2. Since |E[ZB]| ≤ p, it also obeys C_bit ≤ p/(1−p). For the C = 1 pF example, suppose solely for illustration that a fixed uncorrected effective threshold is b = +3 mV relative to the signal center, with all other readout effects ideal. The filtered signal lies within ±A and the independent Gaussian thermal noise has standard deviation 64.4 μV, so

    p ≤ Pr(N > b−A) < 10⁻⁴⁶³,

using the standard Gaussian tail bound. This yields an exceedingly small capacity in **that hypothetical static-offset model**. It does not predict the TLV3691 output: ±3 mV is a typical offset specification, not a guaranteed fixed offset; a reference may compensate it, and the actual comparator has hysteresis and dynamic behavior omitted here. The example demonstrates the need to model threshold relative to signal and noise, not that this part necessarily fails or that every implementation has this cost.

### Hysteresis is an additional state

As a separate idealization, model a symmetric hysteresis relay with thresholds ±a, a > 0: it sets B = +1 after V crosses +a, sets B = −1 after V crosses −a, and retains its previous value inside the band. Assume continuous V, instantaneous transitions and a consistent initialized state. This captures the two-threshold principle described in [TI's comparator application note](https://www.ti.com/document-viewer/lit/html/SNOA997A/GUID-D384924B-32F9-4B99-8510-F82DAD094594); it is not a complete TLV3691 model.

Unlike sign(V_t), B_t depends on voltage history. Let S_t = sign(V_t) and p_band = Pr(|V_t| < a). Outside the band B_t = S_t, up to zero-probability threshold conventions for this continuous voltage, so

    Pr(B_t ≠ S_t) ≤ p_band.

For any binary target Z ∈ {−1,+1}, the optimal single-bit squared-error risks satisfy |L*(B)−L*(S)| ≤ 4 p_band. To prove it, clip either estimator to [−1,1], use the same decision rule on the other bit, and note that the losses differ only when the bits differ and are at most 4. This is an accuracy bound, not a cost or hardware guarantee. Actual propagation delay, loading, asymmetric thresholds or extra readout noise can invalidate its premise.

For scale only, impose a symmetric total hysteresis width of 17 mV, so a = 8.5 mV, on the preceding C = 1 pF ideal-voltage example. Since the bounded signal is within ±A and thermal voltage is Gaussian, a Gaussian tail bound gives Pr(|V| ≥ a) < 10⁻³⁷⁵⁹. Thus the bound based on p_band is essentially vacuous. It is **not** valid to conclude that the hysteretic bit carries no information: while V is in the band, B retains information about prior crossings. Predicting its capacity requires the joint dynamics and initialization, not just the stationary voltage marginal. These symmetric ideal thresholds are illustrative; the actual device's threshold, offset, delay, loading and calibration need not match them.

#### Bounding the information in a rarely switching relay

The input's mixing time provides a more informative bound than band occupancy alone. Assume X is autonomous with symmetric switching rate λ = r/2, and B is the ideal relay above. For H ≥ h ≥ 0, B_{t−H} is determined by the past at time t−H, while X evolves independently of the relay. Hence

    |E[X_{t−h} B_t]| ≤ exp[−r(H−h)]
                        + 2 Pr(B switches during (t−H,t]).

To see this, replace B_t by B_{t−H}: their contribution differs by at most 2 on the event of a switch. The remaining correlation is at most exp[−r(H−h)] because E[X_{t−h} | X_{t−H}, past] = exp[−r(H−h)]X_{t−H}. This does **not** assume that the event of no comparator switch is independent of X.

One may bound the switch probability without solving a first-passage problem. Let σ = √(θ/C), γ = 1/(RC), A be the signal amplitude, and choose A < b < a−A. A switch requires |V| to reach a. On an interval of length H, the explicit RC solution and a union bound imply

    Pr(B switches) ≤ 2 Q((b−A)/σ)
                    + 4 Q((a−A−b)/[σ√(exp(2γH)−1)]),

where Q is the standard-normal upper tail. The first term bounds |V_{t−H}| ≥ b using |V_signal| ≤ A. For the second, condition on |V_{t−H}| < b: the bounded input contribution is at most A, and the remaining exponentially weighted Brownian integral is bounded via the reflection principle. The expression can exceed 1 and may then be clipped to 1. It assumes independent ideal thermal noise and an instantaneous relay, not the real comparator's complete dynamics.

In the earlier numerical scale example, set h = 0, H = 3 s, γ = r = 1 s⁻¹, a = 8.5 mV and b = 4.25 mV. The switch-probability upper bound is about 0.002184 and the resulting absolute correlation bound is about 0.05416. If the stationary joint law is sign-symmetric, B is a fair bit, so its optimal current-bit MSE capacity is at most 0.00294. The ideal binary memory at η = 0.5 has capacity 0.0625 for this same current-input task. This proves an ordering **within these hypothetical models and assumptions**, without treating the in-band output as information-free. It is not a measured TLV3691 result or a comparison including physical readout costs, and an asymmetric or delayed relay would require a new analysis.

For the delayed target h = 1 s with the same H = 3 s and all other assumptions unchanged, the same bound gives capacity at most 0.01952. The corresponding ideal binary-memory capacity is approximately 0.07613. Thus the comparison also holds for this selected **past-input** task within the ideal models; the bound is conservative, H is a freely chosen proof parameter, and no optimum over H is claimed.

#### A model-independent switching-rate requirement

The first mixing inequality does not depend on RC dynamics or on thresholds. Let B be any adapted stationary binary readout with a sign-symmetric joint law and finite mean output-switch rate J, driven by the same autonomous telegraph X. Let N_H count its output switches during an interval of length H. Stationarity and Markov's inequality give Pr(N_H ≥ 1) ≤ E[N_H] = JH. Therefore, for H ≥ h and H > 0,

    |E[X_{t−h}B_t]| ≤ min{1, exp[−r(H−h)] + 2JH}.

Because both target and readout are fair bits, their optimal single-bit squared-error capacity is the square of this correlation. If the goal is to match or exceed a comparator design with target correlation magnitude c > 0, a necessary condition for every H ≥ h with H > 0 is

    J ≥ max{0, [c−exp(−r(H−h))]/(2H)}.

For the ideal binary-memory benchmark c = η f_h. With γ = r = 1 s⁻¹, η = 0.5 and the illustrative choice H = 3 s, the necessary rate is approximately 0.03337 s⁻¹ for h = 0 and 0.02343 s⁻¹ for h = 1 s. Choosing a different H can strengthen or weaken these bounds; they are not claimed optimal. They are necessary, not sufficient: frequent switching can still be uninformative.

The strongest bound obtainable from this particular inequality can be found analytically. For 0 < c < 1, its unique maximizing H* > h satisfies

    (1+rH*) exp[−r(H*−h)] = c,
    J ≥ r c/[2(1+rH*)].

Differentiating the right-hand side of the preceding necessary condition gives the equation; its left-hand side decreases strictly for H > 0, is at least 1 at H = h, and tends to zero. For the two examples, numerical root finding gives H* ≈ 2.693 s and J ≥ 0.03385 s⁻¹ when h = 0, and H* ≈ 3.871 s and J ≥ 0.02832 s⁻¹ when h = 1 s. These are the best bounds from this inequality, not necessarily the true minimum switching rates of realizable devices.

#### Stronger bound using stationarity

The preceding rate-only bounds can be strengthened by retaining the actual stationary current correlation ρ₀ = E[X_t B_t] instead of bounding it by 1. For H > 0, autonomy of X and stationarity imply

    E[X_t B_{t−H}] = exp(−rH)ρ₀,
    |ρ₀|(1−exp(−rH)) ≤ 2JH.

Taking H → 0⁺ gives |ρ₀| ≤ 2J/r. For h ≥ 0, comparing B_t with B_{t−h} then yields

    |E[X_{t−h}B_t]| ≤ min{1, 2J(h+1/r)},
    C_h ≤ min{1, 4J²(h+1/r)²}.

Accordingly, for a stationary fair binary readout to match a target correlation magnitude c, it is necessary that

    J ≥ c/[2(h+1/r)].

This is stronger than the preceding rate-only examples: with the same η = 0.5 benchmark, it gives J ≥ 0.125 s⁻¹ at h = 0 and J ≥ 0.06898 s⁻¹ at h = 1 s. It uses the same exogenous telegraph, adapted binary output, stationarity and finite mean switch rate; fairness is needed to translate correlation into the optimal single-bit MSE score. It does not require independent switching of B and X, or independent noise. The bound is necessary, not sufficient, and says nothing by itself about work per switch.

For h = 0 the coefficient is sharp over this broad mathematical class: the ideal readout B_t = X_t has correlation 1 and J = r/2. This assumes direct instantaneous input access and does not establish a physically feasible implementation under the benchmark's observation constraints. For comparison, the direct binary-memory model has J_M = γ(1−η²q)/2, obtained by averaging its transition rate. In the numerical example J_M = 0.4375 s⁻¹, satisfying both necessary bounds. At η = 0 the memory still switches at rate γ/2 but carries no signal information, illustrating why switching fast enough is not sufficient for computational suitability.

#### Switching activity is not the same as energy

Within the existing ideal four-state memory model, fix γ,r,T and increase η from 0 toward 1. Its mean memory-flip rate and modeled signal-work rate are

    J_M(η) = γ(1−η²q)/2,
    P_M(η) = θ r q η atanh(η),       q = γ/(γ+r).

The first strictly **decreases** for η > 0; the second strictly **increases** and diverges as η → 1⁻. Meanwhile its delayed-target capacity η²f_h² increases. This is possible because the modeled energy gap per input-driven change increases with η: fewer memory flips need not mean lower work supplied by the signal controller.

For γ = r = 1 s⁻¹, q = 1/2: at η = 0.5 the model has J_M = 0.4375 s⁻¹ and P_M/θ ≈ 0.1373 s⁻¹; at η = 0.95 it has J_M = 0.2744 s⁻¹ and P_M/θ ≈ 0.8701 s⁻¹. These are expectations in one idealized family. They do not say all memory technologies exhibit this trade-off, or account for controller, readout or fuel-generation costs. They show why the necessary output-switching bound cannot be converted into an energy bound without a separate physical mechanism and a justified accounting rule.

#### A joint accuracy, switching and work feasibility test

The same simple family gives a concrete example of a multi-resource decision. Fix γ,r,h,T and allow η ∈ [0,1), including the uninformative η = 0 limit. Suppose a design must satisfy all three requirements:

    capacity ≥ C_req,    mean memory-flip rate J_M ≤ J_max,
    modeled mean signal-work rate P_M ≤ W_max.

Take C_req ≥ 0, J_max ≥ 0 and W_max ≥ 0. Since f_h > 0 and q ∈ (0,1), the first two requirements impose η ≥ η_lo, where

    η_lo = max{ √C_req/f_h,  √[max(0, (1−2J_max/γ)/q)] }.

The work requirement imposes η ≤ η_hi, where η_hi is the unique solution in [0,1) of η_hi atanh(η_hi) = W_max/(θrq), with η_hi = 0 when W_max = 0. Therefore a design is feasible **within this family** exactly when η_lo < 1 and η_lo ≤ η_hi. If feasible, the least modeled work satisfying the accuracy and switching limits is obtained at η = η_lo. The switching rate here counts memory flips, not signal flips, and all three quantities use the stated ideal model and observation boundary.

For example, let γ = r = 1 s⁻¹ and h = 0, so q = f₀ = 1/2. Require C_req = 0.04 and J_max = 0.45 s⁻¹. Then η_lo = √0.2 ≈ 0.4472, producing capacity 0.05 and J_M = 0.45 s⁻¹. The minimum modeled work rate is P_M/θ ≈ 0.1076 s⁻¹. Thus a budget W_max/θ = 0.10 s⁻¹ is infeasible and 0.11 s⁻¹ is feasible in this family. This is an analytical toy design comparison, not a claim about a specific material or a global optimum.

If the requirement instead covers every h in a specified finite interval and the decoder must remain fixed, replace f_h with f_min from the [uncertain-horizon calculation](Shared%20temporal%20estimation%20baseline.md#a-task-with-an-uncertain-memory-horizon). The switching and modeled-work expressions are unchanged because they describe stationary operation, not the scoring horizon. If the interval extends over all h ≥ 0, f_min becomes an infimum of zero, so no positive worst-case capacity is feasible in this one-state family. This is not a no-go theorem for systems with additional accessible memory or different inputs.

This result makes output-switch rate an explicit timing requirement for this task without treating it as an energy cost. Converting J into work or power requires a physical switching mechanism and accounting boundary. The result also needs a fair readout and autonomous input; feedback, biased readouts or access to a richer observation history require a different calculation.

For this stationary symmetric binary task, the conditional one-bit channel is determined by ρ = E[ZB]:

    Pr(B=b | Z=z) = (1+ρbz)/2,    b,z ∈ {−1,+1}.

The same expression holds for memory output M using its own ρ. Consequently their conditional one-bit total-variation distance is |ρ_RC−ρ_M|/2 for each target value. Using the 800-cell approximations above gives about 0.02635 at η = 0.5 and 0.02260 at η = 0.95. The [one-step abstraction bound](Joint%20behavior%20resource%20abstraction.md) then applies **conditionally**: for a common postprocessor of the one-bit output and any loss in [0,1], the loss difference is bounded by that distance, if the exact channel distance satisfies the assumed bound. Here the displayed distances are numerical estimates, not certified upper bounds. The target is an observed statistical variable, not necessarily a physically controllable input; the statement uses the stipulated stationary joint law.

This connects the physical benchmark to the earlier abstraction result only at a single output time and without resource outcomes. Neither the joint behavior–work law nor a conditional-history approximation has been derived. Hence these estimated distances do not certify an energy budget, repeated interactions, or an achievable physical design region.

### Task-specific and history-wide information comparisons

For a fixed fair binary target Z and any two sign-symmetric binary observations B₁,B₂ with correlations ρ₁,ρ₂, the observation with larger |ρ| can reproduce the weaker target–observation channel: first flip its sign if needed, then independently flip it with probability (1−|ρ₂|/|ρ₁|)/2. If both correlations vanish, both channels are uninformative. Consequently the stronger channel cannot have worse optimal expected loss for **any** decision problem whose uncertainty is only this fixed Z, when postprocessing and decoding costs are ignored. This conclusion is not confined to MSE. It is an instance of the standard comparison of statistical experiments, not a physical resource guarantee.

The conclusion changes when the object to be inferred is the *entire input history*. Let Y be the noiseless exponential filter of that history and σ² = θ/(A²C) > 0. For the RC sign bit B and binary memory M,

    E[B | history] = erf(Y/(√2σ)),
    E[M | history] = ηY.

For finite σ > 0 and 0 < η < 1, neither one-bit channel is a fixed randomized postprocessing of the other across all histories. Indeed, any binary-to-binary postprocessor changes the conditional mean to a+b times the original conditional mean. On the interval of possible Y values, the nonlinear error function cannot equal an affine function of Y, nor can a nonzero multiple of Y equal an affine function of that error function. This concerns a single observation under the stated stationary model, and excludes a postprocessor with extra access to the input or shared hidden state.

Thus an ordering for one binary target and loss family does not establish a history-wide information ordering. Nor does it contradict the [noise-free filter result](Shared%20temporal%20estimation%20baseline.md#a-stronger-relationship-the-binary-state-is-a-randomized-readout), where the complete real-valued Y—not its noisy sign—is available.

This lack of a fixed history-wide garbling also holds if the RC decoder observes the **full noisy voltage** rather than only its sign. For the stationary telegraph benchmark, Y has support throughout (−1,1). Let V/A = Y+N with independent Gaussian N of finite standard deviation σ > 0, and let 0 < η < 1.

First, suppose a postprocessor of V could reproduce M's conditional law for every input history. Write g(v) ∈ [−1,1] for its mean output. Gaussian smoothing would require E[g(y+N)] = ηy for every y ∈ (−1,1). The left side is a bounded real-analytic function of y. Equality on an open interval would extend to all real y, contradicting boundedness because ηy is unbounded. Thus no such fixed postprocessor exists.

Conversely, any postprocessor of M makes its output distribution an affine mixture of two fixed distributions with weights (1±ηy)/2. Its characteristic function is therefore affine in y. The conditional characteristic function of Y+N is exp(ity−σ²t²/2), which is not affine in y for t ≠ 0. Thus M cannot reproduce the full noisy-voltage channel either.

These are statements about single-time experiments indexed by the entire exogenous input history; postprocessors have no extra access to that history or shared hidden noise. They do not prevent an ordering for a particular task, approximate simulation, or equivalence under a restricted family of decisions. The limits σ = 0 or η = 0 are excluded. This is an application of standard statistical-experiment comparison, not a claim of originality.

### An analytic one-bit ordering for the current target

For h = 0, the one-bit comparison admits a sufficient condition without numerical solution of the RC posterior. For arbitrary γ,r > 0, the stationary telegraph filter has E[X_t | Y_t] = Y_t and E[Y_t²] = q. Hence, for B = sign(Y+N), independent N ~ Normal(0,1/s),

    ρ_RC = E[X_t B] = E[Y erf(√(s/2)Y)]
         < q √(2s/π),

where the strict inequality follows from erf(z) < 2z/√π for z > 0, symmetry, and nonzero variance of Y. The memory correlation is ρ_M = ηq. At equal modeled work, s = η atanh(η), so the memory's one-bit channel is strictly more informative about the **current** binary X whenever

    (2/π) atanh(η) ≤ η,       0 < η < 1.

The ratio atanh(η)/η is strictly increasing from 1 to infinity, so this sufficient condition holds for 0 < η ≤ η₀, where η₀ is the unique root of atanh(η₀)/η₀ = π/2, approximately 0.882252. In particular, the η = 0.5 example is covered. The strict ordering follows even at the root because the error-function bound is strict. For η > η₀ this argument is inconclusive; it does not say the RC sign is better. The result concerns the prescribed zero-threshold RC readout, not all possible one-bit encoders or the full analog voltage, and assumes the same ideal-work and omitted-cost boundaries.

The opposite ordering does occur at sufficiently high modeled work. As η → 1⁻, equal-work matching makes s = η atanh(η) → ∞, so dominated convergence gives ρ_RC → E|Y|, while ρ_M → q = E[Y²]. For a nondegenerate stationary telegraph filter, 0 < |Y| < 1 with positive probability, hence E|Y| > E[Y²]. By continuity, the RC sign channel is strictly more informative about the current target for η sufficiently close to 1. Combined with the small-η condition, this proves that at least one equal-work ordering reversal exists for every fixed γ,r > 0. It does not prove a unique crossing or locate it. The high-work limit is an ideal unbounded-resource limit and need not be physically attainable.

At fixed γ,r and equal work, the common f_h² factor cancels in the ordering for any finite h. The RC affine score is higher exactly when

    (1−qη²) atanh(η) > η.

Different task horizons can still change the preferred response rate if γ is also optimized; that is a separate design problem. This comparison fixes γ and is not evidence of a general horizon-independent ranking.

The threshold has a complete ordering for this fixed-rate, affine-RC versus one-bit-memory comparison. Set

    q_crit(η) = [atanh(η)−η]/[η² atanh(η)],        0 < η < 1.

Then the RC score is larger exactly when q < q_crit(η); memory is larger when q > q_crit(η). The function q_crit increases strictly from 1/3 to 1. To see this, put x = η² and express the quotient as the weighted mean of (2n+1)/(2n+3), n ≥ 0, with positive weights proportional to xⁿ/(2n+1). Increasing x strictly shifts this distribution toward larger n, and these averaged values strictly increase with n. The endpoint limits follow from the series at zero and divergence of atanh(η) at one.

Consequently, when q ≤ 1/3 the RC affine score is strictly higher at every positive finite matched work budget. When 1/3 < q < 1, memory is strictly better at sufficiently low work and RC is strictly better at sufficiently high work, with **exactly one** tie between them. Indeed W/θ = rqη atanh(η) strictly increases with η from zero to infinity. For r = γ = 1 s⁻¹, q = 1/2 and the tie occurs at η ≈ 0.92258, corresponding to W/θ ≈ 0.74089 s⁻¹. These are scores for a specified target and decoder class, not a channel dominance claim, a result for the sign comparator, or a complete implementation-energy comparison. The high-work regime may be excluded by physical constraints.

The same result can be read in the other direction. Fix a positive normalized work rate b = W/(θr), and vary the common response ratio q = γ/(γ+r), adjusting η so that qη atanh(η) = b. The coupling η decreases strictly as q increases, while q_crit(η) also decreases; therefore q crosses q_crit exactly once. At the crossover the coupling is the unique solution of

    atanh(η)/η − 1 = b,
    q = b/[η atanh(η)].

The first left-hand side is strictly increasing from zero to infinity. Below the resulting q, RC has the higher affine score; above it, memory does. For b = 0.14 the crossover is η ≈ 0.57652, q ≈ 0.36949, or γ/r ≈ 0.58601. This analytically explains the change of ordering between the two rates in the example below; it does not optimize either architecture over rates. As before, the comparison holds for every finite delay h only because the same positive target-dependent factor multiplies both scores at a fixed common rate. The low-q limit requires η → 1 and unbounded s; physical design limits can remove the crossover from the admissible range.

### A task-dependent response-rate comparison

To make that distinction concrete, keep the **same** telegraph input with r = 1 s⁻¹, the same ideal work budget W/θ = 0.14 s⁻¹ and the same current-state observation rules, but allow a choice between two response rates. At each rate choose s and η to saturate the respective ideal work budget. The following are normalized capacities; the RC decoder is affine and the binary-memory decoder is optimal for its single bit.

| Response rate | RC, h = 0 | RC, h = 3 s | Memory, h = 0 | Memory, h = 3 s |
| ---: | ---: | ---: | ---: | ---: |
| γ = 0.2 s⁻¹ | 0.02047 | 0.03445 | 0.01725 | 0.02903 |
| γ = 2 s⁻¹ | 0.08187 | 0.00171 | 0.08690 | 0.00181 |

At h = 0 the faster response wins within each substrate; at h = 3 s the slower response wins. The associated matched parameters are s = 0.84 and η ≈ 0.78796 for γ = 0.2, and s = 0.21 and η ≈ 0.44217 for γ = 2. The mechanism is the balance between responsiveness to recent inputs and retention of older ones, with coupling adjusted to the same modeled work budget. This comparison selects only between **two stipulated rates**; it does not locate the global optimum over γ or include full implementation costs. The input generation, decoder access and physical design constraints must still be specified for a real design decision.

### An array of binary memories approaches the RC observation

The single-bit limitation is substantive. Consider N copies of the direct binary memory, each driven by the same exogenous telegraph history X with common response rate γ and coupling η_N. Conditional on the **entire** input history, their transition noises and stationary remote-past initializations are independent. Let Y be the normalized noise-free RC filter driven by that history. Each bit has conditional mean η_N Y.

Choose η_N ∈ (0,1) to keep the sum of the ideal memory input-work rates equal to that of an RC element with signal scale s > 0:

    Nη_N atanh(η_N) = s,
    W_array/θ = rq Nη_N atanh(η_N) = rq s = W_RC/θ.

The sum is over the ideal memory energy terms; the physical input generator and couplings are still excluded. For the delayed binary target, each bit has covariance η_N f_h with the target. Each has variance 1, while distinct bits have covariance η_N²q because they share the input history. An affine decoder of the sum therefore has exact capacity

    C_array,aff = Nη_N² f_h²/[1+(N−1)η_N²q].

Since Nη_N² → s, this tends to f_h²/(q+1/s), exactly the affine RC capacity at the same γ, target and modeled work. For example, at q = f₀ = 1/2 and s = 1, the array capacities for N = 1, 10, 100 are approximately 0.17370, 0.16844 and 0.16685; the RC value is 1/6. This is an exact finite-N second-moment calculation and a limiting result, not a claim that every finite array has the same behavior as the RC element.

The finite-array ordering is also determined by the q_crit function above. For f_h > 0, the array's affine score exceeds the RC affine score exactly when q > q_crit(η_N). The coupling η_N decreases strictly with N, so q_crit(η_N) decreases toward 1/3. Thus for q ≤ 1/3 every finite array has a lower affine score; for q ≥ q_crit(η_1) every finite array has a higher score except for equality at N = 1 on the boundary. At intermediate q, the sign can cross at most once as N increases, from RC-favored to array-favored. Equality requires an integer N to land exactly on the threshold. These statements compare affine scores, not the full output channels or resource requirements.

The approach to the common limit need not be monotone. At q = f₀ = 0.4 and s = 1, the array's affine scores for N = 1, 2, 3, 10 are approximately 0.11117, 0.11502, 0.11525 and 0.11476; the RC score is about 0.11429. More generally, as N → ∞,

    C_array,aff − C_RC,aff = f_h²s²(q−1/3)/[N(1+sq)²] + O(N⁻²).

The expansion concerns fixed q,s,h; it does not establish finite-N monotonicity or the optimal nonlinear ranking.

There is also a conditional distributional limit. Given the input history, the bits are independent with mean η_NY. For T_N = N^(-1/2)ΣM_i, Nη_N² → s and the conditional characteristic functions converge to those of √sY+G, where G is standard Gaussian independent of the history. This is the RC voltage Y plus its independent thermal Gaussian noise, scaled by √s. The **full input–target–observation weak law** therefore approaches the RC one for any fixed history-measurable target. The complete vector of bits contains no more information about the input history than their sum: conditional on that sum, all bit permutations have equal probability independently of the history. Raw total-variation convergence cannot hold because the finite-N sum is discrete and the Gaussian limit is continuous; weak convergence alone also does not establish convergence of optimal nonlinear estimation scores. The exact affine-capacity limit above requires neither claim.

For a bounded history-measurable target, a local-limit argument strengthens this to convergence of optimal squared-error performance. Add independent uniform jitter on [−1/√N,1/√N) to T_N. Its disjoint cells recover T_N almost surely, so this randomized output is decision-equivalent to the count. Conditional on Y = y ∈ [−1,1], the count is binomial with success probability (1+η_Ny)/2. Stirling's formula gives its local Gaussian approximation uniformly for bounded output and all y: the exponential tilt of the unbiased binomial mass is exp[t√Nη_Ny−Nη_N²y²/2+o(1)], uniformly for bounded t and |y| ≤ 1. Uniform binomial tail bounds handle the remaining output range. Consequently the jittered conditional densities converge in L¹, uniformly in y, to those of Normal(√s y,1). Integrating over input histories gives total-variation convergence of the **jittered** joint target–observation laws; bounded-target squared-loss Bayes risks converge after clipping decoders. Thus unrestricted current-observation capacities converge too, for the bounded binary targets considered here. This is a local-limit argument, not a consequence of weak convergence alone; compare the standard [local de Moivre–Laplace limit](https://math.mit.edu/~sheffield/2016175/Lecture8.pdf); the bounded tilt and uniform-tail steps above specialize it to this array.

The Gaussian correspondence also preserves the noise **correlations** at any fixed finite collection of times. For t ≥ v, the conditional mean dynamics of one bit give

    E[M_t | M_v,X] = e^(−γ(t−v))M_v + η_Nγ∫ᵥᵗ e^(−γ(t−w))X_w dw,
    Cov(M_t,M_v | X) = e^(−γ(t−v))[1−η_N²Y_v²].

Conditional independence across memory trajectories and the multivariate central limit theorem therefore imply that the centered sums at any fixed times converge jointly to a zero-mean Gaussian vector with covariance e^(−γ|t−v|), independent of the input history. Adding the means gives the same finite-dimensional limit as the scaled RC voltage √sY plus its unit-variance stationary thermal Ornstein–Uhlenbeck fluctuation. This is a finite-dimensional weak limit under the fixed exogenous input law. It does not by itself prove path-space convergence, convergence of adaptive closed-loop decisions, or matching joint work distributions.

The shared behavior does not imply equivalent implementation resources. The total mean bit-flip rate is Nγ(1−η_N²q)/2 ∼ Nγ/2 and diverges, even though the modeled mean input-work rate stays fixed. The number of states, physical couplings, switch and readout costs, and full resource laws are not matched. This ideal array shows how expanding an architecture can change the single-bit comparison; it is not a finite-device equivalence or a claim of a novel central-limit phenomenon. Related resource and sampling issues arise in [Govern and ten Wolde's cellular-sensing analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC4267345/).

One restricted joint work law can nevertheless be related to the observation limit. Assign memory i the potential E_i = −θ atanh(η_N)XM_i. An input flip at time t_j causes ideal driving work ΔW_j = 2θ atanh(η_N)X_{t_j−}Σ_i M_i(t_j); simultaneous memory and input flips have probability zero. On every finite interval the telegraph input has finitely many jumps. Conditional on its full history those times are fixed, so the preceding multivariate limit at the jump times yields joint weak convergence of any fixed observation list and the total input-flip work to

    W_Φ = 2θ√s Σ_j X_{t_j−} T(t_j),

where T = √s V/A is the limiting scaled RC voltage. The same jumps arise from varying the RC **shifted potential** Φ(V,U) = C(V−U)²/2 with U = AX: its parameter-switch work at an input flip is ΔW_Φ = 2CA X_{t_j−}V(t_j). This matches the displayed limit since θs = CA².

This shifted-potential work is not the previously used capacitor-source work on each finite interval. Because U has finite variation and V is continuous, integration by parts gives

    W_electrical = C∫ U ∘ dV = W_Φ + C[U_tV_t−U_0V_0].

The boundary term has zero **mean change** in stationarity; independently, the exact finite-N formulas above give the common mean work rate θrqs. Their finite-time work distributions need not agree. The convergence is joint weak convergence for a finite horizon and fixed observation list, not path-space or total-variation convergence. It does not include energy required to create the common input, implement the switches, read the array or maintain the devices; nor does it match all heat or resource fluctuations. In particular, it does not remove the divergent flip-rate and state-count costs above.

This boundary distinction is quantitatively controlled at fixed parameters. Let B_T = C(U_TV_T−U_0V_0). Because |U| = A and the stationary voltage has second moment A²q+θ/C,

    E[B_T²] ≤ 4θ²(s²q+s),
    Pr(|W_electrical/T−W_Φ/T| > δ) ≤ 4θ²(s²q+s)/(δ²T²),   δ > 0.

The first bound uses (a−b)² ≤ 2(a²+b²); the second uses Markov's inequality. Thus their time-averaged **difference** tends to zero in L² as T → ∞, without assuming independent endpoints. It does not show that either individual work rate concentrates, and the bound is not uniform if the circuit parameters vary with T.

The energy boundary likewise matters for heat. The array's endpoint energy Σ_iE_i converges jointly to −CUV, whereas the physical RC capacitor energy is CV²/2. Using ΔE = W−Q separately for each ideal model, the limiting array heat is W_Φ+CΔ(UV) = W_electrical, while the RC resistor heat is W_electrical−Δ(CV²/2). They differ by the capacitor's endpoint-energy change on a finite interval. These are net ideal heat definitions for the declared boundaries, not statements about the implementation energy of real memory cells or readout circuits.

The joint weak limit does preserve some finite-horizon **signed-work** budget decisions. For a horizon of length T > 0, the input flip count K is Poisson with mean rT/2. When K = 0, W_Φ = 0. Conditional on any input history with K ≥ 1, W_Φ is a nondegenerate Gaussian: distinct switch times give a strictly positive-definite thermal OU covariance, and the work has nonzero coefficients. Thus its only atom is at zero, with probability e^(−rT/2). For every threshold w ≠ 0, weak convergence implies

    Pr(W_array ≤ w) → Pr(W_Φ ≤ w).

Likewise, for any bounded continuous function g of a fixed list of observations, E[g 1{W_array ≤ w}] converges to the corresponding RC shifted-work quantity. At w = 0 the limit has an atom, so unconditional weak convergence alone does not justify this conclusion. Here the stronger input-conditioned argument does: on K = 0 both works are exactly zero for every N, while on K ≥ 1 the conditional Gaussian limit has no zero atom. Conditional convergence and bounded convergence then give the same probability and joint-observation limits at w = 0 as well. These are joint behavior–resource comparisons under the **same shifted-work convention**, not statements about electrical source work or a nonnegative implementation-energy budget. No adaptive-interaction or finite-N error bound follows from this argument.

### A delayed task reverses the ideal-family comparison

The global current-target comparison below does not extend to all delays. In fact, for a sufficiently old target, one ideal RC design with an affine decoder can outperform **every** single-bit direct-memory design, even if the latter has no work limit. Let u = rh > 0 and write the common target–filter covariance as

    f_h = ∫₀∞ γe^(−γv) e^(−r|h−v|) dv.

For v < h/2, the target-correlation factor is at most e^(−rh/2). For v ≥ h/2, the exponential density obeys γe^(−γv) ≤ 1/(ev) ≤ 2/(eh), and the integral of e^(−r|h−v|) over the whole real line is 2/r. Thus, uniformly over all γ > 0,

    f_h ≤ B(u) = e^(−u/2) + 4/(eu).

The memory observes one binary state, so its unrestricted capacity is η²f_h² ≤ B(u)² for all rates and 0 ≤ η < 1. This upper bound even permits unlimited ideal memory work.

For a concrete shared input, set u = 10 and allow modeled input-source work W = 3θr. Choose the RC rate γ = r/20, giving q = 1/21 and s = 63. Direct evaluation yields

    f_h = (e^(−1/2)−e^(−10))/19 + e^(−1/2)/21 ≈ 0.060803,
    C_RC,aff = f_h²/(q+1/s) ≈ 0.05823,
    C_memory ≤ B(10)² ≈ 0.02369.

The RC affine decoder therefore beats every single-state binary-memory decoder in this ideal family, even before using nonlinear voltage decoding. A conservative check is B(10) < 0.16, f_h > 0.06 and q+1/s = 4/63, which already separates the scores.

This reversal occurs for sufficiently long delays at **every fixed positive work budget** b = W/(θr), not just the numerical example. For u ≥ 1 choose γ = 1/h and s = b/q, where q = 1/(1+u). Restricting the convolution to h−1/r ≤ v ≤ h+1/r gives

    f_h ≥ 2(1−e^(−1))e^(−1−1/u)/u,
    C_RC,aff ≥ [2(1−e^(−1))e^(−1−1/u)/u]² (1+u)/(1+1/b).

This lower bound is Θ(1/u), whereas B(u)² is O(1/u²). Consequently a finite threshold u₀(b) exists beyond which that RC design is strictly better than every one-bit direct-memory design. The bound is sufficient and does not locate the crossover or assert uniqueness. It contrasts with the earlier current-target result, where a finite-rate memory beats the whole single-voltage RC family even with nonlinear decoding. The long-delay construction requires γ → 0 and s → ∞ as h increases; bounded components, observation, control and complete physical work can change the conclusion. No claim is made about memory architectures with multiple states, additional observations, or physical devices generally.

The two global comparisons also imply at least one task-horizon crossover. For fixed b > 0, let V_RC(h) and V_M(h) be the supremal capacities over the respective admissible ideal families, using unrestricted decoding of the single observed voltage or memory bit. Every decoder may be clipped to [−1,1] without increasing its squared loss. For two horizons h,h′, the loss of any such decoder changes by at most 4 when X_{t−h} and X_{t−h′} differ, and by zero otherwise. The telegraph process gives

    |V_S(h)−V_S(h′)| ≤ 2[1−e^(−r|h−h′|)],    S ∈ {RC,M}.

The bound is uniform over all admissible designs and decoders, so it persists after taking their suprema. Both value functions are therefore continuous. At h = 0 the memory value is strictly higher; for all sufficiently large h the RC value is strictly higher. The intermediate-value theorem guarantees at least one finite h* > 0 at which V_RC(h*) = V_M(h*). Each design and decoder may be chosen for its known horizon; an unknown-horizon task is different. This does not prove a unique crossover, give its location, or require either supremum to be attained. The same unequal observation alphabets and incomplete ideal-work boundary apply throughout.

#### Effect of a bounded RC signal scale

The preceding long-delay advantage depends on increasing the RC coupling s = A²C/θ without bound. To see the effect of excluding that limit, impose 0 < s ≤ s_max < ∞ while retaining the same positive ideal-work budget b and allowing arbitrary positive rates. For any affine RC decoder,

    C_RC,aff = f_h²/(q+1/s) ≤ s_max B(u)² = O(u⁻²).

Conversely, for u ≥ 1 take γ = 1/h and s = s_max. Its normalized work is qs_max = s_max/(1+u), which is within any fixed b > 0 once u is large enough. The convolution lower bound above gives f_h ≥ c/u with c = 2(1−e⁻¹)e⁻² > 0; since q ≤ 1, this design has C_RC,aff ≥ c²/[u²(1+1/s_max)]. Hence the optimized **affine** RC score is Θ(u⁻²) under this additional constraint.

The optimized one-bit memory score is also Θ(u⁻²): its universal upper bound is B(u)², while γ = 1/h and η = 1/2 give at least c²/(4u²), with normalized work qη atanh(η) ≤ b for sufficiently large u. Therefore the previous difference in asymptotic powers no longer proves an RC advantage.

The RC upper bound can in fact be extended to **unrestricted nonlinear decoding**. Condition on the delayed target Z = X_{t−h} being ±1. Couple the two telegraph histories separately forward and backward from the target time until they meet, then let them evolve together. Reversibility and the Markov property give independent meeting times T_f,T_b ~ Exp(r). In the convolution over elapsed time v from t, the histories can differ only on (h−T_f,h+T_b) ∩ [0,∞). Let L be the integral of γe^(−γv) over that interval. The coupled filtered voltages differ by at most 2L.

When T_f < h/2, the interval begins at v > h/2, so γe^(−γv) ≤ 2/(eh) and L ≤ 2(T_f+T_b)/(eh). Otherwise L ≤ 1. Since E[(T_f+T_b)²] = 6/r², uniformly over γ,

    E[L²] ≤ e^(−u/2) + 24/(e²u²).

The same Gaussian-mixture KL argument used for the current target bounds each directed divergence by 2s E[L²]. With F(C) ≤ J/4 and F(C) ≥ C, this yields

    C_RC,Bayes ≤ s_max [e^(−u/2) + 24/(e²u²)] = O(u⁻²).

The affine lower bound is available to a nonlinear decoder, so its optimized capacity is also Θ(u⁻²). It does not by itself decide which constrained architecture has the larger constant or model the physical origin and cost of s_max. It shows that the ideal parameter range is essential to the earlier scaling-based conclusion.

One conservative constrained ranking does follow. The nonlinear bound gives lim sup_{u→∞} u² C_RC,Bayes ≤ 24s_max/e² uniformly over RC rates and feasible couplings. For memory, choose γ = 1/h and any fixed 0 < η < 1. Its modeled work qη atanh(η) tends to zero, and changing variables in the convolution shows uf_h → 2/e; hence u² C_M → 4η²/e². If s_max < 1/6, choose η with η² > 6s_max. For every fixed b > 0 and all sufficiently large finite u, that feasible memory design then beats **every** constrained single-voltage RC design, including its optimal nonlinear decoder. For example, s_max = 0.1 permits η = 0.9. This sufficient condition is not claimed sharp; it gives no conclusion for s_max ≥ 1/6, and it still omits complete source, observation and implementation costs.

### Optimizing response rate under the ideal work budget

The full positive response-rate family admits a limited analytical conclusion. Fix r > 0, h ≥ 0 and a positive modeled mean work budget W. Set w = W/θ, b = w/r > 0 and q = γ/(γ+r). For each γ > 0, both models maximize their stated scores by using the budget, so

    s = b/q,    η atanh(η) = b/q,
    C_RC(h;γ) = f_h²/[q(1+1/b)],    C_M(h;γ) = η²f_h².

The RC score is for an affine decoder; the binary memory score is optimal for its current bit. At h = 0, f₀ = q. The RC score q b/(1+b) increases strictly with γ. For memory, η decreases as γ and q increase, while ηq = b/atanh(η) increases; its score also increases strictly. Each approaches a finite supremum as γ → ∞, with no finite optimizer in this ideal family. Infinite speed is a limiting design, not a physical implementation.

Comparing those suprema gives a sharper architecture-level statement **within this ideal family**. If η∞ atanh(η∞) = b, then

    sup_γ C_RC(0;γ) = b/(1+b) < η∞² = sup_γ C_M(0;γ).

The strict inequality follows from atanh(η) < η/(1−η²) for 0 < η < 1, obtainable by integrating 1/(1−t²) over 0 ≤ t ≤ η. Thus the binary-memory supremum is higher than the affine-RC supremum at every positive work budget when either model may choose any positive rate. This is a comparison of two **unattained suprema**, not a finite design or a comparison against the optimal nonlinear voltage decoder. A finite switching-rate or component constraint changes the admissible families and can change the ordering; the source, observation and control exclusions also remain.

There is also a precise nonlinear comparison **at the infinite-rate limit**, without assuming the voltage is decoded affinely. As γ → ∞, the signal component Y approaches X in mean square: E[(Y−X)²] = 1−q → 0. At the same matched work, normalized thermal noise has variance q/b → 1/b. Thus the limiting voltage channel is U = X+N with N ~ Normal(0,1/b), independent of the fair binary X. Its Bayes posterior is m(U) = tanh(bU), and its optimal current-target capacity is E[m²]. The finite-γ Bayes capacities converge to this value: the conditional voltage densities converge in L¹ after convolution with the nondegenerate Gaussian, and the target and squared-error loss are bounded.

Surprisingly, even this nonlinear limiting capacity is strictly below the memory limit η∞². Define F(v) = √v atanh(√v) on 0 ≤ v < 1. Its power series F(v) = Σ_{n≥0} vⁿ⁺¹/(2n+1) is strictly convex. Since atanh(m) = bU and m = E[X|U],

    E[F(m²)] = E[m atanh(m)] = b E[XU] = b = F(η∞²).

Strict Jensen inequality yields F(E[m²]) < F(η∞²), because m² is nonconstant for finite b > 0; F is strictly increasing, so E[m²] < η∞². For b = 0.14, numerical Gaussian quadrature gives approximately 0.12383 versus 0.13353. This calculation compares the **two infinite-speed limits** for the current target and the stated matched input-source-work boundary. It does not prove that finite-rate nonlinear RC scores are bounded by their infinite-rate limit, nor that a physical binary memory wins once complete energy and readout costs are counted.

#### A nonlinear bound over all response rates

The common current-target model permits a stronger comparison without assuming that the nonlinear RC capacity is monotone in γ. Let P₊ and P₋ be the conditional laws of the normalized noisy RC voltage given X_t = +1 and −1, respectively, and let m be its posterior mean of X_t. With natural logarithms, the two directed KL divergences obey

    E[m atanh(m)] = [D(P₊ || P₋) + D(P₋ || P₊)]/4.

To bound them, run two **backward** stationary telegraph histories started in opposite current states. The symmetric telegraph process is reversible. Couple the histories independently while opposite and together after their first meeting. The meeting time T is exponential with rate r, and the corresponding filtered signals satisfy |Y₊−Y₋| = 2(1−e^(−γT)). Therefore

    E[(Y₊−Y₋)²] = 8γ²/[(r+γ)(r+2γ)] = 8q²/(1+q).

Conditional on these coupled signal values, each observation is Gaussian with variance 1/s. Joint convexity of KL divergence, or equivalently data processing after including the coupling as a latent variable, bounds each directed divergence by s E[(Y₊−Y₋)²]/2 = 4bq/(1+q). Jensen's inequality for the F above then gives

    F(C_RC,Bayes(0;γ)) ≤ E[m atanh(m)] ≤ 2bq/(1+q) < b.

In particular, the nonlinear RC capacity tends to zero as q → 0 and is strictly below η∞² for every finite γ. Its capacity is continuous for q ∈ (0,1]: couple the filtered signals continuously in γ and use continuity of their Gaussian convolutions in total variation; bounded squared loss makes the optimal risk continuous. At q = 1 the Gaussian limit above is also strictly below η∞². Compactness now gives a **strict uniform gap** between the supremum of all single-voltage nonlinear RC capacities and η∞². Since the memory capacity approaches η∞² as its rate increases, some finite-rate memory design has higher current-target capacity than **every** RC design in this unconstrained ideal-work family.

This conclusion is conditional on the same stationary symmetric telegraph input, independent ideal thermal noise, fixed positive mean input-source work budget, a single current observation, freely adjustable rates and coupling, and omitted source, measurement, control and memory-implementation costs. It is not a comparison of finite-rate matched architectures, nor a practical cross-substrate energy ranking. Joint convexity and data processing are standard; see [Polyanskiy and Wu's MIT information-theory notes](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/pages/lecture-notes/). The particular model comparison above is a research derivation, with no originality claim and no exhaustive prior-art review.

The bound also gives a constructive certificate for a **specified** RC response rate. Let q_R be the RC response ratio and q_M the memory response ratio. Choose η_M from q_Mη_M atanh(η_M) = b. Since F is increasing, memory certainly beats the optimal single-voltage RC decoder whenever

    (q_Mη_M) atanh(q_Mη_M) > 2bq_R/(1+q_R).

For b = 0.14, q_R = 0.5 and q_M = 0.7, the RC capacity is at most approximately 0.090448, while η_M ≈ 0.432265 gives memory capacity approximately 0.091558. The corresponding rates are γ_R/r = 1 and γ_M/r = 7/3. This deliberately conservative certificate uses different finite rates, the same ideal mean work, and no numerical approximation to the RC posterior. It does not provide the particular finite memory rate that beats **all** RC rates; that existence result used compactness above.

The strict comparison can be verified without relying on rounded roots. The series for F gives F(0.091) > 0.091 + 0.091²/3 > 7/75 = 2bq_R/(1+q_R), so the RC capacity is below 0.091. For x = 0.431², the same series gives F(x) ≤ x+x²/3+x³/[5(1−x)] < 0.2. Thus η_M > 0.431, and its capacity exceeds (0.7 × 0.431)² > 0.091.

For every fixed h > 0, both scores tend to zero as γ → 0⁺ and have finite positive limits as γ → ∞. Let η∞ be the solution of η∞ atanh(η∞) = b. As γ → ∞, q = 1−r/γ+O(γ⁻²), while f_h = exp(−rh)[1+r/γ+O(γ⁻²)] up to an exponentially small term. The memory coupling has η = η∞ + [r b/(γF'(η∞))]+O(γ⁻²), where F(η)=η atanh(η) and F' > 0. Hence each score exceeds its own infinite-speed limit for sufficiently large finite γ. Continuity then implies that each has at least one finite positive global maximizer. This argument does not establish uniqueness or identify the maximizing rate.

The conclusion assumes the same ideal work budget and allows arbitrarily large or small γ with no component, switching-rate, observation or control constraints. In particular the memory's mean flip rate can grow without bound as γ grows. It does not establish the optimum for an unrestricted nonlinear RC decoder or for a real device.

#### Adding a finite memory-switching budget

For the binary-memory family, impose in addition J_M ≤ J_max, where J_max > 0 is a bound on the **mean** memory-flip rate. Keep r > 0 and W > 0 fixed. At any fixed γ, increasing η improves the score and decreases J_M, so saturating the modeled work budget remains optimal for both requirements. On that work-saturated curve,

    J_M(γ) = γ[1−qη²]/2,    η atanh(η) = b/q.

This rate increases strictly from zero to infinity as γ runs from 0⁺ to infinity. Consequently there is exactly one finite γ_J with J_M(γ_J) = J_max. For the current target h = 0, where the work-saturated capacity increases strictly with γ, γ_J is the unique optimal response rate within this two-budget ideal family. If J_max = 0 there is no admissible positive γ; if W = 0 all the scores in this family vanish, so the uniqueness statement does not apply.

For the monotonicity check, put t(q) = qη(q)². Implicit differentiation of η atanh(η)=b/q gives 0 < t'(q) < η². Since J_M = rq(1−t)/[2(1−q)], its derivative has the sign of 1−t−q(1−q)t', which is greater than 1−q(2−q)η² > 0. Its limits follow from η → 1 as γ → 0⁺ and η → η∞ < 1 as γ → ∞.

For r = 1 s⁻¹, W/θ = 0.14 s⁻¹ and J_max = 0.2 s⁻¹, solving the equations gives γ_J ≈ 0.45443 s⁻¹, η ≈ 0.61917 and current-target capacity ≈ 0.03743. This replaces the earlier unattained infinite-speed optimum with a finite optimum **only inside the specified ideal memory family**. It does not account for peak switching, controller work beyond the assigned signal term, readout, or physical component limits. The past-target case requires a separate analysis.

For a fixed h > 0, a global maximum also exists on the feasible interval (0,γ_J]: the work-saturated score is continuous, tends to zero as γ → 0⁺, and is positive at feasible finite γ. An interior maximizer must satisfy

    (∂f_h/∂γ)/f_h = br/[γ²η F'(η)],

with F(η) = η atanh(η); this follows by differentiating η²f_h² while F(η)=b/q. The endpoint γ_J is another candidate. No uniqueness or closed-form optimum follows from this condition.

For the same budgets and h = 3 s, the computed score at γ_J is about 0.02426. A feasible γ = 0.2 s⁻¹ has J_M ≈ 0.08965 s⁻¹ and score ≈ 0.02903. These numerical values indicate that the endpoint is not optimal for this past-target example, unlike for h = 0; therefore the maximum lies in the interior if the displayed inequalities are exact. This is a numerical comparison of candidates, not a certified error bound or a proof of a unique optimum.

For a reproducible numerical check, run `python3 04_Experiments/delayed_benchmark.py`. It checks the response kernel against midpoint integration, the binary memory's current correlation against a four-state stationary master equation in exact rational arithmetic, and the two illustrative ordering reversals. The integration and logarithms use floating point; this checks the formulas, not the physical implementations or all parameter values.

### What the abstraction results do and do not certify

The examples compare specific task losses and explicitly modeled mean work. They do not supply a common, close joint behavior–resource law or a matched family of all protocols, so the repository's total-variation and achievable-region guarantees cannot be invoked to certify the entire physical comparison. Moreover, the continuous voltage and binary output laws are mutually singular at positive temperature. A physical uncertainty analysis would need justified bounds on task loss and work for each implementation and a policy correspondence; no arbitrary numerical error bars are assumed here.

### Decision under declared uncertainty

For a comparison of two **fixed candidate designs**, suppose independently justified deterministic bounds give L_i ∈ [L̂_i−ε_i,L̂_i+ε_i] for their expected losses and W_i ∈ [Ŵ_i−ζ_i,Ŵ_i+ζ_i] for their modeled mean work rates. Here the hats are predictions, not necessarily unbiased estimates, and all intervals share the same task and chosen accounting boundary. At budget B:

- Candidate i is guaranteed feasible if Ŵ_i+ζ_i ≤ B, and guaranteed infeasible if Ŵ_i−ζ_i > B. Otherwise feasibility is unresolved by these bounds.
- If both are guaranteed feasible and L̂_1+ε_1 < L̂_2−ε_2, candidate 1 has lower loss for all values within the intervals. This conclusion concerns these two candidates only, not all architectures.

In the first illustrative example above, memory's predicted capacity advantage is about 0.0021275, so equal absolute loss-error bounds ε must satisfy 2ε < 0.0021275 to certify that ordering under these interval assumptions. In the second, the RC advantage is about 0.0070090 and the analogous condition is 2ε < 0.0070090. No such error bounds have been established for the physical models. Both examples set nominal work exactly equal to the nominal budget; any positive symmetric work uncertainty then prevents guaranteed feasibility at that same budget. This is a direct example of the [budget-slack issue](Approximate%20achievable%20regions.md), not a calculation of experimental error.

These interval tests only apply to the reported mean work and loss. They neither bound peak power or budget-violation probability nor cover unspecified omitted costs. Different designs may have correlated uncertainty, and tighter joint bounds may improve a decision; the simple sufficient tests above do not assume or exploit such correlations.
