# Exact thermodynamic memory and kinetic limits for rare-pulse prediction

Technical review manuscript — revised 12 December 2026. Theorems 1–3 are author proofs awaiting qualified independent review; Theorem 4 has an exact computational certificate with additional agent verification. No submission, authorship assignment, or priority clearance. Full derivations and certificate algorithm: [technical supplement](Technical%20supplement%20-%20rare-pulse%20frontiers.md). Consolidates existing results from research/interface-continuation-20261130 at 4297651e97fd1d16d901fa054b6b9196c32ddfa5. [Sharp coefficient](../03_Theory/Sharp%20pulse%20asymptotics.md), [general task region](../03_Theory/Access-constrained%20computational%20equivalence.md), [finite-order and kinetic proofs](../03_Theory/Exact%20memory%20order%20and%20kinetic%20frontiers.md). No new numbered claims.

## Abstract

We study stationary predictive tasks for finite autonomous Markov sources observed at independent Poisson times by a finite persistent memory, with source-independent dynamics between observations. We establish exact leading small-power performance regions under two separately specified resource boundaries: resolved reciprocal Markov jump channels and ideal repeated interactions with charged unit preparation. The common statistical response is constrained by the logarithmic cost of rare predictive records. For convex locally flat posterior benefits the unrestricted optimum is determined by the ideal age-dependent response integral. At fixed memory order, a real source eigenmode admits an exact posterior-partition variational formula over arbitrary memory topologies; for squared posterior benefit its relative coefficient is 1−1/K for K persistent labels. With unrestricted finite order and fixed background exit ceiling Γ the relative squared coefficient is 2Γ/(2Γ+r), where r is the mode decay rate. These are separate asymptotic frontiers, not the joint finite-budget optimum. For a binary source we give a finite-budget converse and exact rational witnesses showing that three persistent labels outperform every two-label memory at one specified positive budget, separately in both cost models. A corollary extends the predictive mutual-information separation to all finite horizons with unchanged witnesses. The certified margins are modest. Even two pulse labels attain logarithmic low-power order; this differs from the held-sensor scaling hierarchy. The charged-collision witness pays the full ideal preparation free energy of fresh units without recovery credit. The results distinguish statistical representation, physical memory order and implementation cost; they neither price the complete acquisition/control apparatus nor establish finite-duration physical or hardware-size optima.

## Introduction

A changing environment can be predicted only through the observations a device can acquire and the distinctions its memory can preserve. The statistical value of an observation and the resource cost of retaining a usable record are different quantities. Prior studies connect nonpredictive memory to dissipation (Still et al., 2012), finite predictive/generative representations to thermodynamic costs (Boyd–Mandal–Crutchfield, 2017–2018; Garner, 2021), and cellular prediction to multiple physical resource limits (Govern–ten Wolde, 2014; Tjalma et al., 2023). Dobrynin and Stroujkova (2026, arXiv:2611.20248v1, Eq. 1 and Supplement S7–S9) establish logarithmic recording costs and a memory-order hierarchy in sample-and-hold sensing. Under a fixed exit-rate ceiling and memory-only readout, two internal labels give quadratic low-power information, while three attain logarithmic order. Gorle and Weissman (2026, §12.3.1) characterize ideal Poisson filtering without a charged memory. Here the access contract instead permits an immediate mark-conditioned update at every acquisition attempt, even for a repeated observation; between attempts memory dynamics are source-independent. The held-sensor theorem excludes such event-triggered pulses. In our model two labels already attain logarithmic order with bounded effective rates (see §3). The distinction is therefore not just a rate-cap difference: the models admit different observation interfaces. Neither a physical equivalence nor a cost-preserving simulation between them is assumed. We ask for the optimal benefit over arbitrary finite memory topologies at a fixed acquisition price, under explicit thermodynamic boundaries.

Our contributions are (i) exact limiting benefit regions, not only a scaling order, (ii) topology-independent sharp restrictions from finite persistent order and from a kinetic exit ceiling, and (iii) reproducible finite-budget separations with the same acquisition and power constraints. These results use established entropy-production, repeated-interaction, mixing and finite-memory methods; the specific optima and certified separations are the originality candidates. The proof separates the statistical experiment from its physical implementation, and the two cost models are compared only within their own declared boundaries. We do not assume optimality of a particular chain topology in advance. The full proof supplement is organized by these contributions, without requiring the historical project notes.

## 1. Scope and notation

