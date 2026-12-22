# Access-constrained computational equivalence and sharp task frontiers

**1 December 2026.** Baseline c5aa7c7. Author derivations; independent referee and novelty review pending. This is the formal integration step requested in the project assessment, not a new universal theory. It uses the same stationary, finite-state, driven-allowed, single-bath boundary as K8, S16 and the reciprocal pulse notes. The objective is to characterize when one physical access mechanism can substitute for another, and to show that the same framework yields a nontrivial exact task/resource frontier.

## 1. One common physical model and realization principle

Let X be an autonomous finite irreducible CTMC with row generator Q and stationary row prior π. Let M be a finite memory; U[x,i]=Pr(X=x,M=i), p its memory marginal. The source never changes simultaneously with M. Delete memory states of zero stationary mass; every remaining U[x,i]>0 by source irreducibility and finite rates. All statements concern stationary means (not heat fluctuations, total life-cycle costs, or preparation).

A physical access channel is a row-stochastic matrix O[x,o]. At independent Poisson attempts of rate f, draw observation o given x, and update M with row-stochastic K_o(i,j). O depends on the external source, not on the memory coordinate that changes. Each K_o has reciprocal support on state-changing edges. The effective rate is f sum_o O[x,o] K_o(i,j) for j≠i. Null attempts are permitted and charged acquisition energy E_s per attempt; they are not physical state-changing jumps. In addition there may be an input-independent reciprocal generator W. The bath energy is θ=k_B T. This is an ideal resolved-channel LDB model: at fixed x, mark o, the medium entropy per jump is ln(K_o(i,j)/K_o(j,i)); the observation factor cancels. Background rates use their own log ratios. Marked work or heat is counted separately; an implementation with extra sensing, clock or mark-handling costs must add them. Flat energies and antisymmetric driving work realize each allowed reciprocal rate tensor. Passive or prescribed-energy hardware is NOT assumed.

For any number of such channels a, define L_{a,o}(i,j)=f_a K_{a,o}(i,j), j≠i, and resolved stationary flux F_{x,i,j}^{a,o}=U[x,i] O_a[x,o] L_{a,o}(i,j). Background W is a channel with constant observation and no attempt-rate bound. Let d=Q^T U. Define

    ℓ(U) = −Σ_(x,i) d[x,i] ln(U[x,i]/(π[x]p[i])),
    φ(s,t) = s ln(s/t) − s + t,
    σ_a = Σ_(x,i≠j,o) φ(F_{x,i,j}^{a,o}, F_{x,j,i}^{a,o}).

Use the closed nonnegative extension at zero, including φ(s,0)=∞ for s>0. Stationarity makes the mean memory medium heat equal to modeled net work P_m under the specified accounting. The bipartite entropy balance (Horowitz–Esposito, 2014, §III, Eqs. 8–11; K8) gives

    P_m/θ = ℓ(U) + Σ_a σ_a,    ℓ(U)≥0.

Indeed, input-only evolution leaves π and p fixed and contracts D(U||π⊗p), hence its information loss ℓ is nonnegative, irrespective of source reversibility. Every channel's ordered flux entropy is nonnegative; its probability-log term is its contribution to the joint Shannon entropy change. Summed over memory channels at stationarity this is −ℓ. This excludes intrinsic autonomous source maintenance; add acquisition Σ_a f_a E_a and any declared additional costs.

**Fixed-posterior access-constrained realization.** At fixed positive U, exact feasibility/minimum mean work for the above driven-allowed class is a convex flow program in the nonnegative L_{a,o}(i,j), background rates and, if allowed, f_a. Enforce:
- stationarity: net outflow of the memory at (x,i) equals d[x,i];
- row attempt budgets Σ_{j≠i} L_{a,o}(i,j)≤f_a, and any declared linear activity/exit-rate bounds;
- work budget θ[ℓ(U)+Σσ_a]+Σ_a f_a E_a.

All fluxes are linear in these variables at fixed U; activity is ΣF, and φ is jointly convex. Conversely any finite feasible solution gives K_{a,o} by dividing by f_a and filling diagonal null mass (take identity if f_a=0), W by its off-diagonals, and LDB by the allowed driving work. Finite objective enforces reciprocal support on every used mark (discard marks with zero occurrence). This is exact at fixed U, not joint convexity in U and the rates; no prescribed passive landscape, finite fabrication cost or hidden-state minimization claim.

