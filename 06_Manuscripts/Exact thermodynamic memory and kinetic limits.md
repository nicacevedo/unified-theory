# Exact thermodynamic memory and kinetic limits for rare-pulse prediction

Technical manuscript draft — revised 12 December 2026. No submission or priority clearance. Consolidates existing results from research/interface-continuation-20261130 at 4297651e97fd1d16d901fa054b6b9196c32ddfa5. [Sharp coefficient](../03_Theory/Sharp%20pulse%20asymptotics.md), [general task region](../03_Theory/Access-constrained%20computational%20equivalence.md), [finite-order and kinetic proofs](../03_Theory/Exact%20memory%20order%20and%20kinetic%20frontiers.md). No new numbered claims.

## Abstract

We study stationary predictive tasks for finite autonomous Markov sources observed at independent Poisson times by a finite persistent memory, with source-independent dynamics between observations. We establish exact leading small-power performance regions under two separately specified resource boundaries: resolved reciprocal Markov jump channels and ideal repeated interactions with charged unit preparation. The common statistical response is constrained by the logarithmic cost of rare predictive records. For convex locally flat posterior benefits the unrestricted optimum is determined by the ideal age-dependent response integral. At fixed memory order, a real source eigenmode admits an exact posterior-partition variational formula over arbitrary memory topologies; for squared posterior benefit its relative coefficient is 1−1/K for K persistent labels. With unrestricted finite order and fixed background exit ceiling Γ the relative squared coefficient is 2Γ/(2Γ+r), where r is the mode decay rate. These are separate asymptotic frontiers, not the joint finite-budget optimum. For a binary source we also derive finite-budget converses and exact rational certificates: three persistent labels outperform every two-label memory at one nonzero matched budget for both squared posterior and current-state mutual information, in each resource model separately. The charged-collision witness pays the full ideal preparation free energy of fresh units without recovery credit. The results distinguish statistical representation, physical memory order and implementation cost; they neither price the complete acquisition/control apparatus nor establish finite-duration physical or hardware-size optima.

## 1. Scope and notation

Let X have fixed irreducible finite generator Q, prior π. Independent Poisson attempts at rate f>0 produce marks o with probability O(x,o); ρ_o=Σ_x π_x O(x,o)>0, ν_o(x)=π_x O(x,o)/ρ_o. At an attempt apply a state-dependent row-stochastic memory kernel K_o; between attempts memory evolves by source-independent W. Each individual architecture is finite; rates may diverge across a family. W is reciprocal in both models; reciprocal K_o are required only in the resolved-jump model below. K counts persistent memory labels, not all instantaneous memory-plus-unit or control configurations. The stationary joint mass U (source rows) need not be unique; discard zero-mass labels. Put p=1^T U, J[x,j]=Σ_i,o U[x,i] O(x,o) K_o(i,j), u=1^T J. Let θ=k_BT and E_s>0 be a fixed acquisition price for every attempt, including null/discarded attempts. Budget B bounds P=f E_s+P_m, where P_m is the memory resource charge in the selected model. R (resolved jumps): P_m is mean resolved-channel memory medium heat, with reciprocal support for W and K_o and log rate ratios as declared local-detailed-balance increments. C (ideal collisions): independent fresh mark-conditioned finite units, conditionally product with memory, undergo an invertible joint label transformation at each instantaneous attempt; charge background driving, exact collision work and net conditional unit free-energy consumption, with no recovery of correlations. At most credit outgoing conditional marginal free energy; the attaining examples instead charge full incoming equilibrium-relative preparation and discard outgoing units without credit. Unit spectra are fixed during each interaction; memory energies are source-independent. No persistent external state, feedback, or extra timing/readout access is supplied. Exclude intrinsic source maintenance, fabrication, preparation of stationary components, physical decoder, and costs of triggering/handling the mark beyond declared acquisition or explicitly charged overhead. Ideal collisions and resolved jumps need not have equal finite-power costs or nested feasible regions. An effective total exit cap concerns the jump process, not intra-collision/control rates. Distinguish this model from a sample-and-hold sensor with source-dependent rates between samples; see the separate [held-sensor manuscript](Rare-observation%20prediction%20without%20rate%20caps.md).