Let X have fixed irreducible finite generator Q, prior π. Independent Poisson attempts at rate f>0 produce marks o in a fixed finite alphabet with probability O(x,o); conditional on the current source state, each mark is freshly drawn from this channel. Drop zero-probability marks. Thus ρ_o=Σ_x π_x O(x,o)>0, ν_o(x)=π_x O(x,o)/ρ_o. At an attempt apply a state-dependent row-stochastic memory kernel K_o; between attempts memory evolves by source-independent W. Each individual architecture is finite; rates may diverge across a family. W is reciprocal in both models; reciprocal K_o are required only in the resolved-jump model below. K counts persistent memory labels, not all instantaneous memory-plus-unit or control configurations. The stationary joint mass U (source rows) need not be unique; discard zero-mass labels only in proofs, retaining all persistent labels in the resource count. The results concern stationary laws, not arbitrary initial distributions. Put p=1^T U, J[x,j]=Σ_i,o U[x,i] O(x,o) K_o(i,j), u=1^T J. Let θ=k_BT and E_s>0 be a fixed acquisition price for every attempt, including null/discarded attempts. Budget B bounds P=f E_s+P_m, where P_m is the memory resource charge in the selected model. R (resolved jumps): P_m is mean resolved-channel memory medium heat, with reciprocal support for W and K_o and log rate ratios as declared local-detailed-balance increments. C (ideal collisions): independent fresh mark-conditioned finite units, conditionally product with memory, undergo an invertible joint label transformation at each instantaneous attempt; charge background driving, exact collision work and net conditional unit free-energy consumption, with no recovery of correlations. For the converse allow at most outgoing conditional marginal free-energy credit, an optimistic accounting relaxation that does not assert that access to the source-conditioned outgoing law is physically available. The attaining examples instead charge full incoming equilibrium-relative preparation and discard outgoing units without credit. Unit spectra are fixed during each interaction; memory energies are source-independent. No persistent external state, feedback, or extra timing/readout access is supplied. Exclude intrinsic source maintenance, fabrication, preparation of stationary components, physical decoder, and costs of triggering/handling the mark beyond declared acquisition or explicitly charged overhead. Ideal collisions and resolved jumps need not have equal finite-power costs or nested feasible regions. An effective total exit cap concerns the jump process, not intra-collision/control rates. Distinguish this model from a sample-and-hold sensor with source-dependent rates between samples; see the separate [held-sensor manuscript](Rare-observation%20prediction%20without%20rate%20caps.md).

Write π, ν_o, p and u as rows and Q,W as row generators; in joint arrays a source posterior is the transpose of a column divided by its mass. For the unrestricted and kinetic theorems assume a fixed finite family of nonnegative continuous convex posterior benefits g_l with g_l(π)=0, global Hölder exponent 1/2<β≤1 on the entire source probability simplex (a common exponent can be chosen), and local bound g_l(ν)=O(||ν−π||_1^(1+α)) with α>0 near π on the compact closed convex hull of π and all propagated observation posteriors ν_o exp(tQ). The fixed-order scalar theorem uses its own weaker regularity assumptions in §3. Set G_l=Σ_i p_i g_l(U[:,i]/p_i). Includes squared posterior means and predictive mutual information at fixed horizon. A prior-tied zero-one decision may not satisfy local flatness and is excluded from the logarithmic theorem. For 0<B<P_ref and each declared class separately, let R(B) denote the downward closure in the nonnegative orthant of ln(P_ref/B)G/B, with P≤B and fixed positive reference P_ref, over all stationary designs in that class. Include all permanent labels of any freely prepared disconnected components in K; initialization and mixing time are not charged here. Limits are of closures in Hausdorff distance as B↓0. This is a supremum over parameter-dependent architectures, not a limit of one fixed generator.

### Notation guide

| Symbol | Definition |
|---|---|
| Q, π | Fixed irreducible source row generator and stationary law |
| W, K_o | Inter-attempt memory row generator and mark-conditioned stochastic kernel |
| K, Γ | Maximum number of persistent labels and effective exit-rate ceiling |
| f, E_s, θ | Attempt rate, energy per attempt, thermal energy k_BT |
| U, J | Stationary joint law and postattempt joint law (source rows) |
| p, u | Memory marginals of U and J; p is a scalar rare-label mass in §5 |
| ρ_o, ν_o | Observation probability and posterior source row |
| g_l, G_l | Convex posterior benefit and its stationary expectation |
| P, P_m, B | Actual total power, memory charge per time, physical power budget |
| P_ref, r_0 | Fixed positive reference power and rate |
| h, r, a | Real source eigenfunction, positive decay rate, maximal absolute observation-mode mean |
| x, b, s | Dimensionless rate f/r, budget B/(rθ), acquisition price E_s/θ (in §5) |
| C_2, G_τ | Binary squared posterior score and predictive MI in nats at horizon τ (in §5) |
| ψ_R, ψ_C | Divided-by-argument entropy functions used in §5 and Supplement G |

The signed row b in §3 is local to the eigenmode proof; the scalar b in §5 denotes dimensionless budget. The symbols C_K and C_Γ in §§3–4 are limiting coefficients, not the finite-power score C_2 of §5. All logarithms are natural; reference quantities make logarithms dimensionless. No uniform upper bounds on state count or rates are implicit unless stated.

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

For the matching lower inclusion use a blank state and finitely many rare age stages per accepted observation. At attempts reset to blank or a selected first stage, with observation-dependent acceptance and small fixed positive uniform noise δ. Forward background rates d_j and reciprocal internal reverse δ d_j; last-to-blank exit d_last with reverse fδ. At fixed design and δ>0 take f↓0. Rare masses are O(f) by the inverse transient subgenerator, and P/[θ f L]→accepted postpulse rare mass α_δ. For R this follows because net rare-to-blank current f(α_δ−p(R)) pays ln(d_last/(fδ)), whereas internal and pulse contributions are O(f). For C the background tree has detailed-balanced Gibbs rare masses Θ(f), with fixed positive regularization. An ideal swap with identical-spectrum freshly prepared units costs θD(k_o||μ) per incoming unit without recovery; D(k_o||μ)=k_o(R)ln(r_0/f)+O(1), giving the same leading cost. This is a separate attainment calculation, not an identification of jump heat with collision work. Then take δ↓0: stage mass per unit f becomes acceptance probability divided by d_j, and the posterior at stage j is ν_o times successive source resolvents d_j(d_j I−Q)^(-1). Increasing the number of stages and taking a fine common clock gives the response integral by the age-stage approximation. The acceptance proportions realize arbitrary convex weights, with unaccepted observations discarded. Choose finite parameters before taking f small for each tolerance; continuity of power at small f and P≥f E_s ensure budget coverage. Compactness and finite tolerance nets yield the claimed limit

    lim R(B) = down conv({0} ∪ {I(o)/θ}).

