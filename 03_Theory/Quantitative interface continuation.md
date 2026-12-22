# Quantitative interface continuation: RO4 and targets T1–T3

30 November 2026. Baseline 6c4780d. Author derivations, exact finite checks, independent referee pending. This note advances the proposed [project targets](../00_Research_Vision/Project%20goal%20and%20targets.md) rather than adding a separate research programme.

## 1. RO4: exact stationary solution and asymptotic lower bound

Question: can the joint-readout hierarchy in [Rare observations without rate caps](Rare%20observations%20without%20rate%20caps.md) §5 be established without relying on finite sampling of small f?

Use precisely the lag memory there: environmental Y flips at r/2, held Z flips at f(1−ηYZ)/2; M flips at d(1+ε−(1−ε)ZM)/2. All symbols are signs, r,f,d,ε>0, 0<η≤1. In the finite irreducible chain global sign reversal implies vanishing odd moments. Put A=E[YZ], B=E[YM], D=E[ZM]. Applying the generator to these three products gives the closed stationary equations

    0 = −(r+f) A + fη,
    0 = −(r+d(1+ε)) B + d(1−ε) A,
    0 = −(f+d(1+ε)) D + fηB + d(1−ε).

Therefore A=ηf/(r+f), B=d(1−ε)A/(r+d(1+ε)), D=(fηB+d(1−ε))/(f+d(1+ε)). The full stationary density is (1+yzA+ymB+zmD)/8; in particular Pr(Z=z,M=m)=(1+zmD)/4. The conditional bias is (zA+mB)/(1+zmD). It follows exactly that

    C_M = B²,
    C_(Z,M) = (A+B)²/[2(1+D)] + (A−B)²/[2(1−D)].

The memory work in the resolved-channel convention (θ=k_B T) is
    P_m/θ = (d/2)[1−D−ε(1+D)] ln(1/ε)
          = (f/2)(D−ηB) ln(1/ε).

The second equality uses the D balance, so no uncontrolled flux approximation is needed. Set ε=af with fixed a>0 (a has units of time). Then A,B=O(f), D→1, (1−D)/f→h=1/d+2a, and (A−B)/f→η/(r+d). All denominators in these limits except the displayed rare-state mass have positive finite limits. Thus

    C_(Z,M)/f → η²/[2h(r+d)²] > 0,
    P_m/[θ f ln(1/(af))] → 1/2.

The exact predictive mutual information at fixed τ≥0, q=e^(−rτ), is
    G_τ = (1+D)/2 Φ(q(A+B)/(1+D)) + (1−D)/2 Φ(q(A−B)/(1−D)),
where Φ is defined in the rare-observation note. Its first term is O(f²), and the rare term yields
    G_τ/f → (h/2) Φ(qη/[(r+d)h]) > 0.
The limiting posterior is strictly less than 1 since (r+d)h>1. For total P=f E_s+P_m with fixed E_s>0, P∼(θ/2)f ln(1/(af)), and for any fixed positive reference power P_ref,
    G_τ ln(P_ref/P)/P → (h/θ) Φ(qη/[(r+d)h]).
This is the exact leading coefficient for this family, not an optimized coefficient. Continuity and the displayed asymptotics imply the achievable lower order as a function of an arbitrary small power budget (e.g. choose f proportional to P/ln(P_ref/P) with a sufficiently small fixed factor). Together with RO2 this rigorously establishes the joint-readout two-state Θ(P/ln) row. This supplies the missing lower-bound proof in RO4; it does not re-prove the preprint's three-state coefficient or price the physical joint decoder.

Closest source: Dobrynin and Stroujkova, arXiv:2611.20248v1, 15 November 2026, especially the repository's recorded S7.2 and S9/S11 comparison. The arXiv abstract was reverified in this continuation; the supplement was not independently re-read in this pass. Original model, hierarchy and logarithmic law are theirs.

## 2. T1: a product bound for actual binary classification risk

Assume the S27 bank, common order-k mixed laws, independent ages from the upstream, and fair binary target X. For both upstream stationary Markov mechanisms assume the *same autonomous telegraph input* with decay r>0, so E[X_0 | full state and history at −s]=e^(−rs) X_(−s). This requires autonomy from the full state, not just the observed marginal being telegraph. The full upstream need not be reversible.

For a fixed age vector s, write F_s(v)=E[X_0 1{V=v}|s]; s_* is its minimum. Expand the difference F_A,s−F_B,s in S27's orthonormal output basis. Terms of support ≤k vanish by mixed-law agreement, including the X prior. Each remaining coefficient before multiplication by the singular values is bounded in absolute value by 2 e^(−r s_*) times the product of the input-basis sup norms: condition on the history up to −s_*, then use the autonomous telegraph conditional mean. Parseval and Cauchy–Schwarz give

    ||F_A,s−F_B,s||_1 ≤ 2 e^(−r s_*) sqrt(e_{>k}(a)).