For a finite family of posterior benefits g_l, assume nonnegative continuous convex g_l with g_l(π)=0, global Hölder exponent β>1/2, and local bound g_l(ν)=O(||ν−π||_1^(1+α)) with α>0 on the convex hull of propagated observation posteriors ν_o exp(tQ). Set G_l=Σ_i p_i g_l(U[:,i]/p_i). Includes squared posterior means and predictive mutual information at fixed horizon. A prior-tied zero-one decision may not satisfy local flatness and is excluded from the logarithmic theorem. For each declared class separately, let R(B) denote the downward closure in the nonnegative orthant of ln(P_ref/B)G/B, with P≤B and fixed positive reference P_ref, over all stationary designs in that class. Include all permanent labels of any freely prepared disconnected components in K; initialization and mixing time are not charged here. Limits are of closures in Hausdorff distance as B↓0. This is a supremum over parameter-dependent architectures, not a limit of one fixed generator.

## 2. Common proof: cost and statistical response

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

No credit for discarded units or additional nonnegative overhead only raises the cost. These identities are the conditioned classical application of established continuous information-flow and repeated-interaction thermodynamics (Horowitz–Esposito 2014; Strasberg et al. 2017, Eq.107, arXiv:1610.01829v3 §V.1.2). See [full collision argument](../03_Theory/Conditioned%20collision%20thermodynamics%20and%20convex%20posterior%20flow.md). The common asymptotic proofs use only the shared arrival inequality; the stronger reversed-flux inequality of R is not assumed in C.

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

Take real nonconstant h with Qh=−rh, r>0; πh=0. For a scalar convex locally flat score g(m) of m_i=E[h|M=i], set a_+=max_o ν_o h, a_−=−min_o ν_o h. Define F^σ(z)=g(σ z)/z on z>0, F^σ(0)=0; it is nondecreasing by convexity. With at most K memory labels the exact scalar limiting coefficient is

    (1/(rθ)) max over σ=± and a_σ=z_0≥z_1≥…≥z_(K−1)≥0
        Σ_(j=1)^(K−1) (z_(j−1)−z_j) F^σ(z_j).

For multiple scalar-mode scores, the limiting down-set uses the same partition for all coordinates, at most K−1 total nodes across the two signs, and nonnegative recording weights with sum≤1. It need not be convex at fixed K (mixing consumes memory labels).

Proof core: let b=h^T U, v=h^T J. Exact stationary identities pW=f(p−u), (r+f)b=bW+fv. For a sign and threshold z>0, let S={i:σm_i≥z}. Inflow from outside S has signed posterior below z, outflow from inside has posterior at least z. Thus (σ b W)(S)≤z(pW)(S), and

    r σ b(S) ≤ f[σv(S)−z u(S)] ≤ f[(a_σ−z)u(S)+O(f)].

The last error is uniform because the independent prepulse comparator has arrival posteriors in the observation hull and ||J−J0||_1=O(f). States beyond access extremum have only O(f²) total signed mass; omit them. Cut at threshold ||h||∞ L^(−s), s>1/α. At least one label is outside the two high-posterior sets because their mass tends to zero; low scores are o(f/L). Let h_σ be arrival mass into each high set; KL bounds h_++h_−≤P_m/[θ f(L−(s+2)ln L−1)]+L^(-2). Sort high posterior magnitudes z_j decreasing. The cumulative signed mass B_j obeys r B_j≤f[(a_σ−z_j)h_σ+O(f)]. Abel summation against decreasing F^σ(z_j) yields exactly the stated lower Riemann sum times f h_σ/r, plus a uniform O(f²) error. Ties are covered by using the larger threshold cut; telescoping controls error independently of state count. Normalize by the budget as in §2. The full details and vector allocation are in the [finite-order proof](../03_Theory/Exact%20memory%20order%20and%20kinetic%20frontiers.md) §§2–3.

For each strict partition choose d_j=r z_j/(z_(j−1)−z_j). The reciprocal chain in §2 tends, after f↓0 then δ↓0, to the intended posterior z_j and rare occupancy per unit f equal to accepted mass/d_j. Hence the exact sum is attainable as a coefficient supremum, with K−1 stages plus blank. Degenerate partitions follow by continuity. No topology restriction was used in the converse.