For a fair binary mode with exact samples and predictive mutual information, Φ(s)=[(1+s)ln(1+s)+(1−s)ln(1−s)]/2, q=e^(−rτ), the coefficient is θ^(-1)∫_0^∞ Φ(q exp(−rt)) dt. At τ=0 it is (ln2−π²/24)/(rθ). The ideal response constant is prior art (Gorle–Weissman, arXiv:2610.27737v2, §12.3.1 Eqs. 214–219); the contribution is the exact charged-memory optimum, not the number. The December 12 literature audit reconfirmed the source version and ideal filtering comparison; detailed source coverage and priority qualifications are in the research notes.

## 3. Fixed memory order: topology-uniform posterior partition (FM1)

**Theorem 2 (fixed persistent order).** Take fixed K≥1 and real nonconstant h with Qh=−rh, r>0; πh=0. In this theorem g_l are nonnegative continuous convex scalar functions on [min h,max h], g_l(0)=0, locally O(|m|^(1+α)) for α>0. A global Hölder condition is not needed. For a scalar score g(m) of m_i=E[h|M=i], set a_+=max_o ν_o h, a_−=−min_o ν_o h. Define F^σ(z)=g(σ z)/z on z>0, F^σ(0)=0; it is nondecreasing by convexity. With at most K memory labels the exact scalar limiting coefficient is

    (1/(rθ)) max over σ=± and a_σ=z_0≥z_1≥…≥z_(K−1)≥0
        Σ_(j=1)^(K−1) (z_(j−1)−z_j) F^σ(z_j).

For multiple scalar-mode scores, define c_l^σ(z)=(1/r)Σ_(j=1)^mσ (z_(j−1)−z_j)F_l^σ(z_j), with F_l^σ(z)=g_l(σz)/z, continuous at zero, and z_0=a_σ. The closed normalized feasible regions converge in Hausdorff distance to

    down { (w_+ c^+(z^+) + w_− c^−(z^−))/θ :
           m_++m_−≤K−1, w_±≥0, w_++w_−≤1 }.

Each sign partition is shared across all task coordinates; an empty partition gives zero. This is a compact set, not asserted convex at fixed K (mixing consumes memory labels). For a scalar score all weight can be assigned to a best sign. If a=max(a_+,a_−)=0, the coefficient is zero. K=1 gives zero benefit.

Proof core: let b=h^T U, v=h^T J. Exact stationary identities pW=f(p−u), (r+f)b=bW+fv. For a sign and threshold z>0, let S={i:σm_i≥z}. Inflow from outside S has signed posterior below z, outflow from inside has posterior at least z. Thus (σ b W)(S)≤z(pW)(S), and

    r σ b(S) ≤ f[σv(S)−z u(S)] ≤ f[(a_σ−z)u(S)+O(f)].

The last error is uniform because the independent prepulse comparator has arrival posteriors in the observation hull and ||J−J0||_1=O(f). States beyond access extremum have only O(f²) total signed mass; omit them. Cut at threshold ||h||∞ L^(−s), s>1/α. At least one label is outside the two high-posterior sets because their mass tends to zero; low scores are o(f/L). Let h_σ be arrival mass into each high set; KL bounds h_++h_−≤P_m/[θ f(L−(s+2)ln L−1)]+L^(-2). Sort high posterior magnitudes z_j decreasing. The cumulative signed mass B_j obeys r B_j≤f[(a_σ−z_j)h_σ+O(f)]. Abel summation against decreasing F^σ(z_j) yields exactly the stated lower Riemann sum times f h_σ/r, plus a uniform O(f²) error. Ties are covered by using the larger threshold cut; telescoping controls error independently of state count. Normalize by the budget as in §2. The full details and vector allocation are in the [finite-order proof](../03_Theory/Exact%20memory%20order%20and%20kinetic%20frontiers.md) §§2–3.

For each strict partition choose d_j=r z_j/(z_(j−1)−z_j). The reciprocal chain in §2 tends, after f↓0 then δ↓0, to the intended posterior z_j and rare occupancy per unit f equal to accepted mass/d_j. Hence the exact sum is attainable as a coefficient supremum, with K−1 stages plus blank. Degenerate partitions follow by continuity. No topology restriction was used in the converse.

Squared score: a=max(a_+,a_−), g(m)=m². Since F(z)=z, adding the final endpoint zero gives K intervals. The gap from a²/2 is one half the sum of squared interval lengths, minimized by equal lengths. Therefore

    C_K = (a²/(2rθ))(1−1/K).

For binary mutual information the deficit is Θ(1/K), by the derivative lower bound F'(z)≥q²/2 and the uniform-partition upper bound; K=2 achieves about 46.5% of the unrestricted ideal coefficient at η=q=1. That decimal is not interval certified. The main mathematical contribution is the stationary posterior-cut/entropy bound and matching global realization, not a new Riemann-sum identity or generic finite-memory quantizer.

### Two-label example: why the held-sensor scaling result is different

