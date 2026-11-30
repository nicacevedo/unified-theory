# Rare observations: removing two rate-cap assumptions

**30 November 2026.** This note addresses two explicit open questions in Dobrynin and Stroujkova, [Logarithmic thermodynamic cost of prediction from rare observations](https://arxiv.org/abs/2611.20248), preprint v1, 15 November 2026, Supplement §S11. Their model and asymptotic constructions are prior art. The following are independent author derivations of extensions to that model, not independently reviewed or externally validated. We examined the main model, §S4–S9 and §S11 of the preprint PDF. Do not claim novelty for their original results. The upper bounds here do not require a uniform memory exit-rate cap.

## 1. Setting and exact stationary identities

Use r>0 for environmental correlation decay (their lambda=2 gamma). Fair Y∈{-1,+1} flips at r/2. A held sensor Z∈{-1,+1} refreshes at f>0 with accuracy parameter 0<eta<=1, so its state-changing rate is f(1-eta YZ)/2. Only Z drives the finite autonomous memory M, with arbitrary finite time-homogeneous generators W_z for each held value. No timestamps, sampling pulses, direct Y access, feedback, free recording, or simultaneous sensor-memory jumps. Rates may depend on f and may diverge as f->0; each individual generator is finite. Count resolved reciprocal memory-channel work/heat at one bath theta=k_B T, as in their Eq. (2); include source-switching work if instead realizing variable energy landscapes. Total P=f E_s+P_m with fixed E_s>0 for the low-power statement. Positive stationary support for retained memory states follows because the autonomous (Y,Z) process is irreducible even at eta=1 while M is fixed (and rates are finite). Reducible prepared memories may be treated by their retained stationary support. Infinite memory work is irrelevant to finite-budget optimization.

Define row masses a_z(i)=Pr(Z=z,M=i), b_z(i)=E[Y 1{Z=z,M=i}], p=a_++a_-, c=b_++b_-. Sensor marginal is fair; a_z sums to 1/2. Stationarity gives (the preprint's S4.2–3)
    0=a_z W_z+f(a_-z-a_z)/2+f eta z c/2,
    0=b_z W_z-r b_z+f(b_-z-b_z)/2+f eta z p/2.
Write x=f/r. Let L0 be the generator on (Z,M) with the same W_z and independent symmetric sensor flips f/2. Then the combined signed row b is (f eta/2)(p,-p)(r I-L0)^(-1), with blocks ordered +,-. Since e^(t L0) is stochastic, ||b||_1<=eta x by the resolvent integral. In particular ||c||_1<=eta x. This reproduces their bias budget without a cap.

For a future environmental target Y_(t+tau), tau>=0, define q=exp(-r tau), Phi(s)=[(1+s)ln(1+s)+(1-s)ln(1-s)]/2. For any observation O available at t (memory or joint sensor-memory), the predictive information G_tau=E Phi(q E[Y_t|O])<=Phi(q) C_O, C_O=E E[Y_t|O]^2, by the nonnegative even Taylor coefficients of Phi (continuity at endpoints). This is the squared posterior metric used by our project. It also gives G_tau>=q² C_O/2. For any fixed finite tau the two metrics have the same asymptotic order.

## 2. Two states: a cap-independent posterior bound

For either memory state i, put p_i=Pr(M=i)>0 and let u_z be the entrance rate from the other state, v_z the exit rate, k_z=u_z+v_z. Stationary mass balance at (z,i) has memory term u_z/2-k_z a_z(i). The outgoing sensor flux is <= f a_z(i) and incoming is nonnegative. Therefore
    u_z <= 2(k_z+f)a_z(i) <= 2p_i(k_z+f).
This uses stationarity at each sensor block, not a bound on k_z.

In the auxiliary L0 dynamics, initialize the memory with law p, sensor fixed at either sign. Conditional on any complete auxiliary sensor path, its probability m(t) of occupying i obeys m'=u_z-k_z m, m(0)=p_i. The barrier g(t)=2p_i(1+ft) starts above p_i, and whenever m=g(t), m'<=2p_i f=g'. Scalar comparison (or integrating factor) gives m(t)<=g(t) for every sensor path, including paths with arbitrarily fast memory kinetics. This upper bound need not be below 1 to be valid. The two conditional probabilities for the two initial signs are nonnegative, so their absolute difference is <=g(t), not 2g(t). Integrating the resolvent identity gives
    |c_i| <= (f eta/2) integral_0^infinity exp(-rt) 2p_i(1+ft) dt
          = p_i eta x(1+x).
Thus every retained two-state posterior satisfies
    |E[Y|M=i]| <= min(1,eta x(1+x)).
It follows that C_M<=eta² x²(1+x)² and G_tau<=Phi(q) eta² x²(1+x)² for any finite rates, even with eta=1. This is uniform over rate sequences diverging as f decreases. The original preprint's S8 upper bound used a uniform exit cap; this proof replaces that step. Its fixed finite-rate two-state lower construction still applies, so (using P_m>=0 below, E_s>0 and fixed eta,tau) its Theta(P²) law remains valid without the cap, for memory-only readout. It does NOT apply to joint sensor-memory readout or arbitrary input access.

## 3. General memory: clipped entropy restores the logarithmic bound at perfect accuracy

This addresses the preprint's other explicit open rate-cap question (eta=1). The key is to charge only truncated ensemble separation, avoiding a need to bound every individual environmental posterior away from +/-1.

First P_m>=0: the joint autonomous input (Y,Z) has a fixed stationary marginal, and its evolution contracts the KL divergence of the full stationary law from the product of its input and memory marginals. The input contribution to the stationary memory/input mutual information is therefore nonpositive. Memory partial entropy production is nonnegative by the paired flux inequality. The standard stationary entropy balance gives P_m/theta=ell+sigma_M>=0 (K8 identity with the joint input; no assumption of input reversibility needed, nor positive reverse rates on input edges). This is memory heat/work only, not total input dissipation.

Set L=ln(1/x)>=10, T=L/2, r_z=2a_z, and let
    J_T = sum_i (r_+(i)-r_-(i)) clip(ln(r_+(i)/r_-(i)),-T,T).
The untruncated sensor contribution to the Shannon entropy change of (Z,M) is
    H_Z = (f/2) sum_i (a_+(i)-a_-(i)-eta c_i) ln(a_+(i)/a_-(i)).
Stationarity and log-sum on memory fluxes give P_m/theta>=H_Z. Write a=a_+(i), b=a_-(i), l=ln(a/b). In replacing l by clip(l), a negative remainder can occur only if a-b-eta c_i has sign opposite l. Its absolute value is at most 2 min(a,b)|l|<=2 max(a,b)/e, since |eta c_i|<=a+b. Sum max(a,b)<=1. The clipped term involving c is bounded by eta T||c||_1. Consequently
    P_m/theta >= f J_T/4 - f eta T||c||_1/2 - f/e,
    J_T <= 4P_m/(theta f)+2 eta T||c||_1+4/e
         <= 4P_m/(theta f)+3.
The final inequality uses Lx<=1 and 4/e<2. No dependence on the number of states or a maximum rate. The entropy comparison remains valid with arbitrarily large untruncated log ratios. This is why the cap can be removed.

To use J_T, define K_z=r(rI-W_z)^(-1), a stochastic frozen-memory resolvent. From the stationary equations,
    b_z = eta x z p K_z/2 + e_z,
    sum_z ||e_z||_1 <= x sum_z ||b_z||_1 <= eta x²,
    ||r_z K_z-r_z||_1 <= ||r_z W_z||_1/r <= 2x.
Indeed ||r_z W_z||_1 <= f(||a_z-a_-z||_1+eta||c||_1)<=2f for x<=1. This sharper remainder order follows directly from the equations, not a mixing assumption.

We prove the stronger bound for joint readout O=(Z,M), which also bounds memory readout by conditional Jensen. Define A_z={i: |b_z(i)|/a_z(i)>1/L}. From the bias budget, each a_z(A_z)<=eta x L. Thus (r_z K_z)(A_z)<=B=2x(L+1). Let h_z=sum over i with r_-z(i)>exp(T) r_z(i) of r_-z(i). These two tail sets are disjoint across directions, and by definition of clipped symmetric divergence,
    h_++h_- <= J_T/[T(1-exp(-T))].
On the complement, r_-z(i)<=exp(T)r_z(i). Positivity of K_z gives
    (r_-z K_z)(A_z) <= exp(T) B+h_z.
Since p=(r_++r_-)/2, summing both signs gives
    sum_z (p K_z)(A_z) <= B(1+exp(T)) + J_T/[2T(1-exp(-T))].
Outside A_z, each b_z²/a_z<=|b_z|/L; inside, b_z²/a_z<=|b_z|. Combining with the resolvent expression,
    C_(Z,M) <= eta x/L + eta x/2 [B(1+exp(T))+J_T/(2T(1-exp(-T)))] + eta x².
For L>=10, 1-exp(-T)>=1/2, Lx<=1, and L B(1+exp(T))<=4. For the last bound note 2L(L+1)(exp(-L)+exp(-L/2)) decreases for L>=10 and is <4 at 10 (e^5>100). Hence
    C_M <= C_(Z,M) <= eta x(4+J_T)/L
                    <= eta [7f+4P_m/theta]/[r ln(r/f)].
The same inequality times Phi(q) bounds G_tau. This directly yields, for P<r E_s exp(-10),
    G_tau <= (Phi(q) eta/r) max(7/E_s,4/theta) P / ln(r E_s/P).
All constants are uniform in the finite memory order, graph, escape rates and relaxation times. It holds at eta=1 as well as eta<1, and with joint sensor-memory readout. It is an upper bound, not a solution of the exact finite-power optimization. Combined with the preprint's existing bounded-rate three-state lower construction (§S9), the logarithmic order remains optimal in the enlarged uncapped class at fixed E_s>0, eta>0 and finite tau. We checked the stated construction and formulas but did not independently re-prove all of its asymptotic coefficients here.

The proof also gives P_m/theta >= (r L C_(Z,M)/eta-7f)/4. In particular retaining C>=c0 f/r at fixed c0>0 requires order f ln(r/f) memory work even if acquisition is free. The power-scaling theorem itself needs E_s>0. No universal conversion of coupling to dissipation, no feedback, no general continuous/quantum memories or timestamped sampling is implied. The cutoff is removed only for finite generators (unbounded across a family), not arbitrary explosive processes.

## 4. Verification and research significance

Run node 04_Experiments/check_rare_observation_extensions.js. 88 exact rational stationary models, 48 exact cap-free two-state posterior checks, 48 perfect-sensor models, including 8 rare-state examples of the preprint topology. Rates span many decades and sampling rates down to 10^-9 (r=1). Maximum observed two-state bias/bound 0.9999999877916521; joint capacity/bound 0.021273010561177242. Entropy comparisons involving logs were checked in floating point; these do not establish universal proofs. No Lean verification. The inequalities in §§2–3 are analytical. All require independent review; do not contact the authors or submit claims without user approval.

This is particularly relevant to the unified-theory question: the access protocol (held value without timestamp) makes a third physical state necessary for the better low-power scaling, even when arbitrary finite transition speeds are allowed. The state threshold and original lower constructions are Dobrynin–Stroujkova's; the new work is the elimination of both stated cap assumptions. Direct access to Y is a different benchmark, for which the project's tracking frontier need not exhibit the same logarithmic cost. This is a useful literature-led comparison of distinct physical computational mechanisms and their information access, not a contradiction or a universal state-count law. The old and new work should be integrated into Paper I's scope/novelty discussion and Paper II's task-dependent necessity discussion.
