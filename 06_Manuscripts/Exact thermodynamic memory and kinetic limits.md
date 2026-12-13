# Exact thermodynamic memory and kinetic limits for rare-pulse prediction

Technical manuscript draft — revised 12 December 2026. Review draft; no submission or priority clearance. Full derivations and certificate algorithm: [technical supplement](Technical%20supplement%20-%20rare-pulse%20frontiers.md). Consolidates existing results from research/interface-continuation-20261130 at 4297651e97fd1d16d901fa054b6b9196c32ddfa5. [Sharp coefficient](../03_Theory/Sharp%20pulse%20asymptotics.md), [general task region](../03_Theory/Access-constrained%20computational%20equivalence.md), [finite-order and kinetic proofs](../03_Theory/Exact%20memory%20order%20and%20kinetic%20frontiers.md). No new numbered claims.

## Abstract

We study stationary predictive tasks for finite autonomous Markov sources observed at independent Poisson times by a finite persistent memory, with source-independent dynamics between observations. We establish exact leading small-power performance regions under two separately specified resource boundaries: resolved reciprocal Markov jump channels and ideal repeated interactions with charged unit preparation. The common statistical response is constrained by the logarithmic cost of rare predictive records. For convex locally flat posterior benefits the unrestricted optimum is determined by the ideal age-dependent response integral. At fixed memory order, a real source eigenmode admits an exact posterior-partition variational formula over arbitrary memory topologies; for squared posterior benefit its relative coefficient is 1−1/K for K persistent labels. With unrestricted finite order and fixed background exit ceiling Γ the relative squared coefficient is 2Γ/(2Γ+r), where r is the mode decay rate. These are separate asymptotic frontiers, not the joint finite-budget optimum. For a binary source we also derive finite-budget converses and exact rational certificates: three persistent labels outperform every two-label memory at one nonzero matched budget for both squared posterior and predictive mutual information at every finite prediction horizon, in each resource model separately. A single fixed three-label reset witness suffices for all horizons in each class. The charged-collision witness pays the full ideal preparation free energy of fresh units without recovery credit. The results distinguish statistical representation, physical memory order and implementation cost; they neither price the complete acquisition/control apparatus nor establish finite-duration physical or hardware-size optima.

## Introduction

A changing environment can be predicted only through the observations a device can acquire and the distinctions its memory can preserve. The statistical value of an observation and the resource cost of retaining a usable record are different quantities. Prior studies connect nonpredictive memory to dissipation (Still et al., 2012), finite predictive/generative representations to thermodynamic costs (Boyd–Mandal–Crutchfield, 2017–2018; Garner, 2021), and cellular prediction to multiple physical resource limits (Govern–ten Wolde, 2014; Tjalma et al., 2023). In the rare-observation regime Dobrynin–Stroujkova (2026) derive a logarithmic cost law for held-sensor chemical memories; Gorle–Weissman (2026) characterize ideal Poisson observation filtering. Here the access contract is different: independent observation attempts apply a mark-conditioned memory update, while between attempts memory dynamics are source-independent. We ask for the optimal benefit over arbitrary finite memory topologies at a fixed acquisition price, under explicit thermodynamic boundaries.

Our contributions are (i) exact limiting benefit regions, not only a scaling order, (ii) topology-independent sharp restrictions from finite persistent order and from a kinetic exit ceiling, and (iii) reproducible finite-budget separations with the same acquisition and power constraints. These results use established entropy-production, repeated-interaction, mixing and finite-memory methods; the specific optima and certified separations are the originality candidates. The proof separates the statistical experiment from its physical implementation, and the two cost models are compared only within their own declared boundaries. We do not assume optimality of a particular chain topology in advance. The full proof supplement is organized by these contributions, without requiring the historical project notes.

## 1. Scope and notation