Recover earlier results:
1. With O the identity of X and no binding attempt bound, arbitrary reciprocal rate tensors are permitted. The transport Jensen bound on the same σ gives K8: P_m/θ≥ℓ+V atanh(V/(2A)), V=Σ|d|, with the established current-transport construction. Dechant's fixed-activity transport theorem is prior art.
2. With W=0 and identical rows of each K_o, the pulse resets the reader from the current input. With O the physical output label of an autonomous upstream full state, this is exactly S16. Conditional on the previous exponential-age sample, the memory is a row draw; averaging its log-rate ratio gives S16's λΣ T_Z(i,j) KL(K_i||K_j) and activity contraction. S23–S27 compose these physical access channels by conditioning on shared clock histories, then retaining the mixed root laws needed by the downstream context. The same entropy balance is used, not a different resource definition.
3. With Q the autonomous joint held-sensor/environment process and O its sensor label, a fast attempt representation of W_z describes memory-only held-sensor access; the sensor acquisition rate is a separate parameter of Q and is charged separately. With Q the environmental source itself, fixed exogenous pulse rate f, O a specified observation and W input-independent, we obtain the reciprocal pulse class below. These are distinct information-access constraints, not identical implementations.

## 2. Exact resource-preserving access substitution

Let two access channels O_A,O_B have the same source alphabet and O_B=O_A D for a row-stochastic garbling D (Blackwell order). The admissible class allows all reciprocal update kernels as above. Replace any B update K_b by

    K'_a = Σ_b D[a,b] K_b.

This has reciprocal support and the same effective update for each x and i. Keep all other dynamics, memory state labels, attempts and initial/stationary law. The full unmarked state generator is identical, so every path task and downstream context using that state path has the same law, not merely the same one-time score. Actual jump activity and aggregate exit rates are identical.

The modeled mean resolved memory heat cannot increase. To see this, split each B flux at fixed x,i,j,b into marks a in proportions O_A[x,a]D[a,b]/O_B[x,b], ignoring zero denominator terms. These factors are identical for forward and reversed orientation, so splitting preserves the sum of φ. Sum the split fluxes over b for each a: the results are exactly the new A fluxes. Joint convexity and positive homogeneity of φ (log-sum) imply σ_A≤σ_B. The joint Shannon change of this channel depends only on its unchanged effective transition generator, so the medium entropy flow also cannot increase. If the marks are instead aggregated at fixed x in BOTH implementations, the heat is identical. Do not compare a resolved accounting with an aggregated one without this qualification.

With common acquisition cost or E_A≤E_B, total modeled mean power cannot increase. Thus for the upper-image feasibility objects in Unified computational theory §2, A's attainable region contains B's in every common context using unmarked state trajectories and these expected resource coordinates, provided the class permits the constructed rates. This also holds for stationary finite interconnections with feedback encoded in state when replacement is pointwise at fixed other coordinates, their access distribution independent of the changed coordinate, and all other resolved channels unchanged: the joint generator and their heat terms are identical. The autonomous-source nonnegativity ℓ≥0 is not needed for that comparison. Mutual garbling gives equality of feasible upper images within this ideal class. No converse for stationary-only contexts is asserted; ordinary one-shot decision tests recover the classical Blackwell converse if they are included with unconstrained implementation resources. No claim of equal channel marks, gross work, heat tails, hidden implementation costs, passive realizability or fabrication.

**Strict example.** Fair telegraph source decay r, B observes a noisy sign with alignment η in (0,1), and at pulses f resets a binary memory with alignment β in (0,1) to the observation. A observes the exact source and resets with alignment κ=ηβ. Both have identical joint generators, correlation c=κ f/(r+f), activity and every unmarked downstream law. The resolved pulse powers are

    P_B/θ=f atanh(β)(β−ηc),    P_A/θ=f atanh(κ)(κ−c).

The former is strictly larger for 0<η,β<1. This is a physical-channel resolution example, not a claim that building a perfect sensor costs less than building a noisy one.

## 3. Uniform rare-access abstraction: history contributes only O(f²) to the current joint experiment

From here on there is one fixed observation channel O and Poisson rate f, and W is input-independent. Fix the finite irreducible source Q. Write P_t=exp(tQ). For zero-sum signed source rows v there exist fixed C≥1,g>0 such that ||v P_t||_1≤C exp(−gt)||v||_1 (finite irreducibility; no reversibility needed). Denote the joint postpulse mass by

    J[x,j]=Σ_i U[x,i] Σ_o O[x,o] K_o(i,j),
    u=J's memory marginal.

