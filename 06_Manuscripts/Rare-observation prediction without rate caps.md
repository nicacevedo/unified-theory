# Rare-observation prediction without a uniform kinetic rate cap

Working manuscript for technical review — 3 December 2026. No submission, authorship assignment, priority clearance, or human refereeing. Consolidates RO1–RO4, not new numbered results. Baseline 4297651e97fd1d16d901fa054b6b9196c32ddfa5. [Original proofs](../03_Theory/Rare%20observations%20without%20rate%20caps.md); [exact lag solution](../03_Theory/Quantitative%20interface%20continuation.md). The source paper is Dobrynin and Stroujkova, arXiv:2611.20248v1 (15 Nov 2026). Its abstract was retrieved again; this session could not retrieve the supplement from arXiv or mirrors. Section-level attributions below are inherited from the earlier repository primary-text audits, and require final source-version confirmation.

## Abstract

A finite autonomous memory driven by a binary sample-and-hold sensor can retain predictive information about a rapidly changing environment at a logarithmically reduced low-power rate. We remove two uniform kinetic-rate assumptions identified in Dobrynin and Stroujkova's rare-observation model. A stationary entrance-rate comparison yields a uniform two-state memory-only squared-posterior bound even for sequences with diverging transition rates. A clipped entropy estimate yields the logarithmic upper order for arbitrary finite memory order and rates at perfect sensor accuracy, including joint sensor-memory readout. Exact finite-state constructions establish the role of the readout interface: the logarithmic order requires at least three memory states for memory-only readout, but two suffice with joint readout. These are results for a specified autonomous finite Markov model and accounting boundary; neither free timestamp access nor finite-power optimality is implied.

## 1. Model

A fair sign Y flips at rate r/2, so its correlation decay rate is r>0. A held sign Z flips at f(1−ηYZ)/2, where f>0 and 0<η≤1. A finite memory M evolves with generator W_z conditional only on the current held sign z. Fix r, η, temperature energy θ=k_B T, positive acquisition energy E_s and finite prediction horizon τ≥0. Each individual generator is finite and time homogeneous; sizes and rates may vary with f or the power budget. There are no direct Y-dependent memory transitions, feedback, observation-event pulses, timestamp readout, or simultaneous sensor-memory jumps. A stationary law need not be unique. Retain only memory states with positive stationary mass; both sensor signs have positive mass at each retained state, since the autonomous (Y,Z) chain is irreducible even at η=1 and all exit rates are finite.

Memory power P_m is θ times the stationary resolved-channel medium entropy flow, using reciprocal memory rates and including the source-switching work if using energy landscapes to realize those rates. Finite-power models with positive stationary flux require finite reverse-channel heat. Intrinsic environmental and sensor maintenance beyond f E_s, readout hardware, and fabrication are not charged. Total modeled P=f E_s+P_m. All logarithms use dimensionless ratios. By contraction of I((Y,Z);M) under the autonomous input generator, the stationary memory contribution to this mutual information is nonnegative. Memory partial entropy production is also nonnegative; the stationary memory marginal entropy balance gives P_m/θ=σ_M+İ_M≥0. This is not an assertion about total physical input dissipation.

Define a_z(i)=Pr(Z=z,M=i), b_z(i)=E[Y 1{Z=z,M=i}], p=a_++a_-, c=b_++b_-, x=f/r, q=e^(−rτ), and Φ(s)=[(1+s)ln(1+s)+(1−s)ln(1−s)]/2 with endpoint continuity. For readout O let C_O=E[E[Y|O]^2]. By autonomy G_τ(O)=I(Y_(t+τ);O_t)=E Φ(q E[Y|O]). Positive even Taylor coefficients yield q² C_O/2≤G_τ≤Φ(q) C_O. Thus fixed finite τ preserves scaling order.