Consider the fair binary source and symmetric sign channel of alignment η>0. The memory labels are blank 0 and record 1. Set W_10=d>0 and W_01=fδ, with fixed 0<δ<1/2, and let reset rows have rare probabilities k_+(1)=1−δ and k_−(1)=δ. All finite-f background and pulse edges are reciprocal. The stationary rare mass p_1 and signed mass w_1=E[Y 1{M=1}] follow directly from the two row balances:

    p_1 = f(1/2+δ)/(d+f(1+δ)),
    w_1 = f η(1−2δ)/[2(r+d+f(1+δ))].

Hence C_square=w_1²/[p_1(1−p_1)], and the record posterior tends to η(1−2δ)d/[(1+2δ)(r+d)]. At fixed δ,d, total power in R satisfies P/[θ f ln(r_0/f)]→1/2: the net background rare-to-blank flow is f(1/2−p_1), whose log rate ratio is ln(d/(fδ)); acquisition and pulse heat are O(f). In C, thermal equilibrium rare mass is fδ/(d+fδ), and identical-spectrum full swaps prepared at cost θD(k_o||μ) and discarded yield the same leading power. Taking f↓0 before δ↓0 gives the attainable squared coefficient

    η² d/[θ(r+d)²].

For fixed finite horizon τ, the corresponding information coefficient is Φ(e^(−rτ)η d/(r+d))/(θ d). Both are strictly positive. Any fixed effective ceiling Γ>0 allows such a device by choosing 0<d<Γ and then sufficiently small f; max_i(−W_ii)+f<Γ. This demonstrates logarithmic order already with two pulse labels under a fixed effective rate cap. It is a specialization of the existing attainment proof, not a new theorem or a claim of finite-duration control. The held-sensor S8 theorem instead requires W_Z acting continuously without observation-triggered jumps; its two-label quadratic order is compatible with this example. For that model, S9's three-label construction changes the asymptotic order; in the pulse model additional labels improve coefficients within the same order. The paper's finite-budget separation in §5 is not the held-sensor hierarchy.

A restricted service-level implication follows immediately. Fix a nonzero alignment, finite prediction horizon, positive acquisition price and a fixed held-sensor exit ceiling. Along the two-label pulse construction, G_τ=Θ(P/ln(P_ref/P)). No two-label memory-only held-sensor family in S8's class can retain a fixed positive fraction of this G_τ with total power at most a fixed multiple of P as P↓0: S8 would bound its benefit by O(P²), and the ratio to the pulse benefit tends to zero. This is an obstruction to such a resource-preserving substitution under the declared interfaces and accounting boundaries, not a statement about full physical simulation, unrestricted held-sensor rates, additional readable sensor states, or implementations with different apparatus costs. It uses an existing theorem and an existing attainment example, not a new independent result.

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

**Theorem 4 (finite-budget separation).** At b=10^(-4), s=20, with perfect independent Poisson sign observations, in each cost model separately there exists a three-label reset memory with total effective exit rate <2r and P<B whose squared posterior benefit and current-state mutual information (τ=0) strictly exceed the supremum over all at-most-two-label memories at the same budget, even without a rate ceiling in the converse. In model C the result persists for the specified witness with observation alignment .99 and extra .7θ per attempt, compared even to the converse allowing perfect observations and no extra overhead. This is a strict separation of two- and three-label classes at one budget, not a general three-label necessity result, a scaling hierarchy, or a total hardware-size optimum. The finite-horizon extension below is a corollary.

### Converse

For a two-label memory choose the less occupied label, mass p≤1/2, and relabel the source so its posterior is z≥0. If p=0 or z=0 the score is zero; otherwise z<1 by finite source flips. Write w=pz and let u,v denote the unsigned and signed arrival masses of this label. The two-state balance with dimensionless background entrance a, exit d and k=a+d gives a=kp+x(p−u)≥0 and v=(1+(1+k)/x)pz≥(u+p/x)z. Since v≤u and v≤1−u, it follows that u,v≥w/[x(1−z)] and

    x≥2w/(1−z),   w≤x/[2(1+x)].

The latter follows also by the signed-mass resolvent. Conditional on the positive source sign, the prepulse probability of the label is p(1+z), and the postpulse probability is at least 2w/[x(1−z)]. Their ratio is at least t=2z/[x(1−z²)].