Stationarity Q^T U+UW+f(J−U)=0 gives the exact age mixture

    U=∫_0^∞ f exp(−ft) P_t^T J exp(tW) dt.

This follows by integrating the semigroup for the independent between-pulse dynamics, or conditioning on the last independent attempt age. It is valid for state-dependent K_o, arbitrary finite rates and every stationary law. Its memory marginal is p=∫ f exp(−ft) u exp(tW) dt, using row convention for memory marginals. In particular

    ||U−π⊗p||_1 ≤ 2C f/(f+g),
    p exp(tW) ≤ exp(ft) p   entrywise.

The second identity/inequality follows by splitting the integral at t: p=exp(−ft)p exp(tW)+∫_0^t f exp(−fs)u exp(sW)ds.

Replace U before the pulse by π⊗p, obtaining J0. Define ρ_o=Σ_x π[x]O[x,o]>0 (omit zero outcomes), ν_o[x]=π[x]O[x,o]/ρ_o, and h_o=p K_o. Then J0=Σ_o ρ_o ν_o^T h_o, with memory marginal u0. Data processing gives δ0=||J−J0||_1≤||U−π⊗p||_1. Choose a stochastic T from u0 to u by a maximal coupling: retain their common mass and redistribute only the excess, so the probability of a changed index is ||u−u0||_1/2. Let Jbar=J0 T. It has the same two marginals as J; ||J−Jbar||_1≤2δ0 because ||J0T−J0||_1≤||u−u0||_1.

Define Ubar by the same age integral with Jbar instead of J. It has exactly the same prior π and memory marginal p as U. Each column of J−Jbar sums to zero, so source mixing and memory contraction give the uniform quantitative bound

    ||U−Ubar||_1 ≤ [C f/(f+g)] 2δ0 ≤ 4 C² (f/(f+g))².

Crucially, Ubar is an exact garbling of the ideal latest-observation-and-age experiment: given age t~Exp(f) and observation o of prior probability ρ_o, its source posterior is ν_o P_t; draw output via h_o T exp(tW). All of this is independent of the current source conditional on (o,t). The construction of T is a mathematical comparator and need not preserve reciprocal physical rates or work. Equivalently Ubar is the joint law of an ideal reset memory with independent reset rows h_oT and W.

This establishes an order-f² statistical substitution error uniformly over memory order, exit rates, state-dependent pulse updates and background dynamics. Any bounded one-time loss [0,1], after arbitrary common stochastic postprocessing, has Bayes-risk discrepancy at most half this L1 error. S16's autonomous-input joint-law transfer propagates the same error bound through common finite serial refresh cascades for final one-time tasks. This does NOT bound the pair law or added work of these comparator cascades; one-time approximation is not full path equivalence. The ideal age/observation experiment is not a physically free timer. The work needed to realize rare informative outcomes is the next constraint.

## 4. Sharp multi-task resource frontier for arbitrary finite Markov sources

### Task scores and statement

Let g_l be a fixed finite collection of continuous convex nonnegative posterior benefits on the source simplex, with g_l(π)=0. Assume a global Hölder exponent β>1/2 (constants may depend on l), and for some α>0,

    g_l(ν)≤C_l ||ν−π||_1^(1+α)

on the compact accessible hull H=conv closure({π}∪{ν_o P_t: t≥0, o}). It suffices that this bound hold locally near π on H, since g_l is bounded and H compact. This includes quadratic posterior benefits, predictive mutual information g(ν)=D(ν exp(τQ)||π) (Hölder for every β<1 and locally quadratic), and finite-action Bayes gains whose prior-optimal action is unique. A general finite-action gain is g(ν)=ν·l(a0)−min_a ν·l(a), a0 a prior-optimal action; its expectation equals the prior risk minus Bayes risk. The additional flatness requirement, not simply convexity, is essential. See §6 for the full finite-action tie distinction. Fixed future horizons can be included by applying their Markov transition to ν.

For stationary U define G_l=Σ_i p[i]g_l(U[:,i]/p[i]). Let P=fE_s+P_m, fixed E_s>0, θ>0. Take the class of all finite memories with arbitrary finite reciprocal rates (no uniform cap) and the fixed channel O. For a power budget b>0, let R(b) be the set of nonnegative vectors dominated coordinatewise by

    ln(P_ref/b) (G_1,...,G_k)/b,    P≤b,

with P_ref any fixed positive reference power (b sufficiently small). Define finite response vectors

    I_l(o)=∫_0^∞ g_l(ν_o P_t) dt,    I(o)=(I_1(o),...,I_k(o)).