Squared score: a=max(a_+,a_−), g(m)=m². Since F(z)=z, adding the final endpoint zero gives K intervals. The gap from a²/2 is one half the sum of squared interval lengths, minimized by equal lengths. Therefore

    C_K = (a²/(2rθ))(1−1/K).

For binary mutual information the deficit is Θ(1/K), by the derivative lower bound F'(z)≥q²/2 and the uniform-partition upper bound; K=2 achieves about 46.5% of the unrestricted ideal coefficient at η=q=1. That decimal is not interval certified. The main mathematical contribution is the stationary posterior-cut/entropy bound and matching global realization, not a new Riemann-sum identity or generic finite-memory quantizer.

## 4. Kinetic ceiling independent of memory order

For −W_ii≤Γ, fixed Γ>0, and the general benefits of §1, let H_Γ=Γ(ΓI−Q)^(-1). The exact limiting region is

    down conv({0} ∪ {(1/(θΓ)) Σ_(j≥1) g(ν_o H_Γ^j) : o}).

In the formula g is the vector of scores. An effective total memory exit cap including pulse events has the same limit, by strict slack before taking f↓0. This is not a cap on peak physical intra-pulse rates.

Proof core: uniformize W using R=I+W/Γ, a_f=f/(Γ+f), t_f=Γ/(Γ+f), H_f=(Γ+f)((Γ+f)I−Q)^(-1). Exact stationary expansion

    U = Σ_(n≥0) a_f t_f^n (H_f^T)^(n+1) J R^n,
    p = Σ_(n≥0) a_f t_f^n u R^n, p R^n≤t_f^(−n) p.

Replace J by the same matched-marginal comparator. In the high-output / high-arrival decomposition from §2 the low-arrival mass reaching high outputs after n steps is O(L^(-3)t_f^(−n)); t_f^(−n) cancels the geometric count weight. Score of the propagated posterior decays geometrically by fixed source mixing and local flatness. Thus the low-arrival sum is o(f/L); on high arrivals Jensen and the common KL weight yield the exact coefficient with H_f and t_f, converging by dominated geometric bounds to H_Γ. This uses uniformization as a proof representation, not an actual decoder clock. Lower: choose reciprocal stage chains at d<Γ with sufficiently small δ to preserve total rate slack, take f↓0 then approach δ=0 and d=Γ and increase finite stage count. See [full proof](../03_Theory/Exact%20memory%20order%20and%20kinetic%20frontiers.md) §4.

For the squared real eigenmode score, H_Γ h=Γ/(Γ+r) h; the geometric sum gives

    C_Γ = (a²/(2rθ)) 2Γ/(2Γ+r).

At positive a, reaching fraction 1−ε of the unrestricted squared coefficient needs K≥1/ε and Γ/r≥(1−ε)/(2ε). The existing equal partition with d_j=r(K−j) gives simultaneous sufficiency at K=ceil(1/ε), Γ≥r(K−1) in the coefficient limit. For binding constraints otherwise, only the existing joint sandwich is claimed, not the exact joint optimum. These are asymptotic coefficients, not state or rate recommendations for a particular power budget.

## 5. Finite-budget separation and numerical evidence

### Initial reciprocal-jump certificates (December 12 follow-up)

The asymptotic coefficient comparison alone does not imply a useful finite-budget separation. The [finite-power proof and sweep](../05_Research_Journal/Finite%20power%20sweep%20and%20certified%20memory%20separation%202026-12-12.md) now provide a concrete one for the squared score, perfect binary marks and normalized B=P/(rθ)=10^(-4), E_s/θ=20. For any two-state device, choose the less occupied state of mass p≤1/2 and posterior magnitude z. With x=f/r and c=z/[x(1−z)], its exact stationary balance and source-conditioned arrival KL imply cp≤1/2, pz≤x/[2(1+x)], p H(c)≤P_m/(θ f) for c>1, and p(1+z)H(2c/(1+z))/2≤P_m/(θ f) for 2c/(1+z)>1, H(t)=t ln t−t+1. See the linked proof for endpoint cases. The objective is C=p z²/(1−p). An exact rational cell cover of the entire remaining domain gives C<5×10^(-7). This holds for arbitrary finite rates and state-dependent pulse kernels in the specified model, not just reset designs. Explicit four-state and eight-state reciprocal reset constructions at the same budget give respectively C>5.1×10^(-7) and C>5.4×10^(-7); an eight-state construction with total memory exit ceiling 4r gives C>5.3×10^(-7). [Exact arithmetic certificate](../04_Experiments/check_finite_power_separation.py). This initial certificate alone was an existence separation for the squared score; the sharper certificate below resolves minimum separating order and zero-horizon mutual information at this budget. Neither is a global finite-power optimum.