Source information loss is at least r w atanh(z). For t>1 the positive-layer R pulse entropy is at least f p(1+z)(t−1)ln(t)/2 (forward minus reverse conditional flow is at least p(1+z)(t−1), and reverse flow at most p(1+z)). For model C instead use conditional arrival KL and the binary inequality D(Ber(q')||Ber(q))≥q H(q'/q), H(t)=t ln t−t+1. Convexity permits combining marks, so neither bound assumes perfect observations. The contribution is at least f p(1+z)H(t)/2. These are distinct inequalities under the two resource boundaries, not interchangeable charges.

Define for t≥1,

    ψ_R(t)=(1−1/t) ln t,    ψ_C(t)=ln t−1+1/t,

and extend by zero for t≤1. Both are nonnegative and nondecreasing. In either model (denoted I∈{R,C}), adding acquisition cost sx≥2sw/(1−z) to the normalized memory bound gives

    b ≥ w/(1−z) [2s+(1−z)atanh(z)+ψ_I(t)].

Since x≤x_max, t≥t_0(z)=2z/[x_max(1−z²)]. This eliminates the acquisition-frequency variable analytically. The objective C_2=w z/(1−p), and p≤p_*(z)=min(1/2,x_max(1−z)/(2z)). Consequently, for every 0<z<1,

    C_2 ≤ min {
       x_max z/[2(1+x_max)(1−p_*(z))],
       b z(1−z)/[(1−p_*(z))(2s+(1−z)atanh(z)+ψ_I(t_0(z)))]
    }.

This is an all-positive-budget, one-dimensional outer bound, not an assertion of equality. It does not require an f-grid or a small-frequency truncation. For G_0, both posterior magnitudes are at most z. The positive even series Φ(m)=Σ_(j≥1) m^(2j)/[2j(2j−1)] gives

    G_0 ≤ C_2 R_0(z),
    R_0(z)=1/2+z²/12+z⁴/30+z⁶(0.694−1/2−1/12−1/30),

since ln 2<0.694. Divide the bias interval [0,1] into 100 equal cells. On [l,h], bound p_* by p_*(l) (define p_*(0)=1/2), z(1−z) by its exact maximum on the cell, (1−z)atanh(z) by (1−h)atanh(l), and ψ_I(t_0(z)) by ψ_I(max(1,t_0(l))). Bound the first term using h. The logarithms are bounded by the positive atanh series and rigorous geometric remainder. Thus the continuous domain, including z approaching 1 and all arbitrarily small x, is covered by 100 rational intervals per model. The resulting universal upper bounds, rounded outward, are:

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

**Corollary to Theorem 4 (finite prediction horizons).** The same three witnesses strictly exceed their corresponding universal two-label predictive-information bounds for every fixed finite τ≥0. This follows directly from the zero-horizon and moment certificates. Let A_j=Σ_i p_i m_i^(2j)/[2j(2j−1)], so C_2=2A_1 and G_τ=Σ_(j≥1) A_j y^j with y=exp(−2rτ). For any two-label device G_τ/y≤(1−y)U_C/2+y U_G. A fixed witness gives G_τ/y≥A_1^w+y A_2^w. Their difference is at least min(A_1^w−U_C/2,A_1^w+A_2^w−U_G). The [reduced exact certificate](../04_Experiments/check_reduced_certificate.py) verifies both endpoint inequalities, P<B and max_i(−W_ii)/r+x<2, using only Python's standard-library rational arithmetic. The same witness therefore works for every finite horizon, with no horizon grid or optimizer.

| witness | C_2 lower | G_0 lower using two terms | P/(rθ) upper | lower gap coefficient (nats) |
|---|---:|---:|---:|---:|
| R perfect |4.81318e-7|2.52813e-7|9.99613e-5|3.4785e-9|
| C perfect |5.36256e-7|2.81737e-7|9.97508e-5|2.6416e-8|
| C noisy and overhead |5.12958e-7|2.69238e-7|9.96689e-5|1.4767e-8|

These are outward roundings; gap coefficients use the exact rational cell maxima, and multiply exp(−2rτ) for an absolute gap. Relative squared-score margins over the certified bounds are approximately 1.49% (R reset), 10.93% (C perfect), and 6.11% (C noisy plus overhead). These are modest guaranteed differences against upper bounds, not measured performance gains or exact optimality gaps. There is no strict separation at infinite horizon. Earlier two-dimensional exact certificates and the numerical design sweep remain available as regression evidence; the new bound supersedes their weaker upper envelopes. See Supplement F–G.

### Finite-power interpretation

The 84-configuration design sweep shows slow approach to the leading coefficient in the tested families, not necessarily for globally optimal memories. State-dependent two-label updates can outperform selected larger reset architectures at some budgets; this does not contradict monotonicity of the optimal nested classes. The eight-label example from the earlier sweep reaches its small stationary ensemble benefit within a few r^(-1) from blank, yet its mean first entry into any nonblank label is approximately 5.04×10^5 r^(-1), including false records. The present theorem is stationary, not a finite-deadline guarantee.

The previous symmetric near-swap example is not needed for Theorem 4; it has a negative determinant and cannot be a finite-time CTMC propagator on the same three labels. Rank-one reset kernels are also ideal instantaneous maps. A C swap uses a three-label unit, hence nine memory/unit joint configurations during an interaction; the clock, controller and unit factory are not counted. Neither the effective exit ceiling nor the ideal preparation price guarantees feasible finite-duration hardware. The finite-budget certificate is a strict separation within the declared effective models, not a global finite-power or lifecycle optimum.

## 6. Physical meaning and limits

The age and count representations are statistical upper-bound instruments; the actual memory must pay to record a rare event. The known ideal age integral divided by θ is the coefficient, not an assertion of free clock or decoder. The common asymptotic proofs work equally for the ideal charged external collision model in [Conditioned collision thermodynamics](../03_Theory/Conditioned%20collision%20thermodynamics%20and%20convex%20posterior%20flow.md) when its conditional unit-free-energy boundary and no-correlation-recovery assumptions hold. Swapping a rare-stage memory with freshly prepared units realizes the matching construction at leading cost θ D(k_o||μ); unit preparation is ideal quasistatic. This model does not price an autonomous timer, unit factory, control, or hardware size. It does not justify identifying abstract effective rate ratios with microscopic heat.

Convergence: L must dominate acquisition cost and fixed stage regularization/affinity terms. Prior numerical examples attain only a fraction of the sharp coefficient even at f/r≈10^(-9) and below. Observed L^(-1/2) convergence for a family is not a theorem for the optimal finite-power value. The coefficient deficit laws are physically informative obstructions, not validated design prescriptions. The finite-power certificates above close an explicit two-score, minimum-separating-order instance of FM1(ii) for two distinct declared resource boundaries; the global finite-budget frontier and unrestricted-affinity second-order asymptotics remain open. Do not add a new specialization just to avoid that gap.

The companion local versus global driving results give additional resource-dependent order laws, not these exact coefficients. They are best placed after the core is reviewed, as a dedicated paper or section depending on overlap and length. See publication claim register.

## 7. Originality and verification gates

Petkov (2026), *State complexity of rare-switching tracking: universal bounds and sharp counter tradeoffs*, self-described AI-assisted, non-peer-reviewed Hexagon preprint 2611.00656v1 (19 November 2026), §2 Lemma 4 and Theorems 1–3, is a close mathematical comparator: discrete-time homogeneous finite-state tracking with a fixed noisy observation every update, rare source switches, MAP error and no thermodynamic work constraint. Its posterior call-function covering and stationary-flow arguments are important antecedents for topology-uniform memory bounds. Our rare-acquisition limit is the opposite time-scale regime (fixed source decay and vanishing independent sampling rate), with locally flat posterior scores and charged acquisition/recording. The proof and objective are different; this comparison does not establish priority for our theorems.

Additional close comparison: Garner (2021), *The fundamental thermodynamic bounds on finite models*, doi:10.1063/5.0044741, arXiv:1912.03217v3, §IV.1 Definition 4 and Eqs.21–25, treats discrete-block forecasters whose memory is statistically sufficient for reproducing the conditional future-pattern distribution, not deterministic prediction of realized outcomes, with costs from discarded information and tape thermodynamics. This is important prior art for finite-memory forecasting costs, but not the optimization of approximate instantaneous predictive benefits under independent rare observations and a kinetic ceiling. See also Boyd–Mandal–Crutchfield, *Leveraging Environmental Correlations: The Thermodynamics of Requisite Variety* (2017), arXiv:1609.05353, and *Thermodynamics of Modularity* (2018), doi:10.1103/PhysRevX.8.031036, for memory/resource and locality-related dissipation. Current check of these latter two was abstract/record-level; no claim of complete theorem comparison. Reconfirmed Gorle–Weissman v2 §12.3.1 Eqs.214–219 and Dobrynin–Stroujkova v1 S8/S9 from primary text; see [theorem-level comparison](../05_Research_Journal/Attribution%20and%20second-agent%20review%20disposition%202026-12-12.md). Petkov is a methods comparator, not independent validation.

December 12 comparison: Govern–ten Wolde (2014), Malaguti–ten Wolde (2021), and Tjalma et al. (2023), especially the latter's Appendix E.4, already develop joint physical resource limits and distinguish information-optimal from resource-optimal prediction. Nagase–Sagawa (2024) establish finite-time measurement bounds and graph/memory attainment conditions. These are important antecedents, not the same stationary reciprocal-pulse feasible region. See the finite-power follow-up §6 for exact references and reading depth; novelty of the new inequalities and separation remains to be cleared. Dobrynin–Stroujkova S11 and Gorle–Weissman v2 §12.3.1 were directly reconfirmed in this pass.

Historical clarification (4 December 2026): Chandrasekaran–Shen (1967), doi:10.1109/SAP.1967.272973, pp.39–44, already derive frequency-dependent tracking and adaptation times for variable-structure stochastic automata. Their action count does not count the adjustable probability register; the mean response can nevertheless be reproduced by a suitable time-inhomogeneous fixed-label chain for the specified exogenous schedule. Tsuji's 1974 dissertation (https://hdl.handle.net/11094/727), Definition 2.1 and Chapter 4, studies nonstationary penalty probabilities with a uniformly best action; this is distinct from predicting a changing hidden source. The original 1973 article remains unavailable. Jehiel–Steiner (2020), doi:10.1093/ej/uez068, Lemma 2 and Proposition 1, establish selective sampling with limited storage and continuation conditions. Selection itself is therefore prior art. Our claim is the exact charged stationary response region under the stated Poisson attempt model, not a general adaptive acquisition optimum. Every attempt, including discarded marks, incurs acquisition cost. See [historical follow-up](../05_Research_Journal/Historical%20automata%20follow-up%202026-12-04.md) for source-access qualifications and the physical resource distinction.


- Hellman–Cover, Learning with finite memory (1970), doi:10.1214/aoms/1177696958, Lemma 2, Corollary 1, Theorems 4–5: ordered-state cuts and nearest-neighbor extremal constructions are direct antecedents. Their static i.i.d. hypothesis likelihood ratios are not local heat caps. Cite at the posterior-cut proof.
- Leighton–Rivest (1986), doi:10.1109/TIT.1986.1057250, §§IV–V: topology-uniform finite-state estimation and inverse-state MSE for a fixed Bernoulli parameter; not a power-normalized predictive benefit for a changing source.
- Monte–Said (2014), doi:10.1007/s00199-013-0771-1, and Chatterjee–Guryev–Hu (2022), doi:10.1016/j.jet.2022.105556: changing-environment finite-state decision models and posterior partition conditions; no reciprocal heat budget in those comparisons.
- Strasberg et al. (2017), doi:10.1103/PhysRevX.7.021003: prior Poisson repeated-interaction arrival-KL and explicit free energy accounting.
- Dobrynin–Stroujkova (2026), arXiv:2611.20248v1: Eq.1, S8.1–7 and S9 already establish the held-sensor two-versus-three memory scaling hierarchy, with S11 explicitly excluding synchronized pulse updates. The present exact pulse coefficients and one-budget separation are different claims. Gorle–Weissman (2026), arXiv:2610.27737v2 §12.3.1: unpriced ideal Poisson prediction. Preprints, not peer-reviewed evidence; version records rechecked 12 December 2026.
- Classical uniformization, phase-type distributions, Blackwell comparison and age-of-information are established tools. No novelty for those alone.

The [ten-paper follow-up](../05_Research_Journal/Ten-paper%20primary-text%20follow-up%202026-12-02.md) specifies prior theorem-level source reading. [Report F](../07_Reviews/2026-12-02%20Repository-wide%20assessment/reports/F%20-%20Rare%20observations%20and%20pulse%20memories.md) and [finite-memory review](../05_Research_Journal/Review%20of%20finite-memory%20and%20kinetic%20frontiers%202026-12-02.md) document prior agent derivations and checks. December 12 consolidation rechecked the shared proof spine, independently reran both prior exact finite-budget certificates and the full 84-row finite-power sweep in two parts, plus the existing collision permutation/convex-score script and the new exact collision certificate. All saved sweep rows reproduced exactly. A local sharp-pulse script variant also passed. See the [audit](../05_Research_Journal/Pulse%20manuscript%20consolidation%20and%20collision%20certificate%202026-12-12.md) for hashes and scope; the full reviewer suite was not rerun. The standalone all-horizon certificate reproduced both refined covers and three witnesses. The new reduced certificate eliminates the frequency grid, independently solves the full joint generator with standard-library exact fractions, and verifies stronger bounds using only 200 bias intervals total. Earlier certificates remain regression checks. The [technical supplement](Technical%20supplement%20-%20rare-pulse%20frontiers.md) supplies the full proof chain. The reduced script alone needs only standard Python; the earlier certificate scripts use SymPy and the numerical sweep uses NumPy/SciPy. The [review reproduction guide](Rare-pulse%20reproduction%20and%20review.md) gives the commands and tested scope. Before publication: qualified independent review of uniform remainder, attainment order, thermodynamic boundary and exact certificates; final priority review including remaining historical primary-text gaps; author-approved bibliography and target-journal formatting. Theorem 4 is a certified separation, not an exact finite-budget sandwich or optimum. The principal paper should foreground FM1 and the kinetic limit, not generic abstraction or a universal theory.


## Publication-format candidate — 13 December 2026

The [versioned LaTeX candidate and build instructions](rare-pulse-publication/README.md) are the frozen local-review presentation of this canonical manuscript and full supplement. Theorems 1–3 remain author proofs awaiting qualified independent review; Theorem 4 retains its exact certificate and modest margins, with the all-horizon corollary. No new principal claim. Appendix E incorporates selected [external benchmark checks and experimental-feasibility results](../05_Research_Journal/External%20data%20validation%20and%20experimental%20feasibility%202026-12-13.md): numerical agreement on tested models, a descriptive binary-Markov misspecification example, slow approach of selected feasible families to the thermodynamic coefficient, and model-based statistical precision and residual overhead estimates. None is experimental verification of the pulse-device thermodynamic frontiers. The five TeX source files match the compiled local files by Git blob hash. Authorship, journal, priority clearance and submission remain undecided. The full technical supplement remains the detailed proof record. Review the frozen version before further changes.

## References

Stable source identifiers and versions are collected below. This is the review bibliography, not a claim of exhaustive originality. See the source-reading audit for exact reading depth and inaccessible materials.

- Blackwell, D. (1953). Equivalent comparisons of experiments. *Annals of Mathematical Statistics* 24, 265–272. https://doi.org/10.1214/aoms/1177729032
- Chandrasekaran, B., and Shen, D. W. C. (1967). Adaptation of stochastic automata in nonstationary environments. *Sixth Symposium on Adaptive Processes*, 39–44. https://doi.org/10.1109/SAP.1967.272973
- Hellman, M. E., and Cover, T. M. (1970). Learning with finite memory. *Annals of Mathematical Statistics* 41, 765–782. https://doi.org/10.1214/aoms/1177696958
- Tsuji, H. (1974). Doctoral dissertation on interaction between nonstationary stochastic environments and automata (Japanese), Osaka University. https://hdl.handle.net/11094/727
- Leighton, F. T., and Rivest, R. L. (1986). Estimating a probability using finite memory. *IEEE Transactions on Information Theory*. https://doi.org/10.1109/TIT.1986.1057250
- Still, S., Sivak, D. A., Bell, A. J., and Crooks, G. E. (2012). Thermodynamics of prediction. *Physical Review Letters* 109, 120604. https://doi.org/10.1103/PhysRevLett.109.120604
- Govern, C. C., and ten Wolde, P. R. (2014). Optimal resource allocation in cellular sensing systems. *PNAS*. https://doi.org/10.1073/pnas.1411524111
- Horowitz, J. M., and Esposito, M. (2014). Thermodynamics with continuous information flow. *Physical Review X* 4, 031015. https://doi.org/10.1103/PhysRevX.4.031015
- Monte, D., and Said, M. (2014). The value of (bounded) memory in a changing world. *Economic Theory* 56, 59–82. https://doi.org/10.1007/s00199-013-0771-1
- Boyd, A. B., Mandal, D., and Crutchfield, J. P. (2017). Leveraging environmental correlations: The thermodynamics of requisite variety. *Journal of Statistical Physics* 167, 1555–1585. https://doi.org/10.1007/s10955-017-1776-0
- Strasberg, P., Schaller, G., Brandes, T., and Esposito, M. (2017). Quantum and information thermodynamics: A unifying framework based on repeated interactions. *Physical Review X* 7, 021003. https://doi.org/10.1103/PhysRevX.7.021003 ; preprint Eq.107 https://arxiv.org/abs/1610.01829v3
- Boyd, A. B., Mandal, D., and Crutchfield, J. P. (2018). Thermodynamics of modularity: Structural costs beyond the Landauer bound. *Physical Review X* 8, 031036. https://doi.org/10.1103/PhysRevX.8.031036
- Wolpert, D. H., Kolchinsky, A., and Owen, J. A. (2019). A space–time tradeoff for implementing a function with master equation dynamics. *Nature Communications* 10, 1727. https://doi.org/10.1038/s41467-019-09542-x ; correction https://doi.org/10.1038/s41467-019-10162-8
- Jehiel, P., and Steiner, J. (2020). Selective sampling with information-storage constraints. *Economic Journal* 130, 1753–1781. https://doi.org/10.1093/ej/uez068
- Garner, A. J. P. (2021). The fundamental thermodynamic bounds on finite models. *Chaos* 31, 063131. https://doi.org/10.1063/5.0044741 ; https://arxiv.org/abs/1912.03217v3
- Malaguti, G., and ten Wolde, P. R. (2021). Theory for the optimal detection of time-varying signals in cellular sensing systems. *eLife*. https://doi.org/10.7554/eLife.62574
- Chatterjee, K., Guryev, K., and Hu, T.-W. (2022). Bounded memory in a changing world: Biases in behaviour and belief. *Journal of Economic Theory* 206, 105556. https://doi.org/10.1016/j.jet.2022.105556
- Tjalma, A. J., Galstyan, V., Goedhart, J., Slim, L., Becker, N. B., and ten Wolde, P. R. (2023). Trade-offs between cost and information in cellular prediction. *PNAS*. https://doi.org/10.1073/pnas.2303078120 ; preprint https://arxiv.org/abs/2301.03964v1
- Nagase, R., and Sagawa, T. (2024). Thermodynamically optimal information gain in finite-time measurement. *Physical Review Research* 6, 033239. https://doi.org/10.1103/PhysRevResearch.6.033239
- Gorle, A., and Weissman, T. (2026). Information, estimation, and prediction for discrete memoryless channels via Poissonization. arXiv:2610.27737v2, 21 October 2026. https://arxiv.org/abs/2610.27737v2
- Dobrynin, A. V., and Stroujkova, A. (2026). Logarithmic thermodynamic cost of prediction from rare observations. arXiv:2611.20248v1, 15 November 2026. https://arxiv.org/abs/2611.20248v1
- Petkov, S. (2026). State complexity of rare-switching tracking: Universal bounds and sharp counter tradeoffs. Hexagon preprint 2611.00656v1, 19 November 2026; self-disclosed AI assistance, no DOI listed. https://hexagonmath.org/2611.00656v1

## Final paper disposition — 13 December 2026

The [publication-format manuscript](rare-pulse-publication/rare_pulse_paper.tex) and its included TeX sources are the authoritative final author-review draft; this Markdown file and the technical supplement retain the fuller research exposition. No principal theorem or witness changes. The final proof gives the explicit comparator bound 4 f² t_c²/(1-d_c)² where d_c is the Dobrushin coefficient of exp(t_c Q) for fixed t_c>0, and clarifies the conditional collision charge and nonnegative extra overhead. The external-validation appendix includes the 180 finite-bijection collision tests and the design-specific 149.15 theta first-stage fixed energy bias, clarifies selected-mark normalization and distinguishes confidence width from detection power. See [audit](https://github.com/nicacevedo/unified-theory/blob/e858fdf5678784a88f6de417c88c53f2add0f680/07_Reviews/2026-12-13%20Critical%20review%20of%20publication%20and%20external%20validation.md). These are mathematical and editorial clarifications, not a new theorem or experimental demonstration. Independent review and author/submission decisions remain pending.

## Referee-response revision (13 December 2026)

Supersedes the 13-page ca564d9 author-review draft. The revised 15-page paper addresses the supplied simulated referee's requests: numbered uniform comparator lemma; explicit normalized remainder and finite-net Hausdorff proof; high-label, tied-cut and telescoping Abel-error details; resource-boundary table; fixed finite irreducible background implies O(B²) for squared-mode benefit and MI, with kernels allowed to vary. This last remark follows directly from marginal mixing and the existing comparator, not a new principal theorem or an energy-span necessity theorem. All four principal theorem statements, finite-budget witness parameters, exact certificate and both scientific figures remain unchanged in substance. The illustrative external chain is now described as a fixed topology, not fixed frequency-independent rates.

Five Python computations rerun with CPython 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8: all output logs byte-identical to preceding release. Double pdfLaTeX build succeeds (15 pages), no overfull or unresolved-reference warnings; all pages rendered and layout checked. Local PDF SHA-256 094a225fd61e8f4557cfa9ddfa0ee64bf6b2ca1ae3e5206fdd13798f4f58a8a3. The revised optional Node script supports local original bytes named by the pinned Git blob SHA (no extension): node 04_Experiments/analyze_public_pulse_traces.js --offline-dir DIRECTORY. Local synthetic fixture and altered-byte rejection passed, Node 22.16.0. Raw external traces not retrieved or redistributed; no new experimental claims. No new literature search; earlier source comparisons retained. Author approval of attribution, licensing, archival identifier, declarations and submission remains outstanding, as does qualified independent specialist review. No merge or public submission.