**Theorem.** The closures of R(b) converge as b↓0, in Hausdorff distance in finite-dimensional benefit space, to

    down conv({0} ∪ { I(o)/θ : ρ_o>0 }).

Here down means the coordinatewise nonnegative downward closure. In particular, for one score or a nonnegative linear combination,

    lim_(b↓0) [ln(P_ref/b)/b] sup_(P≤b) Σ_l w_l G_l
        = (1/θ) max_o Σ_l w_l I_l(o),    w_l≥0.

No optimization over the acquisition channel, external control or the input dynamics is implicit. All fixed positive acquisition energies affect finite-power behavior but not this leading coefficient. The theorem holds for separately resolved observation marks; if one instead charges only the effective aggregated reciprocal pulse channels at fixed x, the same upper bound holds, and the construction below also achieves it (the pulse heat remains O(f)). It does not extend to continuously source-dependent W or adaptive/timestamp-free acquisition accounting.

### Upper bound, uniform over architectures

Normalize pulse flow by f, including null outcomes: F(x,o,i,j)=U[x,i] O[x,o] K_o(i,j); reversal swaps i,j. Both are probabilities. Marginalizing to (x,j) and then j gives J,U and u,p, respectively. Thus by the log-sum inequality and §1,

    D(u||p) ≤ D(J||U) ≤ σ_p/f ≤ P_m/(θ f).

For aggregate accounting omit o and use the effective K_x; the same contractions hold. This event-cost term is additional to the input-learning term in §1; it is not the medium heat of the pulse channel alone.

Let L=ln(r0/f), r0 any fixed positive reference rate, and choose s>1/α. We consider large L. By §3 and equal memory marginals, the difference between actual G_l and Gbar_l computed from Ubar is bounded by H_l ||U−Ubar||_1^β=O(f^(2β))=o(f/L), by Jensen on the Hölder power. Constants are independent of memory count/rates.

All posteriors in Ubar are in H. Put A={i:||Ubar[:,i]/p[i]−π||_1>L^(−s)}. The same age-mixing bound gives p(A)=O(f L^s). Low-posterior-deviation states contribute O(f L^(−sα))=o(f/L). Put T0=L/g. For t≤T0, (p exp(tW))(A)≤exp(ft)p(A)=O(f L^s), uniformly. Split the postpulse arrival states at

    H_f={j:u[j]/p[j]> exp(L)/L^(s+3)}.

Binary log-sum gives D(u||p)≥u(H_f)[L−(s+3)ln L−1]: the high-set conditional ratio exceeds the threshold, and the complement term (1-h)ln((1-h)/(1-p(H_f))) is ≥−h. Empty sets cause no difficulty. Thus

    u(H_f)≤P_m/[θ f (L−(s+3)ln L−1)].

For j outside H_f, the total mass arriving in A under background evolution at any t≤T0 is bounded by exp(L)L^(−s−3)(p exp(tW))(A)=O(L^(−3)) (r0 fixed). Denote by q_j the conditional source posterior in Jbar at arrival state j. It is a mixture of ν_o. The exact age mixture and Jensen give

    Σ_(i∈A) p[i]g_l(Ubar[:,i]/p[i])
     ≤ ∫ f exp(−ft) Σ_j u[j] exp(tW)[j,A] g_l(q_j P_t) dt.

Every g_l(q_j P_t)≤constant exp(−(1+α)gt) by the assumed bound and fixed-source mixing (q_j P_t∈H). The low-arrival part for t≤T0 is therefore O(f/L³); the whole tail t>T0 is O(f exp(−(1+α)L)). For high-arrival j∈H_f drop the factor exp(tW)[j,A]≤1 and exp(−ft)≤1; expand q_j as a mixture of ν_o by Jbar=Σ ρ_o ν_o^T h_o T, and use convexity again. With a_o=ρ_o(h_o T)(H_f), the resulting upper bound, simultaneously for all l, is

    G_l ≤ f Σ_o a_o I_l(o)+o(f/L),
    a_o≥0,  Σ_o a_o=u(H_f)≤P_m/[θ f (L−(s+3)ln L−1)].

This is the key shared-weight inequality: a physical budget cannot allocate independent maximum record efficiency to incompatible tasks.