For the actual decoder the ages are hidden, so F=E_s F_s. Under symmetric zero-one loss its Bayes risk is R=(1−||F||_1)/2 (from maximizing the signed class density pointwise). The reverse triangle inequality and clock averaging prove

    |R_A−R_B| ≤ E[e^(−r s_*)] sqrt(e_{>k}(a)).

For independent Exp(λ_j) ages the minimum is Exp(Λ), Λ=Σλ_j, and the prefactor is Λ/(Λ+r). One may replace the elementary-symmetric tail by Σ_{m>k} B^m/m!, B=Σa_j, or cap the risk bound at 1/2. This is a product bound for the real decoder, no genie or hidden-state-count factor. It does not establish the product form for arbitrary losses, unequal priors or arbitrary non-autonomous targets.

Exact S24 check: n=3, β=1/2, Λ=3, r=1, k=2. A's signed output density is τ v1 v2 v3/8, B's zero, with τ=40031/274790448. The actual risk gap is τ/2=40031/549580896, less than the product bound 3/32. The result is a scoped completion of T1, not a sharpness claim.

## 3. T2: temporally realized order hierarchy with a uniform gap at scheduled times

Question: can a temporal higher-order discrepancy avoid the very small S24 gap? Yes, when timing and upstream kinetics are resources. The following construction proves existence for deterministic sampling times, not an independent exponential-age lower bound.

Let n≥3, m=128n, and use one fixed time unit. A phase H moves on a ring of nm microstates at forward rate m+1 and backward rate 1. These are reciprocal rates, with a uniform stationary phase and net drift m. Independently redraw a length-n sign tuple at Poisson rate κ=1/(8n): A is uniform on product +1 tuples, B uniform on all tuples. In A include an independent fair replica bit redrawn with the tuple to equalize cardinality, reset activity and hidden state count with B. Output Y is the tuple entry at index floor(H/m). Both processes are finite irreducible stationary CTMCs. Their phase and reset laws agree; all proper subset laws of a tuple agree. Condition on a phase/reset history to see that every law of at most n−1 arbitrary observations agrees (including repeated phases).

At n ordered times 0,1,...,n−1, the difference of the expected sign products is exactly the probability that all n indices of one unreplaced tuple are observed. Indeed each epoch contributes 1 if its odd-multiplicity support is empty in either model, 0 if the support is a nonempty proper subset, and only A contributes 1 if the full support is present. With n total observations, the last case requires all indices once and one epoch. This holds for even as well as odd n.

Lift the ring increments to the integers. The centered displacement L_t=N_+(t)−N_−(t)−mt is a square-integrable martingale with E L_t²=(m+2)t. The initial microphase remainder is in [m/4,3m/4) with probability 1/2. By the maximal inequality for the nonnegative submartingale L_t²,
    Pr(sup_{0≤t≤n−1}|L_t|≥m/4) ≤ 16(m+2)(n−1)/m² < 1/7.
If the initial remainder is in the middle half and the maximum stays strictly below m/4, the n sampled indices advance by exactly one per step modulo n. No redraw over the interval has probability e^(−κ(n−1))≥7/8. The initial remainder, increments and redraw clock are independent. Therefore the order-n moment discrepancy is at least (1/2)(6/7)(7/8)=3/8 uniformly in n. Lower-order agreement holds at *all* lags, not only the scheduled times.

For an actual fair binary classification task take odd n and independently add the same telegraph X and binary refresh memory M to each upstream (r=1/(16n), refresh γ=1, alignment η=1−1/(16n)). Observe Z=MY, and sample at ages 0,1,...,n−1 via independent binary symmetric kernels with alignment β=1−1/(16n). All mixed laws through n−1 including X_0 coincide. At each time Pr(M≠X)=(1−γη/(r+γ))/2≤1/(16n). The probability of any input flip during the interval is at most 1/32. By union bound, with probability at least 29/32 all n M values equal the current X. For odd n this implies E[X_0 product M]≥13/16. Bernoulli's inequality gives β^n≥15/16. Independence of the Y chain then gives

    E_A[X_0 product V_j] ≥ (3/8)(13/16)(15/16)=585/2048.
    
In B all odd sampled-Y moments vanish; joint sign symmetry of (X,M) makes even sampled-M moments independent of the fair X_0. Expansion in binary sign products proves independence of X_0 and the full bank in B. Its Bayes risk is 1/2. In A the parity decoder has risk ≤(1−585/2048)/2. Thus the actual risk gap is at least 585/4096 (>0.14), with lower-order agreement at all lags. This is not a small qualitative effect.