The 84-configuration finite-power sweep shows slow approach to the coefficient in the tested families; in particular, selected state-dependent two-state kernels outperform the selected four/eight-stage reset architectures at some larger budgets, without contradicting monotonicity of optimal nested size classes. Fixed regularizer grids and non-global search preclude conclusions about optimal convergence. Blank initialization of the eight-state witness reaches its tiny stationary ensemble benefit within a few r^(-1), while mean first entry into any nonblank label is about 5.04×10^5 r^(-1), including false records. Do not equate ensemble relaxation with reliable per-run response or use the stationary power bound as a finite-window cost guarantee.

### Sharper three-state and mutual-information separation (December 12 continuation)

The [continuation certificate](../05_Research_Journal/Three%20state%20finite%20power%20separation%202026-12-12.md) strengthens the preceding result at the same budget and access conditions. With the previous notation, set t=2c/(1+z). The source-conditioned pulse net flux into the less occupied label is at least p(1+z)(t−1) in the positive source layer, while the reverse probability flow is at most p(1+z). For t>1 its contribution to stationary joint entropy production is therefore at least f p(1+z)(t−1)ln(t)/2. The source flips contribute at least r p z atanh(z); all other partial entropy productions are nonnegative. The source has equal forward/reverse rates, so total stationary joint entropy production equals P_m/θ within the model. Consequently

    P_m/(θ f) ≥ p [z atanh(z)/x + (1+z)(t−1)ln(t) 1{t>1}/2].

This is a tighter relaxation of the same declared heat boundary, not a new charge. An adaptive rational cell cover using the above inequality, the prior cp and pz bounds and the positive series for Φ proves C≤4.8×10^(-7) and I(Y;M)≤2.53×10^(-7) nats for every at-most-two-state device. A three-state full-support reciprocal reset design gives C>4.8×10^(-7) and I>2.54×10^(-7) nats at the same budget, with total effective exit ceiling below 2r. A second full-support symmetric state-dependent pulse design gives C>5.35×10^(-7) and I>2.83×10^(-7), also below 2r. This settles the minimum separating memory-label order at that budget (three), for both objectives individually, not a global minimum across budgets or a positive-horizon MI theorem. [Exact certificate](../04_Experiments/check_three_state_finite_power.py).

**Physical limitation:** the symmetric near-swap kernel has negative determinant, so cannot be a finite-time CTMC propagator on the same three labels even under time-dependent control; reset kernels themselves have zero determinant and are idealized instantaneous kernels. The effective rate ceiling does not bound intra-pulse implementation rates. Modeled pulse medium heat zero for symmetric kernels does not imply zero physical switching work, preparation cost or entropy production. The separation is a statement about the existing declared effective reciprocal-pulse class. For a finite-duration physical interpretation, separately specify the generator/control/ancilla implementation and charge resources, or use an explicitly justified collision accounting. The entropy decomposition and stochastic-matrix realization obstruction are established prior art (Horowitz–Esposito 2014, doi:10.1103/PhysRevX.4.031015; Wolpert–Kolchinsky–Owen 2019, doi:10.1038/s41467-019-09542-x); the candidate contribution is the model-specific converse and exact finite-budget separation.

### Charged-collision finite-power separation and robustness

Use the same service, B=P/(rθ)=10^(-4), E_s/θ=20. The stationary statistical constraints cp≤1/2 and pz≤x/[2(1+x)] persist without reciprocal K_o. The cost bound changes: the source term ell≥r p z atanh(z), and the conditional arrival divergence of the positive source layer has rare input mass p(1+z) and rare output at least 2cp. Thus for t=2c/(1+z) and H(t)=t ln t−t+1, the class C satisfies

    P_m/(θ f) ≥ p [z atanh(z)/x + (1+z) H(t) 1{t>1}/2].