Let X have fixed irreducible finite generator Q, prior π. Independent Poisson attempts at rate f>0 produce marks o with probability O(x,o); ρ_o=Σ_x π_x O(x,o)>0, ν_o(x)=π_x O(x,o)/ρ_o. At an attempt apply a state-dependent row-stochastic memory kernel K_o; between attempts memory evolves by source-independent W. Each individual architecture is finite; rates may diverge across a family. W is reciprocal in both models; reciprocal K_o are required only in the resolved-jump model below. K counts persistent memory labels, not all instantaneous memory-plus-unit or control configurations. The stationary joint mass U (source rows) need not be unique; discard zero-mass labels. Put p=1^T U, J[x,j]=Σ_i,o U[x,i] O(x,o) K_o(i,j), u=1^T J. Let θ=k_BT and E_s>0 be a fixed acquisition price for every attempt, including null/discarded attempts. Budget B bounds P=f E_s+P_m, where P_m is the memory resource charge in the selected model. R (resolved jumps): P_m is mean resolved-channel memory medium heat, with reciprocal support for W and K_o and log rate ratios as declared local-detailed-balance increments. C (ideal collisions): independent fresh mark-conditioned finite units, conditionally product with memory, undergo an invertible joint label transformation at each instantaneous attempt; charge background driving, exact collision work and net conditional unit free-energy consumption, with no recovery of correlations. At most credit outgoing conditional marginal free energy; the attaining examples instead charge full incoming equilibrium-relative preparation and discard outgoing units without credit. Unit spectra are fixed during each interaction; memory energies are source-independent. No persistent external state, feedback, or extra timing/readout access is supplied. Exclude intrinsic source maintenance, fabrication, preparation of stationary components, physical decoder, and costs of triggering/handling the mark beyond declared acquisition or explicitly charged overhead. Ideal collisions and resolved jumps need not have equal finite-power costs or nested feasible regions. An effective total exit cap concerns the jump process, not intra-collision/control rates. Distinguish this model from a sample-and-hold sensor with source-dependent rates between samples; see the separate [held-sensor manuscript](Rare-observation%20prediction%20without%20rate%20caps.md).

Write π, ν_o, p and u as rows and Q,W as row generators; in joint arrays a source posterior is the transpose of a column divided by its mass. For the unrestricted and kinetic theorems assume a fixed finite family of nonnegative continuous convex posterior benefits g_l with g_l(π)=0, global Hölder exponent 1/2<β≤1 (common exponent can be chosen), and local bound g_l(ν)=O(||ν−π||_1^(1+α)) with α>0 on the compact closed convex hull of π and all propagated observation posteriors ν_o exp(tQ). The fixed-order scalar theorem uses its own weaker regularity assumptions in §3. Set G_l=Σ_i p_i g_l(U[:,i]/p_i). Includes squared posterior means and predictive mutual information at fixed horizon. A prior-tied zero-one decision may not satisfy local flatness and is excluded from the logarithmic theorem. For each declared class separately, let R(B) denote the downward closure in the nonnegative orthant of ln(P_ref/B)G/B, with P≤B and fixed positive reference P_ref, over all stationary designs in that class. Include all permanent labels of any freely prepared disconnected components in K; initialization and mixing time are not charged here. Limits are of closures in Hausdorff distance as B↓0. This is a supremum over parameter-dependent architectures, not a limit of one fixed generator.

## 2. Unrestricted frontier and common proof: cost and statistical response

**Theorem 1 (unrestricted frontier).** Under §1's full-posterior regularity and either declared cost model, allowing all finite persistent memory orders and arbitrary finite rates, the closed normalized feasible regions converge in Hausdorff distance to the nonnegative downward closure of the convex hull of zero and I(o)/θ, where I_l(o)=∫_0^∞ g_l(ν_o exp(tQ))dt. All model parameters other than the design and f are fixed as B↓0. No uniform rate/affinity ceiling or additional growing per-attempt overhead is assumed. This is a coefficient supremum, not a finite-budget optimum.

### Shared arrival-cost inequality

Let ell(U) be the rate of information loss from autonomous source transitions, minus the source contribution to dI(X;M)/dt, nonnegative by data processing; let sigma_W be the nonnegative partial entropy production of the background channels. All entropy quantities use nats. For R, resolved pulse flow F(x,o,i,j)=U[x,i] O(x,o) K_o(i,j), with reversal swapping memory labels and including null updates, is a probability distribution. Stationary joint entropy balance gives

    P_m/θ = ell + sigma_W + f D(F||F^rev)
          ≥ f D(J||U) ≥ f D(u||p).

This is not an upper or lower statement about pulse medium heat alone.