If P≤b, then f≤b/E_s, P_m≤b, and L≥ln(r0 E_s/b). The denominator in the last bound grows monotonically for sufficiently large L. Multiply by ln(P_ref/b)/b and put w_o=θ f ln(P_ref/b) a_o/b. Uniformly Σ w_o≤1+o(1); the scaled error is o(1) uniformly because f≤b/E_s and ln(P_ref/b)/L is bounded. Rescale w if its sum exceeds one and include zero otherwise. This proves the upper inclusion up to a vanishing error, even when the number of states and rates depend on the budget.

### Lower bound, reciprocal finite stage records

Choose any target convex weights w_o≥0, Σ w_o=1 over nonzero-probability observations (zero benefits can be covered by using less power). Choose fixed acceptance probabilities a_o∈[0,1] with ρ_o a_o=c w_o, where c>0 is small enough that all a_o≤1. Construct a blank memory state 0 and a finite directed-stage-like chain of m states for each used outcome o. At fixed d>0 and 0<δ<1, within each chain forward rates d and reverse δd; last stage exits to blank at d, reverse blank→last at fδ. For a pulse with observation o, reset using identical rows: accept to first stage of its chain with probability (1−δ)a_o, otherwise to blank, plus δ uniform mass over all memory states. Unused outcomes have a_o=0. Every admissible member has strictly positive pulse rows and reciprocal background edges. d,m,δ fixed as f→0. Infinite affinities or one-way transitions are never used at positive f.

Let R denote all rare stages, T_R=W_RR their transient subgenerator independent of f, c_R=W_0R/f. The postpulse joint J is now independent of the prior memory because rows are identical. Its rare marginal mass α_δ>0 is constant in f. The rare block satisfies

    Q^T U_R+U_R(T_R−fI)+f[U_0 c_R+J_R]=0.

Its inverse Sylvester operator is bounded at f=0: all eigenvalues of T_R have strictly negative real part and those of Q have nonpositive real part. Therefore U_R=O(f), U_0→π, and U_R/f tends to the unique solution L_R of Q^T L_R+L_R T_R+π^T c_R+J_R=0. All rare marginal limits are positive. Every g_l is nonnegative, so rare states alone give a lower bound on G_l/f converging to the corresponding posterior score of L_R. The blank's contribution need not be estimated for this lower inclusion.

Stationarity of rare mass gives net background flux to blank f(α_δ−p(R)). All these exit edges have log ratio ln(d/(fδ)), so their combined medium power is θ f(α_δ−p(R)) ln(d/(fδ)). Internal stage heat is O(f), pulse heat O(f) (fixed positive reset rows), acquisition fE_s. Hence P/[θ f ln(r0/f)]→α_δ.

Now take δ↓0 AFTER this small-f coefficient. The transient block remains invertible and the rare limits converge. α_δ→c. For stage j on chain o, the limiting joint coefficient column is

    (ρ_o a_o/d) (ν_o [d(dI−Q)^(-1)]^j)^T,    j=1,...,m.

This follows from the directed triangular Sylvester equations, not a deterministic-age approximation at finite d. In particular its mass is ρ_o a_o/d. The achievable leading vector tends to

    (1/(θ d)) Σ_o w_o Σ_(j=1)^m g(ν_o [d(dI−Q)^(-1)]^j),

where g denotes the vector of scores. For fixed horizon H_age, choose m=ceil(d H_age) and let d→∞. Uniformly for j/d≤H_age+1/d, [d(dI−Q)^(-1)]^j→exp((j/d)Q) in operator norm (matrix expansion or Euler product). Riemann sums converge to the corresponding age integrals. Finally let H_age→∞; exponential mixing gives integrability. For any prescribed tolerance choose horizon, finite d,m, then positive δ, then small f in this order. At those fixed design parameters P(f)>0 is continuous, tends to zero and is ≥fE_s, so it reaches every sufficiently small positive budget (intermediate value). Every limiting convex combination is thus achievable to arbitrary tolerance at all small budgets. Downward closure gives smaller vectors. Compactness of the finite convex hull and a finite tolerance net turn the pointwise lower inclusion into Hausdorff convergence. No assertion of exact finite-size or finite-rate attainment of the limiting frontier.

## 5. Computational consequences: when information-access abstractions are sufficient

(a) **Earlier sharp coefficient recovered.** For fair binary telegraph decay r, perfect O and predictive log benefit g(ν)=D(ν exp(τQ)||π), both response values are I(o)=∫ Φ(exp(−r(t+τ)))dt with Φ the symmetric binary information function. This recovers Sharp pulse asymptotics exactly. With a fixed noisy symmetric observation of alignment η, the coefficient is instead (1/θ)∫ Φ(η exp(−r(t+τ)))dt. For normalized squared posterior benefit it is η² exp(−2rτ)/(2rθ). The AoI age-score function is established prior art; the theorem supplies the thermodynamic cost and attainable multi-task region.

