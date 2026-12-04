# Autonomous refresh lower bounds and thermodynamically accounted pulse access

30 November 2026 UTC. Baseline a7d2a22. Author derivations; separate referee and novelty review pending. Advances T2 and T4 of the [project targets](../00_Research_Vision/Project%20goal%20and%20targets.md), and resolves one explicit pulse-accounting model left open in the rare-observation review. The results are restricted to declared finite CTMCs and compensated/readout-channel accounting. No claim about all clocks or physical computers.

## 1. T2: constant classification gap with autonomous exponential refresh

The scheduled lower bound in [Quantitative interface continuation](Quantitative%20interface%20continuation.md) §3 required a driven phase clock. Here a different construction uses a passive randomly refreshed phase, a binary root symbol and the independent exponential-age readers of S23/S27. Neither phase nor sample ages are available to the decoder.

Fix odd n≥3. In A retain an n-sign tuple uniformly distributed on product +1 tuples, plus an independent replica bit; in B retain an independent uniform n-sign tuple. Redraw the entire tuple and replica (where present) at independent rate κ=1, including null redraws. Independently refresh phase H uniformly on {1,...,n} at rate g. Both processes are stationary irreducible and reciprocal, with uniform state weights and flat energies. Let Y_t be the sign at the current phase. Conditional on the phase and tuple-redraw histories, the joint law of any at most n−1 Y samples is identical, since any proper subset of each tuple is uniform and repeats reuse a sign. This also holds for all lags.

Adjoin the same independent fair telegraph X (decay r=1) and compensated thermal memory M in both models, with refresh rate γ and alignment η. Root symbol Z=MY is a label of the device state, unchanged by jumps of X itself. The mixed laws with X_0 through order n−1 agree. In particular the root pair law and all upstream mean costs match. There are 4n2^n full upstream states per model.

Attach N=256n² independent binary thermal readers with alignment β=1/2 and common refresh rate λ. Set (rates expressed in the unit r=1)

    T=1/32, λ=32 ceil(log_2(16N)), g=N λ,
    γ=64N, η=1−1/(64N).

At observation time the independent ages S_j have law Exp(λ). The actual decoder sees the N signs only. Consider auxiliary ideal signs V'_j made using the same ages, phase process and independent binary channel noise as the real V_j, but replacing each upstream sample by X_0 times the current tuple entry at that sampled phase. Conditional on X_0 and the current tuple, define μ=X_0 sum_i Y_i/n (Y_i denotes the current tuple's entry, not the dynamic symbol). Their conditional mean is βμ. The uniform refresh phase generator is g(Π−I), Π uniform averaging. Thus for two fixed ages the ideal noisy signs have covariance β²(1−μ²) exp(−g|S_i−S_j|). The absolute difference of two independent Exp(λ) variables has law Exp(λ). Hence the conditional variance of the ideal sample mean is at most

    1/N + β² λ/(λ+g) ≤ 1/N+1/(1+N) < 2/N.

The possible μ values form a grid with spacing 2/n. Round the mean of the actual signs divided by β to the nearest grid point (fix an arbitrary tie rule). For ideal signs Chebyshev gives probability of rounding incorrectly at most (2/N)/(β/n)²=1/32, uniformly in the tuple and X_0.

The actual signs equal their ideal counterparts unless at least one of these events occurs:
- max_j S_j>T: probability ≤N exp(−λT)≤1/16;
- a tuple redraw or X flip in [−T,0]: probability ≤(κ+r/2)T=3/64;
- M at some sampled time differs from X at that time: probability ≤N(1−γη/(1+γ))/2=N/(1+64N)<1/64, using stationary correlation and independence of the ages.

The first bound uses ceil(log_2(16N))≥ln(16N). No conditional independence of actual sample signs is asserted. Thus the total rounding error probability is at most 5/32. From the rounded grid value infer the number of negative signs in the masked tuple and take its parity. In A this equals X_0 because n is odd and the unmasked tuple has product +1. Therefore R_A≤5/32.

In B, for every age vector all odd Y-product moments vanish by global sign symmetry of its entire trajectory; for even sample subsets, joint sign symmetry of (X,M) makes E[X_0 product M]=0. Independence of the two processes and channel noises gives E[X_0 product_{j∈S} V_j]=0 for every subset S, including the empty subset. The binary Fourier expansion implies X_0 independent of the reader tuple, so R_B=1/2. Consequently

    R_B−R_A ≥ 11/32.