Use D(Ber(q')||Ber(q))≥q H(q'/q) and monotonicity for q'/q≥1. This follows from the collision identity in §2, not the sharper R reversed-flow term. An exact rational 16,000-cell cover gives upper bounds C≤5.0822×10^(-7), G=I(Y;M)≤2.67271×10^(-7) nats for every at-most-two-label C memory (even optimistic marginal recovery and arbitrary finite effective rates). No global optimum claimed.

The explicit three-state witness has a detailed-balanced background tree 0↔2↔1. In r units the forward rates W_12=1.858, W_20=1.053, reverse W_21=.027 W_12, W_02=.0264 x, and no other edges. The Gibbs mass μ is proportional to (1,.027 W_02/W_20,W_02/W_20). Incoming units have identical three-level spectra and mark-dependent laws k_−,k_+ concentrated at labels 0,1 respectively with uniform noise 10^(-5). An ideal full swap conserves total bare energy and resets the memory; unit preparation from μ is charged θD(k_o||μ) and outgoing units are discarded. Total power is f[E_s+θ Σ_o ρ_o D(k_o||μ)+overhead]; no separate background heat charge because the background is thermal and its energy input has already been paid by the units. Exact stationarity and logarithm intervals certify:

| access / extra cost per attempt | x | C lower (outward) | G lower (outward), nats | B used upper |
|---|---:|---:|---:|---:|
| perfect / 0 |3.33e-6|5.3625e-7|2.84271e-7|9.97508e-5|
| alignment .99 / .7θ |3.25e-6|5.1295e-7|2.71554e-7|9.96689e-5|

Both exceed the universal C-class upper bounds for both scores and have effective total memory exit rate <2r. Alignment .99 means sign correctness .995. The second result is a quantified robustness instance even compared with a converse permitting perfect or noisy access and zero additional overhead. It does not establish that any actual apparatus can meet that overhead, clock duration or rate. The minimum separating *persistent label count* is three at this budget in each model separately. A collision uses a three-label unit (nine joint memory/unit configurations), not three total apparatus states. The swap is an ideal reversible joint transformation, not an exact finite-time Markov propagator on the memory labels or a validated finite-duration apparatus. See [proof and audit](../05_Research_Journal/Pulse%20manuscript%20consolidation%20and%20collision%20certificate%202026-12-12.md) and [rational certificate](../04_Experiments/check_collision_finite_power.py).

## 6. Physical meaning and limits

The age and count representations are statistical upper-bound instruments; the actual memory must pay to record a rare event. The known ideal age integral divided by θ is the coefficient, not an assertion of free clock or decoder. The common asymptotic proofs work equally for the ideal charged external collision model in [Conditioned collision thermodynamics](../03_Theory/Conditioned%20collision%20thermodynamics%20and%20convex%20posterior%20flow.md) when its conditional unit-free-energy boundary and no-correlation-recovery assumptions hold. Swapping a rare-stage memory with freshly prepared units realizes the matching construction at leading cost θ D(k_o||μ); unit preparation is ideal quasistatic. This model does not price an autonomous timer, unit factory, control, or hardware size. It does not justify identifying abstract effective rate ratios with microscopic heat.

Convergence: L must dominate acquisition cost and fixed stage regularization/affinity terms. Prior numerical examples attain only a fraction of the sharp coefficient even at f/r≈10^(-9) and below. Observed L^(-1/2) convergence for a family is not a theorem for the optimal finite-power value. The coefficient deficit laws are physically informative obstructions, not validated design prescriptions. The finite-power certificates above close an explicit two-score, minimum-separating-order instance of FM1(ii) for two distinct declared resource boundaries; the global finite-budget frontier and unrestricted-affinity second-order asymptotics remain open. Do not add a new specialization just to avoid that gap.

The companion local versus global driving results give additional resource-dependent order laws, not these exact coefficients. They are best placed after the core is reviewed, as a dedicated paper or section depending on overlap and length. See publication claim register.

## 7. Originality and verification gates

December 12 comparison: Govern–ten Wolde (2014), Malaguti–ten Wolde (2021), and Tjalma et al. (2023), especially the latter's Appendix E.4, already develop joint physical resource limits and distinguish information-optimal from resource-optimal prediction. Nagase–Sagawa (2024) establish finite-time measurement bounds and graph/memory attainment conditions. These are important antecedents, not the same stationary reciprocal-pulse feasible region. See the finite-power follow-up §6 for exact references and reading depth; novelty of the new inequalities and separation remains to be cleared. Dobrynin–Stroujkova S11 and Gorle–Weissman v2 §12.3.1 were directly reconfirmed in this pass.

Historical clarification (4 December 2026): Chandrasekaran–Shen (1967), doi:10.1109/SAP.1967.272973, pp.39–44, already derive frequency-dependent tracking and adaptation times for variable-structure stochastic automata. Their action count does not count the adjustable probability register; the mean response can nevertheless be reproduced by a suitable time-inhomogeneous fixed-label chain for the specified exogenous schedule. Tsuji's 1974 dissertation (https://hdl.handle.net/11094/727), Definition 2.1 and Chapter 4, studies nonstationary penalty probabilities with a uniformly best action; this is distinct from predicting a changing hidden source. The original 1973 article remains unavailable. Jehiel–Steiner (2020), doi:10.1093/ej/uez068, Lemma 2 and Proposition 1, establish selective sampling with limited storage and continuation conditions. Selection itself is therefore prior art. Our claim is the exact charged stationary response region under the stated Poisson attempt model, not a general adaptive acquisition optimum. Every attempt, including discarded marks, incurs acquisition cost. See [historical follow-up](../05_Research_Journal/Historical%20automata%20follow-up%202026-12-04.md) for source-access qualifications and the physical resource distinction.


- Hellman–Cover, Learning with finite memory (1970), doi:10.1214/aoms/1177696958, Lemma 2, Corollary 1, Theorems 4–5: ordered-state cuts and nearest-neighbor extremal constructions are direct antecedents. Their static i.i.d. hypothesis likelihood ratios are not local heat caps. Cite at the posterior-cut proof.
- Leighton–Rivest (1986), doi:10.1109/TIT.1986.1057250, §§IV–V: topology-uniform finite-state estimation and inverse-state MSE for a fixed Bernoulli parameter; not a power-normalized predictive benefit for a changing source.
- Monte–Said (2014), doi:10.1007/s00199-013-0771-1, and Chatterjee–Guryev–Hu (2022), doi:10.1016/j.jet.2022.105556: changing-environment finite-state decision models and posterior partition conditions; no reciprocal heat budget in those comparisons.
- Strasberg et al. (2017), doi:10.1103/PhysRevX.7.021003: prior Poisson repeated-interaction arrival-KL and explicit free energy accounting.
- Dobrynin–Stroujkova (2026), arXiv:2611.20248: held-sensor logarithmic cost and rare record mechanism, different access boundary. Gorle–Weissman (2026), arXiv:2610.27737: unpriced ideal Poisson prediction. Final version/full text to confirm.
- Classical uniformization, phase-type distributions, Blackwell comparison and age-of-information are established tools. No novelty for those alone.

The [ten-paper follow-up](../05_Research_Journal/Ten-paper%20primary-text%20follow-up%202026-12-02.md) specifies prior theorem-level source reading. [Report F](../07_Reviews/2026-12-02%20Repository-wide%20assessment/reports/F%20-%20Rare%20observations%20and%20pulse%20memories.md) and [finite-memory review](../05_Research_Journal/Review%20of%20finite-memory%20and%20kinetic%20frontiers%202026-12-02.md) document prior agent derivations and checks. December 12 consolidation rechecked the shared proof spine, independently reran both prior exact finite-budget certificates and the full 84-row finite-power sweep in two parts, plus the existing collision permutation/convex-score script and the new exact collision certificate. All saved sweep rows reproduced exactly. A local sharp-pulse script variant also passed. See the [audit](../05_Research_Journal/Pulse%20manuscript%20consolidation%20and%20collision%20certificate%202026-12-12.md) for hashes and scope; the full reviewer suite was not rerun. Before publication: independent human review of uniform remainder and attainment limit order; primary source comparison including modern age/inference and finite-memory work; pin executable reproducibility; provide honest finite-budget sandwich or clearly label scope. The principal paper should foreground FM1 and the kinetic limit, not generic abstraction or a universal theory.