Stationary row identities are
```
0 = a_z W_z + (f/2)(a_−z−a_z+η z c)
0 = b_z W_z − r b_z + (f/2)(b_−z−b_z+η z p).
```
Let L_0 be the auxiliary generator on (Z,M) with the same W_z but independent fair sensor flips f/2. Then b=(fη/2)(p,−p)(rI−L_0)^(-1) in +,− block order. The integral of the stochastic semigroup gives ||b||_1≤ηx and ||c||_1≤ηx.

## 2. Two states, arbitrary finite rates (RO1)

For either retained state i of a two-state memory, write p_i>0, and let u_z be its entrance rate from the other state, v_z its exit rate, k_z=u_z+v_z. The memory contribution to a_z(i) is u_z/2−k_z a_z(i). Sensor outward flux is at most f a_z(i), and inward flux is nonnegative. Thus u_z≤2(k_z+f)a_z(i)≤2p_i(k_z+f).

In the L_0 auxiliary process start the memory with law p and fix the initial sensor sign. Conditional on any sensor path, its probability m(t) of occupying i solves m'=u_z−k_z m, m(0)=p_i. Put g(t)=2p_i(1+ft). Then (m−g)'≤−k_z(m−g)−2p_i ft k_z≤−k_z(m−g), and m(0)−g(0)<0. Integrating gives m≤g even with arbitrarily large finite rates and arbitrary sensor switches. Both initial-sign probabilities lie in [0,g], so the absolute difference is at most g, not 2g. By the signed resolvent,
```
|c_i| ≤ (fη/2) ∫_0^∞ e^(−rt) 2p_i(1+ft) dt
      = p_i η x(1+x).
```
Consequently C_M≤η²x²(1+x)² and G_τ(M)≤Φ(q)η²x²(1+x)². The same is trivial for a one-state memory. Since f≤P/E_s, this implies O(P²) uniformly over all admissible two-state families.

At fixed f, taking a fast copy memory with forward rate R and reverse rate 1 under Z=+, mirrored under Z=−, yields M→Z as R→∞. Each finite R is admissible. C_Z=(η x/(1+x))², so the leading constant in the **f-normalized** unrestricted-rate posterior bound is sharp. This is not sharpness of a power-normalized coefficient.

## 3. Uniform logarithmic converse (RO2/RO3)

Write L=ln(1/x)≥10, T=L/2, r_z=2a_z, and J_T=Σ_i(r_+(i)−r_-(i))clip(ln(r_+(i)/r_-(i)),−T,T). The sensor contribution to the Shannon entropy change of (Z,M) is
```
H_Z=(f/2) Σ_i (a_+(i)−a_-(i)−η c_i) ln(a_+(i)/a_-(i)).
```
The stationary aggregated (Z,M) memory contribution is −H_Z. The memory partial entropy inequality on those aggregated fluxes gives P_m/θ≥H_Z (resolved channels may be retained before the log-sum). Let a=a_+(i), b=a_-(i), l=ln(a/b). A negative remainder on clipping l occurs only when a−b−ηc_i has opposite sign to l; since |ηc_i|≤a+b its magnitude is at most 2 min(a,b)|l|≤2 max(a,b)/e. Summing and using ||c||_1≤ηx yields
```
P_m/θ ≥ f J_T/4 − fηT||c||_1/2 − f/e,
J_T ≤ 4P_m/(θ f)+3,
```
where Lx≤1. No bound on any individual posterior or rate is needed.