This is a fixed positive gap for every odd n, with all lower mixed laws matched at every lag, in the actual autonomous exponential-refresh model, not a scheduled or age-aware decoder. It does not require that all n distinct tuple entries be observed simultaneously. The decoder estimates a scalar mean to within 1/n and extracts its parity.

Accounting: phase activity g(1−1/n), tuple redraw activity 1−2^(−n), both zero intrinsic work. Upstream M work is θ γη atanh(η)/(1+γ) ≤ θ atanh(η)=O(θ log n) by S16 (θ=k_BT); M activity γ(1−η E[XM])/2≤γ. Added reader work per reader is θ λ β atanh(β)(1−P_Z(λ)), at most 2θ λ β atanh(β), since P_Z is a normalized sign correlation; activity ≤λ. All costs of A and B match by pair-law agreement. Total modeled work O(θ n² log n), total modeled activity O(n² log n), B=Nβ²=64n², and max-age exceeds the fixed window T only with the stated small probability. The full bank has 2^N configurations; fabrication, physical decoder and input maintenance are not priced. Increasing passive phase kinetics is a resource even with zero intrinsic dissipation; all downstream loading is compensated and charged. T2 now has a fixed-tolerance autonomous lower family; the O(n²) sufficient coupling versus O(n) general necessary coupling for fixed accuracy is NOT a matching order bound. No fixed cap or hardware-size result.

## 2. T4: when coupling can be priced in work units

For a compensated binary reader of a stationary fair binary root Z, S16 gives exactly

    W_j/θ = λ_j β_j atanh(β_j) [1−P_Z(λ_j)],
    P_Z(λ)=integral_0^∞ λ exp(−λt) E[Z_0 Z_t] dt.

Assume the common root's sign autocorrelation obeys E[Z_0 Z_t]≤exp(−gt), g>0. For example this follows from the spectral expansion of a stationary reversible finite chain with spectral gap ≥g and fair sign label. Reversibility is not otherwise required if the envelope is separately known. Since β atanh β≥β²,

    W_bank/θ ≥ Σ_j β_j² λ_j g/(λ_j+g).

If every reader has λ_j≥λ_min>0, the S27 coupling budget B=Σ β_j² consequently satisfies

    B ≤ (1/g+1/λ_min) W_bank/θ.

This gives a work-priced sufficient abstraction order by substituting the right side for B in S27, or in T1 when the autonomous input assumptions there also hold. Conversely a fixed risk or TV gap ε between order-k-matched roots requires B≥b_k(ε), where b_k is the unique positive solution of Σ_{m>k} b^m/m!=ε²; hence W_bank≥θ b_k(ε)/(1/g+1/λ_min). This is a conservative mean incremental work bound, not a universal dissipation law. If the two roots share mixed laws of order≥2 their readout work is identical. Otherwise apply the assumed envelope to each root whose work is being bounded. The lower refresh limit is an explicit engineering condition, not inferred from a mere upper bound on latency or mean work.

No universal conversion of coupling alone to stationary dissipation exists: even for a fixed fair telegraph root with gap g, a single fixed β∈(0,1) reader has W/θ=λ β atanh(β)g/(λ+g)→0 as λ→0. Or a fixed reader coupled to increasingly slow roots dissipates arbitrarily little. The design energy scale J=θ atanh β can remain nonzero. Fabrication/preparation and reliability against omitted perturbations are separate; a universal price cannot be inferred from Landauer's erasure bound. S16 and the spectral envelope are the established ingredients.

## 3. Rare pulses: an explicit reciprocal-channel model and a cap-free logarithmic bound

The prior note asks whether making observation events available to memory removes the logarithmic prediction cost. We distinguish two accounting conventions instead of imposing one on all pulse mechanisms.

Model: fair autonomous telegraph Y with flip rate r/2. Finite memory M has arbitrary Y-independent background generator W. At independent Poisson rate f, a pulse applies a row-stochastic kernel K_y(i,j) conditional on current Y=y. The physical generator at fixed y is W+f(K_y−I). Both channels are separately resolved, reciprocal on every state-changing edge (both directions positive or both absent); each rate finite but no uniform background exit cap or uniform memory order. Local detailed balance in a single bath θ is interpreted as resolved heat per jump θ ln(forward rate/reverse rate), with any source compensation needed to preserve autonomy. Charge P_m=θ times the stationary sum of all memory-channel medium entropy flows, including the pulse channel, and P=f E_s+P_m with E_s>0 fixed. This is a memory-only readout; neither an external clock nor a history is supplied. The pulse kernel can include sensing noise; no fixed observation accuracy is required for the upper bound. The model allows event-triggered input access but no continuous input dependence of W, simultaneous Y,M jumps, feedback, hidden unaccounted directional reservoirs or external time-dependent driving. Finite work excludes one-way charged edges with nonzero stationary flux.