(b) **A new multi-task architecture separation.** X=(X1,X2) consists of independent fair telegraph bits with decays r1,r2. Consider squared posterior benefits C_l=E[E(X_l|M)^2]. A sensor that reads exactly one randomly chosen bit at each independent pulse, revealing its index and sign, chooses either bit with any fixed positive probabilities. The response vector for observing bit 1 is (1/(2r1),0); bit 2 gives (0,1/(2r2)). Consequently the exact limiting normalized region is the triangle

    z_l≥0,    2θ(r1 z1+r2 z2)≤1.

The probabilities of the two sensor choices affect finite-power costs but not this leading region, since selective recording is allowed. If a different sensor reveals BOTH bits at a pulse, each response vector is (1/(2r1),1/(2r2)); the region is the rectangle

    0≤z1≤1/(2r1θ),   0≤z2≤1/(2r2θ).

No single-bit architecture (arbitrary finite memory order and rates, state-dependent pulse kernels) can reach the latter corner at leading power. The same source, task pair and power boundary yield a strict integrated-access advantage. This is not a hardware ranking; sensor-specific acquisition energies are fixed positive constants, omitted implementation costs remain unpriced. For a parity target X1 X2, every one-bit response posterior has mean parity zero for all ages, so its squared posterior benefit is O(f²) uniformly by §3 and Lipschitz continuity; the sharp leading coefficient is zero. Joint access has positive coefficient 1/[2θ(r1+r2)]. This is a task-structure separation, not simply a memory-size bound.

(c) **Context-specific equivalence is weaker than Blackwell equivalence.** If every posterior ν_o of B is in the convex hull of A's observation posteriors, convexity of the integrated scores gives inclusion of B's sharp regions in A's for every common eligible task family (same Q). Equality of those hulls is sufficient for sharp rare-access equivalence, even though posterior occurrence weights can differ. For finite-action tasks whose prior ties are invisible in both channels, apply §6. More generally equality of support values max_o ∫ g(ν_o P_t)dt for all eligible g exactly characterizes equivalence for all such task families: positive sums are still eligible, and finite-dimensional downward convex sets are determined by their nonnegative support directions. This is an operational quotient, not merely a definition, because §4 computes the physical resource limit.

For a two-state source, P_t moves every posterior toward π along its line segment. Hence the hull of observation posteriors is an interval and is also its propagated hull. Interval containment is NECESSARY for dominance for every globally flat convex score: if an endpoint of B lies outside A's interval, use a squared positive-part linear hinge with threshold between the endpoints. It vanishes on A's whole propagated interval and is strictly positive for B for a nonzero time interval. (Choose sign of the linear functional for the lower endpoint.) It obeys the local flatness and Hölder requirements. Thus interval equality is exactly sharp rare-access equivalence for two-state sources in this task class. For more general Q, propagated-hull inclusion is necessary by the same separating-hinge argument and initial-hull inclusion is sufficient; they need not be equivalent. Do not claim hull necessity in general.

Example: perfect sign revealed with probability ρ>0, otherwise erasure. Every such channel has the same posterior hull (both endpoints and the prior), thus the same rare smooth-task frontiers. But one-shot fair classification gain is ρ/2, so channels with different ρ are not Blackwell-equivalent. Acquisition still costs fE_s per attempt, and rare recording can be ineffective at finite power for small ρ. Equivalence depends on declared task, context, asymptotic regime AND physical accounting.

## 6. Task geometry changes the scaling law, not just its coefficient

The local flatness condition in §4 is essential. For any finite-action loss, choose a prior-optimal action a0 and g(ν)=max_a ν·(l(a0)−l(a)). There are two cases.

**Visible prior ties.** If some other prior-optimal action a has (ν_o P_t−π)·(l(a0)−l(a)) nonzero for some o,t, then the optimal gain in the reciprocal pulse model is Θ(b), not Θ(b/ln). Upper: g is Lipschitz, and §3 gives O(f)≤O(b/E_s). Lower: choose an outcome o with nonzero function h(t) equal to the displayed scalar. Its Laplace transform is nonzero at some d>0 (uniqueness, or the rational resolvent for finite Q). Use a two-state memory with symmetric background rates d/2 and positive reset rows, probability of state + at pulse equal to 1/2+c 1{observed outcome=o}, 0<c<1/2 fixed. The centered + column is exactly

    f c ρ_o ∫_0^∞ exp(−(f+d)t)(ν_o P_t−π)^T dt,