Resource accounting: the phase alone has activity m+2 and, at temperature θ, resolved driven-channel dissipation/work θ m ln(m+1) per time unit (uniform phase, net forward flux m). Tuple redraw jumps are reciprocal with zero net heat and activity κ(1−2^(−n)) in both models. The full upstream has 4nm2^n states in each case after the replica lift and adding X,M. Input maintenance and the ideal sampling/decoder schedule are not charged; the memory has the same compensated thermal costs in both. The observation window grows as n−1, the input correlation time as 16n, and reader coupling B=nβ² grows linearly, with J/θ=atanh β=O(ln n). Fixed latency by rescaling time would increase absolute rates and work. This is a temporally realized lower family and an explicit cost tradeoff, not a matching fixed-bandwidth or fixed-work lower bound for S27's autonomous exponential refresh banks. T2 is partially completed; that stronger question remains open.

## 4. T3: merging DAGs via the noisy-access boundary

Let the S25 finite feedforward compensated refresh DAG have a single root Z, with all root access through first-level nodes whose sole parent is Z. No later node may directly read Z, and queried nodes are non-root. Independent exogenous clocks and independent fresh channel draws as in S25; arbitrary multi-parent kernels after the first level. Assume upstream order-k mixed-law agreement and common first-level sampled marginals. For a finite set of queries, condition on the complete clock histories. Backward expansion gives a finite set E of *distinct first-level refresh events*. Reuse an event's draw everywhere it appears. Conditional on clocks, the first-level output tuple is produced by independent kernels from root observations at the event times; the remaining DAG is a common stochastic map of that tuple, independent of the upstream. This remains true with merging and shared ancestry.

With a_e the S27 coupling of the kernel at event e, data processing and clock averaging give

    TV(U_A,U_B) ≤ E_clocks[min(1,sqrt(e_{>k}((a_e)_{e∈E})))].

The event set and coupling depend on the clocks, not on the root. The number of events is at most the sum, over queries, of the numbers of root-to-queried-node paths (multiplicities count); E may be much smaller through shared ancestry. Consequently a deterministic budget B_* that sums first-layer coupling along these paths yields the same S27 factorial-tail bound with B_*. For fair telegraph classification the T1 signed-density contraction through the remaining DAG also gives E_clocks[e^(−r s_*) sqrt(e_{>k}(a_E))], where s_* is the newest accessed root age. This expression does not in general factor because clock-dependent E and s_* can correlate.

For individual downstream resource rates, apply the first TV bound to the two-time parent-tuple queries required by S16, including their common exponential age; use S25's work/activity Lipschitz constants. First-level costs already agree for k≥2. This controls mean rates in the compensated model only, not cost of implementation or unmodeled feedback.

The event-count qualification is necessary. In S24 with three first-level readers, attach a positive binary refresh merger with mean output α times the parity of its three parent signs, rate μ. Its stationary signed correlation with X satisfies E[XU]=μα E[X R1 R2 R3]/(r+μ) by applying the generator to XU. Thus one final output distinguishes the order-2-matched roots (at α=1/2, μ=r=1 the correlation is τ/4 in A and zero in B). An output-count budget of one sample would falsely predict zero discrepancy. The theorem does not cover direct unpriced root access by a merging node, correlated first-layer noise, adaptive clocks or feedback. T3 is completed for the noisy-access boundary, not for arbitrary physical networks.

## 5. Evidence and attribution

Run python 04_Experiments/check_interface_continuation.py (SymPy). Passed 32 exact independently assembled lag generators and three symbolic limits, the 48/96-state S24 moment solves and exact T1/T3 example checks; all phase/reset index patterns for n=3,4 passed the T2 combinatorial identity and rational probability bound. These are supporting checks, not substitutes for the analytical proofs or independent review. The exact T2 deterministic-time probability bound is analytical, not a numerical matrix-exponential calculation.

Mathematical ingredients are classical: stationary moment equations, Fourier expansion on signs, Doob's maximal inequality, Markov data processing and the S25 conditioning argument. Bounded independence plus noise is established (Haramaty, Lee and Viola, CCC 2017, DOI 10.4230/LIPIcs.CCC.2017.14, abstract checked; Derksen et al., CCC 2024, DOI 10.4230/LIPIcs.CCC.2024.18, abstract checked). No independent priority claim for those tools or the new combinations. The contribution candidate is the quantitative physical-interface formulation and explicit scoped examples. Pulse/timestamp accounting, general-loss product bounds, autonomous exponential-refresh lower scaling, and external review/novelty gates remain open.