Set K_z=r(rI−W_z)^(-1), a stochastic matrix. The stationary equations imply b_z=ηxz pK_z/2+e_z with Σ_z||e_z||_1≤ηx², and ||r_zK_z−r_z||_1≤2x. For A_z={i:|b_z(i)|/a_z(i)>1/L}, the bias budget gives a_z(A_z)≤ηxL, so (r_zK_z)(A_z)≤B=2x(L+1). Let h_z be r_−z mass on {r_−z>e^T r_z}. The two directed tail sets are disjoint, so h_++h_-≤J_T/[T(1−e^(−T))]. Positivity of K_z gives (r_−z K_z)(A_z)≤e^T B+h_z. Since p=(r_++r_-)/2,
```
Σ_z(p K_z)(A_z) ≤ B(1+e^T)+J_T/[2T(1−e^(−T))].
```
The squared posterior contribution outside A_z is ≤|b_z|/L; inside it is ≤|b_z|. The resolvent representation therefore gives
```
C_(Z,M) ≤ ηx/L + (ηx/2)[B(1+e^T)+J_T/(2T(1−e^(−T)))] + ηx²
         ≤ ηx(4+J_T)/L
         ≤ η(7f+4P_m/θ)/(r ln(r/f)).
```
For the second inequality use 1−e^(−T)≥1/2, Lx≤1, and LB(1+e^T)≤4: the latter expression is 2L(L+1)(e^(−L)+e^(−L/2)), decreasing for L≥10 and below 4 at 10. Conditional Jensen gives C_M≤C_(Z,M). Thus for P<r E_s e^(−10) either readout satisfies
```
G_τ ≤ (Φ(q)η/r) max(7/E_s,4/θ) P/ln(r E_s/P).
```
Equivalently P_m/θ≥(r L C_(Z,M)/η−7f)/4, useful even without charging acquisition at fixed f. The power-budget conclusion itself uses E_s>0.

## 4. Matching orders and the reader-accessible distinction

### Exact lag construction for two memory states (existing RO4)

Use sign memory M with mismatch-correction rate d>0 and matched-to-mismatch rate εd, ε>0. Global sign reversal gives vanishing odd moments. Put A=E[YZ], B=E[YM], D=E[ZM]. Generator balance gives
```
A=ηf/(r+f),
B=d(1−ε)A/[r+d(1+ε)],
D=[fηB+d(1−ε)]/[f+d(1+ε)].
```
The stationary density is (1+yzA+ymB+zmD)/8. Thus C_M=B² and
```
C_(Z,M)=(A+B)²/[2(1+D)]+(A−B)²/[2(1−D)],
P_m/θ=(d/2)[1−D−ε(1+D)] ln(1/ε)
     =(f/2)(D−ηB) ln(1/ε).
```
First, fixing ε∈(0,1) gives B/f→positive constant and P=Θ(f), establishing the two-state memory-only lower order Ω(P²). With a single memory state joint readout simply gives C_Z=A² and P=f E_s.

Second, choose ε=af, a>0 with units of time. Then (1−D)/f→h=1/d+2a, (A−B)/f→η/(r+d), and P_m/[θ f ln(1/(af))]→1/2. Consequently C_(Z,M)/f→η²/[2h(r+d)²]>0. More precisely,
```
G_τ/f → (h/2) Φ(qη/[(r+d)h]),
G_τ ln(P_ref/P)/P → (h/θ) Φ(qη/[(r+d)h]).
```
The latter is the coefficient of this construction, not an optimized coefficient. The rare mismatch configurations are visible to a joint reader but not to the memory-only reader.

### Three-state lower order for memory-only readout: direct limit of the existing rare-state topology

Use the topology already in check_rare_observation_extensions.js and the original note's reproduction of the source mechanism. For fixed u,d>0, ε=af, states 0,1,2. Under +, forward edges 0→1 at u and 1→2 at d; under −, edges 2→0 at u and 1→0 at d. Reverse each edge at ε times its forward rate. All other edges absent. For f>0 the joint chain is irreducible and all charged edges are reciprocal.

As f→0, every stationary subsequential limit has sensor-block mass 1/2 at the unique absorbing state of its limiting W_z: a_+(2)→1/2, a_−(0)→1/2. The bias budget gives b=O(f). Mass balance at (+,0) yields a_+(0)/f→1/(4u), at (+,1) yields a_+(1)/f→1/(4d)+a/2, and at (−,1) yields a_−(1)/f→a/2. To see the first, divide u a_+(0)=εu a_+(1)+(f/2)(a_−(0)−a_+(0)+ηc_0) by f; the two subsequent limits follow from d+εu times a_+(1)=u a_+(0)+εd a_+(2)+the sensor term and d a_−(1)=εd a_−(0)+the sensor term. The latter two sensor terms divided by f vanish. Likewise a_−(2)/f→1/(4u)+a/2, because the reverse edge from 0 to 2 contributes εu a_−(0). The corresponding net forward current is still asymptotic to f/4. Hence p_1/f→1/(4d)+a>0.