and the − column is its negative. Thus for one of the two columns its dot product with the tied-action loss difference is positive of order f, and g gives at least that gain. Background heat is zero; pulse heat O(f) with fixed log ratios. Therefore the gain is Ω(b). No rare high-confidence record is necessary for a task whose optimal decision is sensitive to arbitrarily small posterior deviations.

**Invisible prior ties.** If every prior-optimal action has zero such difference on all ν_o P_t, those linear forms vanish identically on H. The finitely many other actions have a strictly negative intercept at π, so g=0 in a neighborhood of π within H. Thus §4 applies (Lipschitz, any positive flatness exponent). If max_o I(o)>0, the optimal gain is Θ(b/ln) with the sharp coefficient in §4. If all I(o)=0, g vanishes on H by continuity/nonnegativity/convexity; §3 then gives G=O(f²), even if repeated observations eventually make the task possible. We do not claim a sharp second-order law in this case. This dichotomy is for fixed finite losses and source/channel, not for losses or priors varying with power.

**Common binary benchmark.** Fair zero-one classification has a prior tie visible to any informative symmetric sign observation: Bayes gain |m|/2, linear in posterior bias m. Squared posterior and log benefits are locally quadratic. For the same fair telegraph and fixed positive observation accuracy, finite prediction horizon, and respective declared accounting models:

| Access model | Classification gain at optimal small power | Smooth squared-posterior / log benefit at optimal small power |
| --- | --- | --- |
| Continuous direct tracking, ideal K8 boundary | Θ(sqrt(b)) | Θ(b) |
| Held sensor, memory-only, 2 memory states | Θ(b) | Θ(b²) |
| Held sensor, memory-only, finite unrestricted order (≥3 sufficient) | Θ(b) | Θ(b/ln) |
| Reciprocal pulse, memory-only | Θ(b) (2 states suffice) | Θ(b/ln) (2 states suffice for order; §4 sharp coefficient over all finite orders) |
| Ideal free latest-sample age, charge acquisition only | Θ(b) | Θ(b) |

Here logarithms use fixed reference power, constants depend on the fixed source, task and acquisition parameters. Direct tracking has no separate observation-attempt charge; its classification result follows from K8's v atanh(v) bound and a weakly coupled direct bit, with a fixed finite positive activity budget also sufficient for the orders. Held-sensor classification upper follows from the cap-free bias budget ||c||_1≤η f/r and lower from a fixed finite-rate copy memory (RO4 moment equations with fixed 0<ε<1 give B=Θ(f) and P_m=O(f)). The held smooth orders follow from RO1/RO2 and the preprint's finite-rate attaining examples; one memory state is uninformative. Free age gives the age integral with factor f; age is not a priced physical implementation. These are comparisons of different access and cost boundaries, not identical hardware at matched total lifecycle cost.

This is a decisive qualification to claims about a 'necessary third memory state' or universal logarithmic physical cost of prediction: they depend on the score as well as the access/readout protocol.

## 7. Finite-memory correction: directed stage optimum has a proved 1/K deficit

**Superseded in part (review note, 2 Dec 2026):** [Exact memory order and kinetic frontiers](Exact%20memory%20order%20and%20kinetic%20frontiers.md) §§2–3 proves the general K-state converse (cyclic/branching memories included) for scalar-mode scores; the 46.525% two-state value below is therefore the global two-state optimum in this model. Statements below that call the general converse open are retained as history.

This closes only the directed-chain part of the previous reviewer conjecture (rename it FM1 to avoid passive-forest P1). In the binary telegraph model with q=exp(−rτ)>0, put I=∫Φ(q exp(−rt))dt. A one-sided chain with m=K−1 rare stages at arbitrary rates d_j has limiting coefficient before division by θ

    c_m=Σ_j Φ(q p_j)/d_j,
    p_0=1,  p_j=Π_(l≤j) d_l/(d_l+r).