Write p_y(i)=Pr(Y=y,M=i), p=p_++p_−, b=p_+−p_−. Retain only memory states of positive p; then p_y>0 because Y flips with M fixed. Define postpulse unsigned and signed rows u=p_+K_++p_−K_−, v=p_+K_+−p_−K_−. Thus u,p are probabilities, |v|≤u and |b|≤p entrywise. Stationarity gives

    pW=f(p−u),  b(rI−W)=f(v−b).

Let x=f/r, H=r(rI−W)^(−1), stochastic by the exponential integral. Multiplication by H yields

    (1−x)pH=p−x uH,  b=x(v−b)H.

Hence ||b||_1≤2x, |b|≤x(uH+pH) entrywise, and for x<1, pH≤p/(1−x). No mixing or background rate bound.

For pulse events including null redraws, the normalized stationary oriented flow is F(y,i,j)=p_y(i) K_y(i,j). Reverse orientation F^T(y,i,j)=F(y,j,i) is also a probability. Pulse entropy production σ_p=f D(F||F^T) (self entries contribute zero). Marginalizing to the arrival memory j gives u for F and p for F^T; the log-sum inequality implies D(u||p)≤σ_p/f. Total stationary entropy production is P_m/θ: system entropy is stationary and Y jumps have equal forward/reverse rates. Each resolved channel entropy production is nonnegative. Therefore

    P_m≥0,  D(uH||pH)≤D(u||p)≤P_m/(θ f),

by Markov contraction. Crucially, it is the resolved pulse entropy production, not the pulse medium heat alone, that controls arrival concentration.

Let L=ln(1/x)≥10 and A={i: |b_i|/p_i>1/L}. Then p(A)≤2xL. Put h=(uH)(A), q_A=(pH)(A)≤2xL/(1−x). If A is empty the following high-bias term is zero; otherwise q_A>0 (H has positive diagonal). By coarse-graining the KL to this event,

    D(uH||pH)≥h ln(1/q_A)−ln 2.

For L≥10, q_A≤exp(−L/2) and L q_A≤1: these follow from monotone decrease of 2L exp(−L/2)/(1−exp(−L)) and 2L² exp(−L)/(1−exp(−L)) for L≥10 and their values at 10. Thus h≤2(P_m/(θ f)+ln 2)/L. The squared posterior capacity C_M=Σ b_i²/p_i satisfies

    C_M ≤ ||b||_1/L + Σ_{i∈A}|b_i|
        ≤ 2x/L + x(h+q_A)
        ≤ (5f+2P_m/θ)/(r ln(r/f)).

For a fixed finite prediction horizon τ≥0, put q_τ=e^(−rτ) and Φ(s)=[(1+s)ln(1+s)+(1−s)ln(1−s)]/2. The prior is fair, so q_τ² C_M/2≤G_τ≤Φ(q_τ) C_M by the even-power series of Φ. For P<rE_s exp(−10),

    G_τ ≤ [Φ(q_τ)/r] max(5/E_s,2/θ) P/ln(rE_s/P).

This is uniform over all finite memory orders, reciprocal pulse kernels and arbitrarily fast Y-independent background dynamics. In particular C_M≥c f/r for constant c>0 forces P_m/θ≥(r L C_M−5f)/2, i.e. logarithmic work per pulse asymptotically. This result concerns a new access/accounting model, not another proof of the held-sensor preprint theorem.

### Exact lower construction: two memory states suffice

Memory {0,1}; background rate 0→1=dε, 1→0=d for d>0, ε=af with fixed a>0 in time units. Pulse kernel has identical rows with K_y(i,1)=(1+η y)/2, fixed 0<η<1. This can be implemented by noisy write even when perfect observation is available. Both directions positive. Put s=Pr(M=1), t=E[Y 1{M=1}]. Generator equations give

    s=(dε+f/2)/(d(1+ε)+f),
    t=fη/[2(r+d(1+ε)+f)],
    C_M=t²/[s(1−s)].