The frozen-resolvent identity in §3 gives b_z/f→η z p^0(rI−W_z^0)^(-1)/2, where p^0=(1/2,0,1/2) and W_z^0 is the forward-only limiting generator. For W_+^0 the integrated occupation of state 1 starting from 0 is u/[(r+u)(r+d)], and starting from 2 it is zero. For W_-^0 neither starting state reaches 1. Thus c_1/f→ηu/[4(r+u)(r+d)]>0. In particular p_1(c_1/p_1)^2 is asymptotic to a strictly positive multiple of f, proving Ω(f) squared-posterior benefit. The three net forward currents on (+,0→1), (+,1→2), (−,2→0) divided by f converge to 1/4 each by the displayed balances, whereas (−,1→0) has zero leading current. Every edge has ratio 1/ε. Hence P_m/[θ f ln(1/ε)]→3/4. The rare-state topology attains Ω(P/ln(P_ref/P)). This is a self-contained lower-order reproduction, not a new mechanism or a claim to the source's optimized coefficient.

All lower-order statements are budget statements: at any sufficiently small budget choose f proportional to P for the fixed-ratio design or to P/ln(P_ref/P) for the rare-state design, with sufficiently small fixed constant. With at most n states the classes are nested. Combining with §§2–3:
| Memory order | Memory alone | Joint sensor and memory |
|---|---|---|
| 1 | 0 | Θ(P²) |
| 2 | Θ(P²) | Θ(P/ln(P_ref/P)) |
| ≥3 | Θ(P/ln(P_ref/P)) | Θ(P/ln(P_ref/P)) |

## 5. Discussion and priority boundary

The original held-sensor model, hierarchy under a cap, logarithmic mechanism, three-state construction, and imperfect-sensor uncapped general-memory result belong to Dobrynin and Stroujkova. Earlier repository reviews identify S11's open questions as the uncapped two-state converse at all η and uncapped uniform converse at η=1; S7.2 anticipates joint readout. Our candidate novelty is the two cap-removal arguments, sharp leading f-normalized RO1 bound, and explicit verified joint-readout lower construction. Do not claim the hierarchy itself new or treat pulse access as the same model. The three-state reproduction is included solely to make the order statement independent of numerical extrapolation. Higher memory order does not automatically substitute for physical access, and the readable joint states are not free hardware.

Limitations: no uniform bound on actual rate/energy span, no matched sensor/decoder lifecycle costs, no feedback or time-dependent control, no continuous/quantum state extension, no optimal finite-P coefficient. RO2 constants are not sharp. The Θ statements are asymptotic, fixed η,r,E_s,τ. A finite-state likelihood-ratio model with η=1 need not have finite total input entropy production; only the declared memory boundary is used. No broad claim of a universal computational law.

## 6. Verification and remaining gates

This session re-derived stationary identities, entrance barrier, clipped entropy constants, exact lag moments, and the three-state lower-order perturbation above from the original topology. Prior [Report F](../07_Reviews/2026-12-02%20Repository-wide%20assessment/reports/F%20-%20Rare%20observations%20and%20pulse%20memories.md) and prior author scripts support the results but are AI checks, not human review. No fresh full-suite execution in this manuscript revision. Check the new exposition and lower-order reproduction against the original PDF/S9/S11; direct PDF access failed in this session. Before outreach or submission, confirm latest preprint version and priority, independently review proofs and accounting, reproduce the pinned scripts, and obtain project-owner decisions on authorship/outreach. No contact made.