For C, let q_x=Pr(M=.|X=x), q'_(xo)=q_x K_o, k_o the incoming unit law, a_(xo) the outgoing marginal, w_(xo)=π_x O(x,o). Conditional product input and joint bijection preserve total conditional entropy:

    H(q'_(xo))−H(q_x)+H(a_(xo))−H(k_o)=I_(xo)(M':unit').

The instantaneous Poisson contribution to Shannon entropy is f Σ w [H(q')−H(q)+D(q'||q)]. Stationary energy balance and conditional unit free-energy accounting give, with optimistic conditional outgoing marginal credit,

    P_m/θ = ell + sigma_W + f Σ_(x,o) w_(xo) [D(q'_(xo)||q_x)+I_(xo)(M':unit')]
          ≥ f D(J||U) ≥ f D(u||p).

Discarding a unit rather than crediting its outgoing marginal free energy above the Gibbs state for its fixed spectrum adds nonnegative conditional relative entropy cost. Additional nonnegative overhead only raises the cost. These identities are the conditioned classical application of established continuous information-flow and repeated-interaction thermodynamics (Horowitz–Esposito 2014; Strasberg et al. 2017, Eq.107, arXiv:1610.01829v3 §V.1.2). See [full collision argument](../03_Theory/Conditioned%20collision%20thermodynamics%20and%20convex%20posterior%20flow.md). The common asymptotic proofs use only the shared arrival inequality; the stronger reversed-flux inequality of R is not assumed in C.

Stationarity gives the exact age integral

    U = ∫_0^∞ f exp(−ft) exp(tQ^T) J exp(tW) dt,
    p exp(tW) ≤ exp(ft) p.

Finite-source mixing gives ||U−π⊗p||_1=O(f) uniformly over memory parameters. Apply the same pulse rule to π⊗p to obtain J0=Σ_o ρ_o ν_o^T (pK_o), then transport only its memory marginal to u with a maximal coupling T. The comparator Jbar=J0 T has the same marginals as J and ||J−Jbar||_1=O(f). All columns of J−Jbar sum to zero; applying source mixing once more in the age integral gives ||U−Ubar||_1=O(f²), with identical p. Ubar is a garbling of the ideal latest observation plus age experiment, not a free physical age readout. The score error is O(f^(2β))=o(f/L), L=ln(r0/f), by Hölder continuity and Jensen.

For t0=L^(−s), s>1/α, define the high-posterior set using Ubar's posterior deviations from π exceeding t0. It has total stationary mass O(f L^s); the remaining states contribute o(f/L). The arrival states H={u_i/p_i>exp(L)/L^(s+3)} have mass at most P_m/[θ f (L−(s+3)ln L−1)] by binary KL. At ages t≤L/g where g is a source mixing rate, low-arrival mass reaching the high-posterior states is O(L^(-3)) by the stationary semigroup inequality. For larger t, source mixing bounds the benefit by O(exp(−(1+α)gt)). Jensen in the age and observation mixture thus gives, simultaneously for all l,

    G_l ≤ f Σ_o a_o I_l(o)+o(f/L),
    I_l(o)=∫_0^∞ g_l(ν_o exp(tQ)) dt,
    a_o≥0, Σ_o a_o ≤ P_m/[θ f (L−(s+3)ln L−1)].

Here a_o=ρ_o(p K_o T)(H). All remainders are uniform in memory parameters. With P≤B, f≤B/E_s, L≥ln(r0 E_s/B), this proves R*⊆down conv({0}∪{I(o)/θ}) in the sense of the upper limit.

For the matching lower inclusion use a blank state and finitely many rare age stages per accepted observation. At attempts reset to blank or a selected first stage, with observation-dependent acceptance and small fixed positive uniform noise δ. Forward background rates d_j and reciprocal internal reverse δ d_j; last-to-blank exit d_last with reverse fδ. At fixed design and δ>0 take f↓0. Rare masses are O(f) by the inverse transient subgenerator, and P/[θ f L]→accepted postpulse rare mass α_δ. This follows because net rare-to-blank current f(α_δ−p(R)) pays ln(d_last/(fδ)), whereas internal and pulse contributions are O(f). Then take δ↓0: stage mass per unit f becomes acceptance probability divided by d_j, and the posterior at stage j is ν_o times successive source resolvents d_j(d_j I−Q)^(-1). Increasing the number of stages and taking a fine common clock gives the response integral by the age-stage approximation. The acceptance proportions realize arbitrary convex weights, with unaccepted observations discarded. Choose finite parameters before taking f small for each tolerance; continuity of power at small f and P≥f E_s ensure budget coverage. Compactness and finite tolerance nets yield the claimed limit

    lim R(B) = down conv({0} ∪ {I(o)/θ}).

For a fair binary mode with exact samples and predictive mutual information, Φ(s)=[(1+s)ln(1+s)+(1−s)ln(1−s)]/2, q=e^(−rτ), the coefficient is θ^(-1)∫_0^∞ Φ(q exp(−rt)) dt. At τ=0 it is (ln2−π²/24)/(rθ). The ideal response constant is prior art (Gorle–Weissman, arXiv:2610.27737v2, §12.3.1 Eqs. 214–219); the contribution is the exact charged-memory optimum, not the number. The December 12 literature audit reconfirmed the source version and ideal filtering comparison; detailed source coverage and priority qualifications are in the research notes.

## 3. Fixed memory order: topology-uniform posterior partition (FM1)

**Theorem 2 (fixed persistent order).** Take fixed K≥1 and real nonconstant h with Qh=−rh, r>0; πh=0. In this theorem g_l are nonnegative continuous convex scalar functions on [min h,max h], g_l(0)=0, locally O(|m|^(1+α)) for α>0. A global Hölder condition is not needed. For a scalar score g(m) of m_i=E[h|M=i], set a_+=max_o ν_o h, a_−=−min_o ν_o h. Define F^σ(z)=g(σ z)/z on z>0, F^σ(0)=0; it is nondecreasing by convexity. With at most K memory labels the exact scalar limiting coefficient is

    (1/(rθ)) max over σ=± and a_σ=z_0≥z_1≥…≥z_(K−1)≥0
        Σ_(j=1)^(K−1) (z_(j−1)−z_j) F^σ(z_j).

For multiple scalar-mode scores, define c_l^σ(z)=(1/r)Σ_(j=1)^mσ (z_(j−1)−z_j)F_l^σ(z_j), with F_l^σ(z)=g_l(σz)/z, continuous at zero, and z_0=a_σ. The closed normalized feasible regions converge in Hausdorff distance to

    down { (w_+ c^+(z^+) + w_− c^−(z^−))/θ :
           m_++m_−≤K−1, w_±≥0, w_++w_−≤1 }.

Each sign partition is shared across all task coordinates; an empty partition gives zero. This is a compact set, not asserted convex at fixed K (mixing consumes memory labels). For a scalar score all weight can be assigned to a best sign. If a=0, the coefficient is zero. K=1 gives zero benefit.

Proof core: let b=h^T U, v=h^T J. Exact stationary identities pW=f(p−u), (r+f)b=bW+fv. For a sign and threshold z>0, let S={i:σm_i≥z}. Inflow from outside S has signed posterior below z, outflow from inside has posterior at least z. Thus (σ b W)(S)≤z(pW)(S), and

    r σ b(S) ≤ f[σv(S)−z u(S)] ≤ f[(a_σ−z)u(S)+O(f)].

The last error is uniform because the independent prepulse comparator has arrival posteriors in the observation hull and ||J−J0||_1=O(f). States beyond access extremum have only O(f²) total signed mass; omit them. Cut at threshold ||h||∞ L^(−s), s>1/α. At least one label is outside the two high-posterior sets because their mass tends to zero; low scores are o(f/L). Let h_σ be arrival mass into each high set; KL bounds h_++h_−≤P_m/[θ f(L−(s+2)ln L−1)]+L^(-2). Sort high posterior magnitudes z_j decreasing. The cumulative signed mass B_j obeys r B_j≤f[(a_σ−z_j)h_σ+O(f)]. Abel summation against decreasing F^σ(z_j) yields exactly the stated lower Riemann sum times f h_σ/r, plus a uniform O(f²) error. Ties are covered by using the larger threshold cut; telescoping controls error independently of state count. Normalize by the budget as in §2. The full details and vector allocation are in the [finite-order proof](../03_Theory/Exact%20memory%20order%20and%20kinetic%20frontiers.md) §§2–3.

For each strict partition choose d_j=r z_j/(z_(j−1)−z_j). The reciprocal chain in §2 tends, after f↓0 then δ↓0, to the intended posterior z_j and rare occupancy per unit f equal to accepted mass/d_j. Hence the exact sum is attainable as a coefficient supremum, with K−1 stages plus blank. Degenerate partitions follow by continuity. No topology restriction was used in the converse.

Squared score: a=max(a_+,a_−), g(m)=m². Since F(z)=z, adding the final endpoint zero gives K intervals. The gap from a²/2 is one half the sum of squared interval lengths, minimized by equal lengths. Therefore

    C_K = (a²/(2rθ))(1−1/K).

For binary mutual information the deficit is Θ(1/K), by the derivative lower bound F'(z)≥q²/2 and the uniform-partition upper bound; K=2 achieves about 46.5% of the unrestricted ideal coefficient at η=q=1. That decimal is not interval certified. The main mathematical contribution is the stationary posterior-cut/entropy bound and matching global realization, not a new Riemann-sum identity or generic finite-memory quantizer.

## 4. Kinetic ceiling independent of memory order

**Theorem 3 (kinetic frontier).** For −W_ii≤Γ, fixed Γ>0, unrestricted finite persistent order and the full-posterior regularity of §1, let H_Γ=Γ(ΓI−Q)^(-1). In each declared cost model the closed normalized feasible regions converge in Hausdorff distance to

    down conv({0} ∪ {(1/(θΓ)) Σ_(j≥1) g(ν_o H_Γ^j) : o}).

In the formula g is the vector of scores. An effective total memory exit cap including pulse events has the same limit, by strict slack before taking f↓0. This is not a cap on peak physical intra-pulse rates.

Proof core: uniformize W using R=I+W/Γ, a_f=f/(Γ+f), t_f=Γ/(Γ+f), H_f=(Γ+f)((Γ+f)I−Q)^(-1). Exact stationary expansion

    U = Σ_(n≥0) a_f t_f^n (H_f^T)^(n+1) J R^n,
    p = Σ_(n≥0) a_f t_f^n u R^n, p R^n≤t_f^(−n) p.

Replace J by the same matched-marginal comparator. In the high-output / high-arrival decomposition from §2 the low-arrival mass reaching high outputs after n steps is O(L^(-3)t_f^(−n)); t_f^(−n) cancels the geometric count weight. Score of the propagated posterior decays geometrically by fixed source mixing and local flatness. Thus the low-arrival sum is o(f/L); on high arrivals Jensen and the common KL weight yield the exact coefficient with H_f and t_f, converging by dominated geometric bounds to H_Γ. This uses uniformization as a proof representation, not an actual decoder clock. Lower: choose reciprocal stage chains at d<Γ with sufficiently small δ to preserve total rate slack, take f↓0 then approach δ=0 and d=Γ and increase finite stage count. See [full proof](../03_Theory/Exact%20memory%20order%20and%20kinetic%20frontiers.md) §4.

For the squared real eigenmode score, H_Γ h=Γ/(Γ+r) h; the geometric sum gives

    C_Γ = (a²/(2rθ)) 2Γ/(2Γ+r).

At positive a, reaching fraction 1−ε of the unrestricted squared coefficient needs K≥1/ε and Γ/r≥(1−ε)/(2ε). The existing equal partition with d_j=r(K−j) gives simultaneous sufficiency at K=ceil(1/ε), Γ≥r(K−1) in the coefficient limit. For binding constraints otherwise, only the existing joint sandwich is claimed, not the exact joint optimum. These are asymptotic coefficients, not state or rate recommendations for a particular power budget.

## 5. Finite-budget separation: a reduced converse

The coefficient limits do not alone determine the finite-power optimum. Here we establish a strict resource separation at a positive budget using a one-dimensional analytical bound and exact rational checks. Normalize time by r and energy by θ: x=f/r, b=B/(rθ), s=E_s/θ, and x_max=b/s. Use a fair binary source Y∈{−1,+1} with flip rate r/2, memory posterior m_i=E[Y|M=i], squared score C_2=Σ_i p_i m_i², and predictive information G_τ=I(Y_(t+τ);M_t) in nats.

**Theorem 4 (finite-budget separation).** At b=10^(-4), s=20, with perfect independent Poisson sign observations, in each cost model separately there exists a three-label reset memory with total effective exit rate <2r and P<B whose squared posterior benefit and predictive mutual information at every finite horizon τ≥0 strictly exceed the supremum over all at-most-two-label memories at the same budget, even without a rate ceiling in the converse. In model C the result persists for the specified witness with observation alignment .99 and extra .7θ per attempt, compared even to the converse allowing perfect observations and no extra overhead. This is a minimum separating persistent label count at one budget, not a total hardware-size optimum.

### Converse

For a two-label memory choose the less occupied label, mass p≤1/2, and relabel the source so its posterior is z≥0. If p=0 or z=0 the score is zero; otherwise z<1 by finite source flips. Write w=pz and let u,v denote the unsigned and signed arrival masses of this label. The two-state balance with dimensionless background entrance a, exit d and k=a+d gives a=kp+x(p−u)≥0 and v=(1+(1+k)/x)pz≥(u+p/x)z. Since v≤u and v≤1−u, it follows that u,v≥w/[x(1−z)] and

    x≥2w/(1−z),   w≤x/[2(1+x)].

The latter follows also by the signed-mass resolvent. Conditional on the positive source sign, the prepulse probability of the label is p(1+z), and the postpulse probability is at least 2w/[x(1−z)]. Their ratio is at least t=2z/[x(1−z²)].

Source information loss is at least r w atanh(z). For t>1 the positive-layer R pulse entropy is at least f p(1+z)(t−1)ln(t)/2 (forward minus reverse conditional flow is at least p(1+z)(t−1), and reverse flow at most p(1+z)). For model C instead use conditional arrival KL and the binary inequality D(Ber(q')||Ber(q))≥q H(q'/q), H(t)=t ln t−t+1. Convexity permits combining marks, so neither bound assumes perfect observations. The contribution is at least f p(1+z)H(t)/2. These are distinct inequalities under the two resource boundaries, not interchangeable charges.

Define for t≥1,

    L_R(t)=(1−1/t) ln t,    L_C(t)=ln t−1+1/t,

and extend by zero for t≤1. Both are nonnegative and nondecreasing. In either model (denoted I∈{R,C}), adding acquisition cost sx≥2sw/(1−z) to the normalized memory bound gives

    b ≥ w/(1−z) [2s+(1−z)atanh(z)+L_I(t)].

Since x≤x_max, t≥t_0(z)=2z/[x_max(1−z²)]. This eliminates the acquisition-frequency variable analytically. The objective C_2=w z/(1−p), and p≤p_*(z)=min(1/2,x_max(1−z)/(2z)). Consequently, for every 0<z<1,

    C_2 ≤ min {
       x_max z/[2(1+x_max)(1−p_*(z))],
       b z(1−z)/[(1−p_*(z))(2s+(1−z)atanh(z)+L_I(t_0(z)))]
    }.

This is an all-positive-budget, one-dimensional outer bound, not an assertion of equality. It does not require an f-grid or a small-frequency truncation. For G_0, both posterior magnitudes are at most z. The positive even series Φ(m)=Σ_(j≥1) m^(2j)/[2j(2j−1)] gives

    G_0 ≤ C_2 R_0(z),
    R_0(z)=1/2+z²/12+z⁴/30+z⁶(0.694−1/2−1/12−1/30),

since ln 2<0.694. Divide the bias interval [0,1] into 100 equal cells. On [l,h], bound p_* by p_*(l) (define p_*(0)=1/2), z(1−z) by its exact maximum on the cell, (1−z)atanh(z) by (1−h)atanh(l), and L_I(t_0(z)) by L_I(max(1,t_0(l))). Bound the first term using h. The logarithms are bounded by the positive atanh series and rigorous geometric remainder. Thus the continuous domain, including z approaching 1 and all arbitrarily small x, is covered by 100 rational intervals per model. The resulting universal upper bounds, rounded outward, are:

| model | U_C (squared score) | U_G (G_0, nats) |
|---|---:|---:|
| R |4.74251e-7|2.49336e-7|
| C |4.83425e-7|2.54146e-7|

### Attaining witnesses and verification

Use the three-label background tree 0↔2↔1. In r units write W_12=d1, W_20=d2, W_21=δ d1 and W_02=x λ; other off-diagonal entries zero. Reset row k_o puts 1−ε on label 0 for negative mark or label 1 for positive mark, plus uniform mass ε. All parameters below are exact decimal rationals.

| model / alignment η / extra cost per attempt | x | d1 | d2 | δ | λ | ε |
|---|---:|---:|---:|---:|---:|---:|
| R / 1 / 0 |3.026e-6|1.86|1.047|.024|.024|.0083|
| C / 1 / 0 |3.33e-6|1.858|1.053|.027|.0264|.00001|
| C / .99 / .7θ |3.25e-6|1.858|1.053|.027|.0264|.00001|

Alignment .99 means sign correctness .995. For C the background is thermal with Gibbs mass μ proportional to (1,δ xλ/d2,xλ/d2). Fresh units have the same three-level spectrum and law k_o; an ideal full swap conserves total bare energy, resets memory and discards the outgoing unit. Charge full preparation θD(k_o||μ) per unit, without recovery credit, and the stated acquisition and overhead. Do not additionally charge thermal background heat already supplied by the units. For R use resolved reciprocal medium heat. The full six-state joint generator is solved by exact rational elimination, independently of the prior reset-resolvent code, and stationarity, positivity, normalization and detailed balance for C are verified.

Let A_j=Σ_i p_i m_i^(2j)/[2j(2j−1)], so C_2=2A_1 and G_τ=Σ_(j≥1) A_j y^j with y=exp(−2rτ). For any two-label device G_τ/y≤(1−y)U_C/2+y U_G. A fixed witness gives G_τ/y≥A_1^w+y A_2^w. Their difference is at least min(A_1^w−U_C/2,A_1^w+A_2^w−U_G). The [reduced exact certificate](../04_Experiments/check_reduced_certificate.py) verifies both endpoint inequalities, P<B and max_i(−W_ii)/r+x<2, using only Python's standard-library rational arithmetic. The same witness therefore works for every finite horizon, with no horizon grid or optimizer.

| witness | C_2 lower | G_0 lower using two terms | P/(rθ) upper | lower gap coefficient (nats) |
|---|---:|---:|---:|---:|
| R perfect |4.81318e-7|2.52813e-7|9.99613e-5|3.4785e-9|
| C perfect |5.36256e-7|2.81737e-7|9.97508e-5|2.6416e-8|
| C noisy and overhead |5.12958e-7|2.69238e-7|9.96689e-5|1.4767e-8|

These are outward roundings; gap coefficients use the exact rational cell maxima, and multiply exp(−2rτ) for an absolute gap. There is no strict separation at infinite horizon. Earlier two-dimensional exact certificates and the numerical design sweep remain available as regression evidence; the new bound supersedes their weaker upper envelopes. See Supplement F–G.

### Finite-power interpretation

The 84-configuration design sweep shows slow approach to the leading coefficient in the tested families, not necessarily for globally optimal memories. State-dependent two-label updates can outperform selected larger reset architectures at some budgets; this does not contradict monotonicity of the optimal nested classes. The eight-label example from the earlier sweep reaches its small stationary ensemble benefit within a few r^(-1) from blank, yet its mean first entry into any nonblank label is approximately 5.04×10^5 r^(-1), including false records. The present theorem is stationary, not a finite-deadline guarantee.

The previous symmetric near-swap example is not needed for Theorem 4; it has a negative determinant and cannot be a finite-time CTMC propagator on the same three labels. Rank-one reset kernels are also ideal instantaneous maps. A C swap uses a three-label unit, hence nine memory/unit joint configurations during an interaction; the clock, controller and unit factory are not counted. Neither the effective exit ceiling nor the ideal preparation price guarantees feasible finite-duration hardware. The finite-budget certificate is a strict separation within the declared effective models, not a global finite-power or lifecycle optimum.

## 6. Physical meaning and limits

The age and count representations are statistical upper-bound instruments; the actual memory must pay to record a rare event. The known ideal age integral divided by θ is the coefficient, not an assertion of free clock or decoder. The common asymptotic proofs work equally for the ideal charged external collision model in [Conditioned collision thermodynamics](../03_Theory/Conditioned%20collision%20thermodynamics%20and%20convex%20posterior%20flow.md) when its conditional unit-free-energy boundary and no-correlation-recovery assumptions hold. Swapping a rare-stage memory with freshly prepared units realizes the matching construction at leading cost θ D(k_o||μ); unit preparation is ideal quasistatic. This model does not price an autonomous timer, unit factory, control, or hardware size. It does not justify identifying abstract effective rate ratios with microscopic heat.

Convergence: L must dominate acquisition cost and fixed stage regularization/affinity terms. Prior numerical examples attain only a fraction of the sharp coefficient even at f/r≈10^(-9) and below. Observed L^(-1/2) convergence for a family is not a theorem for the optimal finite-power value. The coefficient deficit laws are physically informative obstructions, not validated design prescriptions. The finite-power certificates above close an explicit two-score, minimum-separating-order instance of FM1(ii) for two distinct declared resource boundaries; the global finite-budget frontier and unrestricted-affinity second-order asymptotics remain open. Do not add a new specialization just to avoid that gap.

The companion local versus global driving results give additional resource-dependent order laws, not these exact coefficients. They are best placed after the core is reviewed, as a dedicated paper or section depending on overlap and length. See publication claim register.

## 7. Originality and verification gates

Petkov (2026), *State complexity of rare-switching tracking: universal bounds and sharp counter tradeoffs*, Hexagon:2611.00656v1, §2 Lemma 4 and Theorems 1–3, is a close mathematical comparator: discrete-time homogeneous finite-state tracking with a fixed noisy observation every update, rare source switches, MAP error and no thermodynamic work constraint. Its posterior call-function covering and stationary-flow arguments are important antecedents for topology-uniform memory bounds. Our rare-acquisition limit is the opposite time-scale regime (fixed source decay and vanishing independent sampling rate), with locally flat posterior scores and charged acquisition/recording. The proof and objective are different; this comparison does not establish priority for our theorems.

Additional close comparison: Garner (2021), *The fundamental thermodynamic bounds on finite models*, doi:10.1063/5.0044741, arXiv:1912.03217v3, §IV.1 Definition 4 and Eqs.21–25, treats discrete-block forecasters whose memory is sufficient for exact future-pattern prediction, with costs from discarded information and tape thermodynamics. This is important prior art for finite-memory forecasting costs, but not the optimization of approximate instantaneous predictive benefits under independent rare observations and a kinetic ceiling. See also Boyd–Mandal–Crutchfield, *Leveraging Environmental Correlations: The Thermodynamics of Requisite Variety* (2017), arXiv:1609.05353, and *Thermodynamics of Modularity* (2018), doi:10.1103/PhysRevX.8.031036, for memory/resource and locality-related dissipation. Current check of these latter two was abstract/record-level; no claim of complete theorem comparison. Reconfirmed Gorle–Weissman §12.3.1 Eqs.214–219 from accessible primary text and Dobrynin–Stroujkova abstract; preserve existing source-version checks.

December 12 comparison: Govern–ten Wolde (2014), Malaguti–ten Wolde (2021), and Tjalma et al. (2023), especially the latter's Appendix E.4, already develop joint physical resource limits and distinguish information-optimal from resource-optimal prediction. Nagase–Sagawa (2024) establish finite-time measurement bounds and graph/memory attainment conditions. These are important antecedents, not the same stationary reciprocal-pulse feasible region. See the finite-power follow-up §6 for exact references and reading depth; novelty of the new inequalities and separation remains to be cleared. Dobrynin–Stroujkova S11 and Gorle–Weissman v2 §12.3.1 were directly reconfirmed in this pass.

Historical clarification (4 December 2026): Chandrasekaran–Shen (1967), doi:10.1109/SAP.1967.272973, pp.39–44, already derive frequency-dependent tracking and adaptation times for variable-structure stochastic automata. Their action count does not count the adjustable probability register; the mean response can nevertheless be reproduced by a suitable time-inhomogeneous fixed-label chain for the specified exogenous schedule. Tsuji's 1974 dissertation (https://hdl.handle.net/11094/727), Definition 2.1 and Chapter 4, studies nonstationary penalty probabilities with a uniformly best action; this is distinct from predicting a changing hidden source. The original 1973 article remains unavailable. Jehiel–Steiner (2020), doi:10.1093/ej/uez068, Lemma 2 and Proposition 1, establish selective sampling with limited storage and continuation conditions. Selection itself is therefore prior art. Our claim is the exact charged stationary response region under the stated Poisson attempt model, not a general adaptive acquisition optimum. Every attempt, including discarded marks, incurs acquisition cost. See [historical follow-up](../05_Research_Journal/Historical%20automata%20follow-up%202026-12-04.md) for source-access qualifications and the physical resource distinction.


- Hellman–Cover, Learning with finite memory (1970), doi:10.1214/aoms/1177696958, Lemma 2, Corollary 1, Theorems 4–5: ordered-state cuts and nearest-neighbor extremal constructions are direct antecedents. Their static i.i.d. hypothesis likelihood ratios are not local heat caps. Cite at the posterior-cut proof.
- Leighton–Rivest (1986), doi:10.1109/TIT.1986.1057250, §§IV–V: topology-uniform finite-state estimation and inverse-state MSE for a fixed Bernoulli parameter; not a power-normalized predictive benefit for a changing source.
- Monte–Said (2014), doi:10.1007/s00199-013-0771-1, and Chatterjee–Guryev–Hu (2022), doi:10.1016/j.jet.2022.105556: changing-environment finite-state decision models and posterior partition conditions; no reciprocal heat budget in those comparisons.
- Strasberg et al. (2017), doi:10.1103/PhysRevX.7.021003: prior Poisson repeated-interaction arrival-KL and explicit free energy accounting.
- Dobrynin–Stroujkova (2026), arXiv:2611.20248: held-sensor logarithmic cost and rare record mechanism, different access boundary. Gorle–Weissman (2026), arXiv:2610.27737: unpriced ideal Poisson prediction. Final version/full text to confirm.
- Classical uniformization, phase-type distributions, Blackwell comparison and age-of-information are established tools. No novelty for those alone.

The [ten-paper follow-up](../05_Research_Journal/Ten-paper%20primary-text%20follow-up%202026-12-02.md) specifies prior theorem-level source reading. [Report F](../07_Reviews/2026-12-02%20Repository-wide%20assessment/reports/F%20-%20Rare%20observations%20and%20pulse%20memories.md) and [finite-memory review](../05_Research_Journal/Review%20of%20finite-memory%20and%20kinetic%20frontiers%202026-12-02.md) document prior agent derivations and checks. December 12 consolidation rechecked the shared proof spine, independently reran both prior exact finite-budget certificates and the full 84-row finite-power sweep in two parts, plus the existing collision permutation/convex-score script and the new exact collision certificate. All saved sweep rows reproduced exactly. A local sharp-pulse script variant also passed. See the [audit](../05_Research_Journal/Pulse%20manuscript%20consolidation%20and%20collision%20certificate%202026-12-12.md) for hashes and scope; the full reviewer suite was not rerun. The standalone all-horizon certificate reproduced both refined covers and three witnesses. The new reduced certificate eliminates the frequency grid, independently solves the full joint generator with standard-library exact fractions, and verifies stronger bounds using only 200 bias intervals total. Earlier certificates remain regression checks. The [technical supplement](Technical%20supplement%20-%20rare-pulse%20frontiers.md) supplies the full proof chain. Before publication: independent human review of uniform remainder and attainment limit order; primary source comparison including modern age/inference and finite-memory work; pin executable reproducibility; provide honest finite-budget sandwich or clearly label scope. The principal paper should foreground FM1 and the kinetic limit, not generic abstraction or a universal theory.