One-sided recording has no leading loss because only the recorded sign's occurrence probability appears in both information and work, as the acceptance construction in §4 proves. Put p_(m+1)=0, F(p)=Φ(qp)/p with F(0)=0. Then c_m is 1/r times the lower Riemann sum of F on a decreasing partition with K intervals (the final term at zero is zero), and I=(1/r)∫_0^1 F(p)dp. The even positive series for Φ gives F'(p)≥q²/2 in (0,1), so the error on interval length h is ≥q² h²/4. Summing and Cauchy–Schwarz gives lower deficit q²/(4rK). Choose the uniform partition, realized by d_j=r p_j/(p_(j−1)−p_j)>0; its upper-lower Riemann difference is Φ(q)/(rK). Therefore

    q²/(4rK) ≤ I−sup c_(K−1) ≤ Φ(q)/(rK),   K≥2.

No Aldous–Shepp or first-passage TUR is needed for this restricted proof. The approximate 46.5% figure is the directed one-record-state optimum numerically, not proved here to be the universal two-state optimum. General cyclic/branching K-state converse and finite-power second-order behavior remain open. At fixed finite f use the full stationary equations and include acquisition cost; asymptotic c1 regularization tables without E_s are not finite-budget optima.

## 8. Prior art, evidence and research boundary

The new candidate contributions are (i) exact path/resource substitution for the declared class of access channels, (ii) the uniform second-order statistical approximation with matched marginals, and (iii) the sharp multi-task response-region theorem, including the task tie distinction and access quotient. They are combinations of established tools, and priority must be checked before submission.

- Blackwell (1953), Equivalent Comparisons of Experiments, DOI 10.1214/aoms/1177729032: garbling and all decision losses are prior art. Primary DOI endpoint unavailable in this pass; bibliographic record and the explicit statement in the 2025 review Unique Information Through the Lens of Channel Ordering (Entropy 27, 29, §3, DOI 10.3390/e27010029) checked. Our exact physical substitution uses flux log-sum in addition to ordinary garbling; do not claim a new Blackwell theorem.
- Horowitz–Esposito (2014), arXiv:1402.3276, §III Eqs. 8–11 read; Dechant (2022), arXiv:2110.01141, §§IV–V inspected. These supply the established entropy/learning balance and fixed-activity transport ingredient. Esposito (2012), arXiv:1112.5410, abstract checked, is closest coarse-graining thermodynamics; compare channel aggregation in full before claiming novelty of §2.
- Sun–Cyr, arXiv:1806.06243 (2018), abstract checked; arXiv:1812.07241 (2018/2019), §IV-D inspected, optimize age-dependent information over sampling policies. Shisher–Sun–Hou, Timely Communications for Remote Inference, arXiv:2404.16281 / DOI 10.1109/TNET.2024.3408673, abstract checked, is directly relevant to general task-specific age scores. Age scores and Markov information decay are prior art; the new claim to assess is the finite reciprocal-memory power-limited response-region theorem, not the integrands or sampling scheduling.
- Dobrynin–Stroujkova, arXiv:2611.20248v1, 15 Nov 2026, abstract checked in this pass; held-sensor log hierarchy is theirs, see existing supplement-reading note and RO1–RO5. We do not attribute the fixed-channel pulse results to that preprint or claim its full model solved. Full supplement re-review remains a gate.
- Censi, A Mathematical Theory of Co-Design, arXiv:1512.08055v7, abstract checked: compositional feasibility/Pareto regions are established. Boyd–Mandal–Crutchfield, Phys. Rev. X 8, 031036 (2018), abstract checked: structural thermodynamic costs of modular implementation are relevant. No new universal co-design formalism or complete lifecycle work theorem.
- Prior-art gate T5 remains open for K8, S27/noisy masking and all new claims. This is a targeted source comparison, not proof of novelty or external peer review.

Run python 04_Experiments/check_access_unification.py. Author run: 36 exact rational access simulations, generator/garbling and stationary identities, exact mixing bounds in a source class with a stationary reset component; resolved entropy inequalities checked with floating logs. Nine exact rare-block resolvent checks, including generally nonreversible sources; exact two-bit stage sums; four finite-f numerical two-task examples with positive reverse rates and E_s=20θ; directed-chain optimization checks for K=2,3,5,9,17. All passed. The upper theorem and attainment are analytical and do not rely on numerical optimization. No formal verification or independent referee.

**Next research gate:** separate adversarial review of §2 (physical accounting/contexts), §3 (matched marginals and uniform f² error), §4 (shared-weight upper bound and reciprocal limit), §6 (prior ties). The new framework integrates the three research families but does not yet close the general temporal coupling/state-order gap, finite-power/finite-size realization of the full frontier, work-priced abstraction order without a rate floor, or transfer to materially distinct physical substrates. Those are focused next questions, not reasons to add disconnected special cases.