Write h_0=a+1/(2d). Then s/f→h_0, t/f→η/[2(r+d)], C_M/f→η²/[4h_0(r+d)²]>0. Exact background medium work is

    P_W/θ=d[s−ε(1−s)] ln(1/ε)=f(1/2−s) ln(1/ε).

The pulse medium contribution has absolute value ≤θ f ln((1+η)/(1−η)), so P_m∼(θ/2)f ln(1/(af)). With P=fE_s+P_m the family achieves G_τ=Θ(P/ln(P_ref/P)) for fixed τ and any reference power P_ref>0; choose sufficiently small f proportional to budget/log inverse budget to fit arbitrary small budgets. The exact information coefficient is G_τ/f→h_0 Φ(q_τ η/[2(r+d)h_0]); the posterior in state 0 is O(f). A one-state memory has zero information. Thus the minimal memory order for the logarithmic scaling in this *pulse* model is two, as opposed to three in the held-sensor memory-only model. This comparison concerns different access kernels, not two interchangeable sensors at identical implementation costs. Joint sensor-memory readout in the held-sensor model also achieves logarithmic order with two memory states (RO4; [exact proof](Quantitative%20interface%20continuation.md)). The relevant distinction is reader access to fresh versus stale records, not the pulse protocol alone.

### Freely supplied timestamp: a different accounting boundary

Suppose an ideal decoder is given the age S~Exp(f) of the latest independent observation and its held noisy sign Z, accuracy η. Given S=s and Z, the current posterior mean is ηZ exp(−rs). Therefore C_(Z,S)=η² f/(f+2r) and G_τ=Θ(f) for fixed η>0,τ. If only acquisition P=fE_s is charged, this is Θ(P). No finite memory or physical timer realizing the exact age is supplied or paid for; this is an ideal externally provided side-information benchmark, not a counterexample to the reciprocal-channel theorem. The answer to the pulse question depends on the physical accounting boundary. Do not generalize the bound to explicit externally timed reversible controls, tape reservoirs, or arbitrary coupled clocks without modeling them.

## 4. Prior art, verification and next gate

Dobrynin and Stroujkova, arXiv:2611.20248v1 (15 November 2026), already distinguish ideal full-history observation from finite held-sensor autonomous prediction; abstract reverified, supplement not reread in this pass (HTML unavailable). Their held-sensor model and hierarchy remain prior art. Horowitz and Esposito, Phys. Rev. X 4, 031015 (2014), arXiv:1402.3276, §II Eqs. (4)–(7) read: resolved stationary entropy balance is established, not a novelty. Sagawa and Ueda, Phys. Rev. Lett. 102, 250602 (2009), arXiv:0809.4098, abstract checked: measurement and erasure accounting depends on the memory model. Erker et al., Phys. Rev. X 7, 031022 (2017), and Meier et al., Phys. Rev. Lett. 131, 220201 (2023), abstracts checked: model-dependent accuracy and resolution costs for clocks. No claim that these papers establish or exclude the reciprocal pulse bound above. The specific rare-pulse theorem and autonomous refresh family are candidate contributions; exhaustive novelty clearance remains open.

Run python 04_Experiments/check_autonomous_access.py (SymPy). Passed 32 exact two-state pulse cases, 40 exact random finite-state pulse/resolvent checks (logs floating point), exact uniform-phase pair resolvents and proper parity moments for n=3,4,5, and exact probability-bound arithmetic. The large bank guarantee is analytical, not a simulation of its exponentially large full generator. No independent review or formal verification yet.

Next: narrow the coupling gap for autonomous banks, test whether weaker rate conditions yield work-priced abstraction, audit the pulse theorem against alternate event-channel thermodynamics, then consolidate Paper II around operational sufficiency with resource converses. Do not infer universal physical state complexity or contact authors without user approval.

## 5. Sharp follow-up

[Sharp pulse asymptotics](Sharp%20pulse%20asymptotics.md) strengthens the reciprocal pulse Θ law to a matching asymptotic coefficient over finite memories, via exact last-event age mixtures and reciprocal age stages. It also proves the quadratic coupling cost is necessary for the anonymous iid parity-tuple subclass at fixed alignment cap. Neither result supplies the general autonomous linear-coupling lower bound.
