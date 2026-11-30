# Simultaneous tasks and architectural optimality

**Scope and status (29 November 2026).** Builds on I1–I3, U1–U4 and the [independent review](../05_Research_Journal/Independent%20review%20of%20Track%20I%20and%20II%202026-11-29.md), starting at 9d8a87d. New theorems below are proved from the frozen ideal stationary model and checked by their author, not yet separately refereed or established novel. They are exact variational characterizations and strict separations, not an exact closed-form solution of every frontier or a complete physical implementation comparison.

## 1. Common specification

X=(X1,X2), two independent symmetric autonomous telegraphs, each flips at rate r/2, stationary uniform on the four signs. All losses are normalized MMSE for the three targets F=(X1,X2,X1 X2) at the observation instant; C_i=E[E(F_i|Z)^2]. Demands d=(d1,d2,d12) are lower bounds on these capacities. The full stationary device state (and prepared label, when present) is observable; no raw input, past history or intervention is supplied to the decoder. Define normalized work w=W/(r theta) (theta=k_B T) and normalized activity alpha=A/r. Mean budgets, not trajectory constraints. All resolved reciprocal device channels are finite-rate, one bath; signal-switch and auxiliary work counted, signal maintenance, gate preparation, physical interaction hardware, readout and reuse uncharged. Prepared mixtures independent of the whole signal law and visible to the decoder are permitted unless specifically excluded.

Compare:
- **J, integrated joint:** arbitrary finite-state stationary device, rates/energies may depend on both signals. Includes L, P and H when represented as one device; no free parity input is supplied.
- **L, factorized local:** within each prepared branch independent devices, each sees only its own input, no shared hidden dynamics or communication. Decoder reads both outputs; each component can have arbitrary finite states, passive or driven. Count their work and jumps separately.
- **P, specialist portfolio:** a visible prepared mixture of L branches and parity-only branches (the latter have rates/energies depending on parity alone), including idle. It is not a concurrent hybrid. Parity-only branches carry no individual sign information, by simultaneous reversal of both inputs. This is valid even in a reducible prepared stationary model: within each communicating device class all input states are accessible, and the reversal preserves its unique stationary law.
- **H, concurrent hybrid:** three direct bits coupled respectively to X1, X2 and X1 X2, all observed at once. Each bit has its own rates and thermal noise. Their outputs generally are correlated through the input history. H can be mixed with other branches, but the explicit H formula below is for one branch. Other communicating distributed and integrated architectures are in J if they satisfy its stationary assumptions, not in L/P. We make no claim about every possible modular implementation.

## 2. Exact posterior-space reduction (S1)

For an output z, write p(x|z)=(1+a x1+b x2+c x1 x2)/4. Let T be the closed tetrahedron of nonnegative probabilities (four linear inequalities), T^o its interior. At finite work every positive-mass posterior is interior, since the input generator is irreducible and at fixed output can reach all input states. Denote the posterior by p and define

    k(p)=(a^2,b^2,c^2),
    L(p)= (1/2) sum_{unordered Hamming-distance-one input edges (x,y)}
                         (p_x-p_y) log(p_x/p_y),
    D(p)= (1/2) sum_x |p_{flip1(x)}+p_{flip2(x)}-2p_x|
         = max(|a|,|b|,2|c|,(|a|+|b|+2|c|)/2).
    H_alpha(D)=D atanh(D/(2 alpha))  for 0<=D<2 alpha;
    H_alpha(D)=+infinity for D>=2 alpha, alpha>0.
    H_0(0)=0; H_0(D>0)=+infinity.

The absolute-value identity follows by averaging |a x1+b x2+2c x1x2| over the four sign choices. Absolute values are unchanged by simultaneous negation of all three terms, so this is the average over all eight sign choices; sort the three magnitudes, then distinguish whether the largest exceeds the sum of the other two. L is the dimensionless signal learning term per unit posterior weight, D is the normalized divergence magnitude. L is nonnegative, continuous in the interior and extended by +infinity on the boundary (an edge connects a positive mass to a zero mass); this extension is lower semicontinuous by the relative-entropy perspective.

**Exact optimal value for J:**

    w_J(d,alpha) = min_mu [ E_mu L(p) + H_alpha(E_mu D(p)) ]
                   subject to E_mu k(p) >= d.

Here mu is a probability measure on T, and an infinite value means no finite-work feasible design. No separate prior constraint is needed: replace each sampled posterior by its four sign-shifted copies of equal weight. Their mean is the uniform prior; L,D,k are invariant under these shifts. Conversely any device already supplies a feasible posterior ensemble and K8 gives this lower bound. For each finite orbit ensemble, K8 constructs a stationary passive device achieving the objective with activity <=alpha. Thus the reduction is exact for prepared stationary devices, not a heuristic grid over generators.

**Existence and size.** At finite value, a minimum exists on the compact space of probability measures on T: constraints and D are continuous, L and H are lower semicontinuous, so the direct compactness argument applies. An integrable vector (k,D,L) has its expectation in the finite-dimensional convex hull of its actual values, not merely the closure: otherwise the expectation is on a supporting hyperplane of the closed hull, the corresponding nonnegative linear functional must vanish almost surely, and one reduces dimension until in the relative interior. (The relative interiors of a convex set and its closure coincide.) Caratheodory therefore first gives at most six orbit types. Preserve normalization, the three k moments and the D moment, and minimize L over those finite weights; an LP extreme point uses at most five types. Each type requires at most four shifted posteriors. Hence any finite optimum can be attained with at most 20 device states, before further compression. This is an upper bound, not a minimum state-count theorem. Reducible branches may be necessary at exact optimum; irreducible approximation with resource slack follows from K8, not exact attainment with arbitrary mixing constraints.

For work only omit H (alpha tends to infinity): the same expression is the infimum with finite rates; informative stationary devices cannot attain zero device entropy production at finite activity. If alpha=0 only d=0 can be met at finite work. Negative demands are redundant; d_i>=1 is infeasible at finite work. No optimizer is claimed for an infinite value.

**Dual lower bounds, for certification.** For any nonnegative multipliers lambda on the three demands and real t, a global inequality L(p)+tD(p)-lambda·k(p)>=m for all p in T^o gives

    w_J(d,alpha) >= lambda·d + m + inf_{0<=v<2alpha} [H_alpha(v)-t v].

This follows by integration and minimization of the scalar term. It is a rigorous certificate if the atom inequality is analytic or interval verified. A sampled grid alone gives feasible upper bounds, never this lower bound. Strict feasibility can support a strong-duality proof, but no unconditional dual attainment is claimed here.

## 3. Exact factorized local and specialist-portfolio frontiers (S2)

Put f(a)=a atanh(a), F(s)=f(sqrt(s)). For a,b in [0,1) define a **local atom**

    k_L=(a^2,b^2,a^2 b^2), L_L=f(a)+f(b), D_L=a+b.

For s in [0,1), define a **parity-specialist atom**

    k_P=(0,0,s^2), L_P=2 f(s), D_P=2s.

Idle is included. Replace the atom domain of S1 with local atoms for L, or the union of local and parity atoms for P, keeping exactly the same objective E L + H_alpha(E D) and demand constraints. These are exact finite-activity values for their respective prepared classes, with at most five atom types sufficient when finite; the same compactness/moment proof applies (L infinite at unit-confidence boundary).

*Necessity.* In any L branch the conditional pair law factorizes and the parity posterior is the product of the local posterior means. Draw the two posterior magnitudes independently according to their branch distributions: their atom moments reproduce the three capacities. The binary signal learning terms are f of the magnitudes times r, and the normalized divergence magnitudes are their absolute values. Sum the activity/entropy lower bounds of the components and branches; convexity of 2s atanh(s), weighted by the traffic, gives the pooled cost H_alpha(E D). Equivalently use Jensen twice as in K8. A parity branch obeys the same formula with signal rate 2r and zero individual capacities, so the pooled bound also covers P. This argument makes no weak-coupling, finite-local-state-count or bounded-rate approximation.

*Sufficiency.* Draw a visible independent prepared atom. In a local atom implement each nonzero magnitude a (or b) by a symmetric direct bit with equilibrium alignment eta=(a+q)/(1+aq), relaxation rate gamma=r a/(eta-a), where q=E D/(2alpha) is common across all nonzero bits and branches. A parity specialist uses the same construction with 2r in place of r. Magnitude zero uses an idle output. Activity of a local a bit is r a/(2q); work is r theta a[atanh(a)+atanh(q)]. For the parity specialist both are doubled. Thus the prescribed capacities and pooled minimum are realized exactly; if E D=0 use idle. This replaces distributions of magnitudes by independent prepared choices preserving the specified scores, not necessarily full conditional laws. The label is a free ideal resource here. The number of states can be bounded by 4 per local atom and 2 per parity atom.

**An exactly solved design regime.** In the work-only problem, if 0<=d1,d2<1 and d12<=d1 d2,

    w_J(d,infinity)=w_L(d,infinity)=w_P(d,infinity)=F(d1)+F(d2).

For each posterior, the edge expression for L equals the sum over the two coordinates of E[f(E[X_i|X_other,z]) | z]. Convexity of f gives L>=f(a)+f(b); averaging and convexity of F gives w>=F(C1)+F(C2). Independent direct bits with confidences sqrt(d1), sqrt(d2) approach equality at arbitrarily high activity and meet the parity demand exactly or with slack. This is a resource-matched case of local sufficiency for a multi-task specification; no finite-activity equality is implied. For a parity-only task J attains the quotient frontier from U2. The interior multi-task regime need not be solved by either local sensors or a portfolio of single-task specialists, as the next theorem proves.

## 4. Strict integrated advantage for three simultaneous tasks (S3)

Take demands d1=d2=d12=1/4 and alpha=20. For every P architecture, even with no activity cap, the following linear certificate holds:

    w >= (7/10)(C1+C2) + 2 C12 >= 17/20 = 0.85.

Proof: F(s)>= (7/10)s+s^2 on [0,1). For s>0 use the first six terms of F(s)/s=sum_{j>=0} s^j/(2j+1). The polynomial g(s)=sum_{j=0}^5 s^j/(2j+1)-s is convex on [0,1]; its tangent at 2/3 exceeds 7/10 at both endpoints (exact rational checks in the script). Thus for each local atom with u=a^2,v=b^2,

    L_L=F(u)+F(v) >= 0.7(u+v)+u^2+v^2 >= 0.7(u+v)+2uv.

For parity atoms L_P=2F(s^2)>=2s^2. Average, add the nonnegative H term. The bound covers all prepared mixtures of factorized local devices of arbitrary size and parity-only devices. It also covers L alone, and does not assume bounded transition rates or small couplings.

**Explicit four-state integrated witness.** Let Z=(z1,z2) be four sign-pair states, uniformly distributed. Conditional on z, p(X=z|z)=5/8; each of the three other inputs has probability 1/8. This is the sign-orbit type (a,b,c)=(1/2,1/2,1/2), so C1=C2=C12=1/4. L=(1/2)log 5, D=1. K8 gives a finite optimum for this posterior at alpha=20:

    w_J,witness = (1/2)log 5 + atanh(1/40) = 0.82972416650438...
    alpha=20.

Here is the actual generator, with all rates multiplied by r. For fixed input x, a memory state z differing from x in exactly one coordinate moves to x at rate 41; reverse rate 39/5. No other device transitions. Input jumps are unchanged. All 16 joint states form one communicating class (the union of fixed-input device edges is connected). The stationary mass is 5/32 when x=z, 1/32 otherwise. Energy E(x,z)=-theta log(205/39) 1{x=z}, and reciprocal rate ratios verify fixed-input detailed balance; no auxiliary fuel. Both posterior and actual source-work balance are explicitly checked. The physical interaction is essential to this construction: rates depend on the joint mismatch pattern, even though every allowed device jump changes only one bit. A four-state memory need not execute simultaneous multi-bit jumps to obtain the advantage.

**Exact separation:** log 5<13/8 because the first six Taylor terms of exp(13/8) exceed 5. Also atanh(1/40)<=40/1599. Hence witness work <=13/16+40/1599<17/20. At matched alpha=20 and a work budget equal to the witness, J meets all three demands and no P architecture can. The analytic strict margin is >0.01248 using that conservative rational bound; the gap between the exact expressions is approximately 0.0202758 in normalized work. The witness need not be J's globally optimal solution; the portfolio bound need not be sharp. The separation is independent of numerical search and survives arbitrary visible prepared portfolios of the declared specialists. It proves an advantage of **integrating information within a device** over selecting independent sensors or a parity-only specialist, not over all concurrent hybrids, all distributed architectures, or complete physical hardware.

## 5. Concurrent hybrid, exact finite-rate evaluation (S4)

For H, use three direct bits M_i associated with characters T1={1}, T2={2}, T3={1,2}. Bit i flips at gamma_i(1-eta_i M_i chi_Ti(X))/2, with 0<=eta_i<1 and gamma_i>0. Each energy term is -theta atanh(eta_i) M_i chi_Ti(X). Shared input history creates correlations, so multiplying single-bit current posteriors is generally wrong.

For any subset S of the three output bits let T(S) be the symmetric difference of their characters; set q_empty=1. The stationarity equations of the full generator give the exact recursion

    q_S = [sum_{i in S} gamma_i eta_i q_(S without i)] /
              [sum_{i in S} gamma_i + r |T(S)|].

Indeed the generator maps chi_T(X) product_{i in S} M_i to a decay term -(r|T|+sum gamma_i) and one term for each removed bit with input character T symmetric-difference Ti. Induction gives zero expectation unless T=T(S), then the above recursion. It follows from expansion in the sign characters that P(M=m)=(1+q_123 m1 m2 m3)/8 and

    C_i = (q_i^2+q_complement(i)^2-2 q_i q_complement(i) q_123) / (1-q_123^2),
    w = sum_i |Ti| q_i atanh(eta_i),
    alpha = sum_i (gamma_i/r)(1-eta_i q_i)/2.

These expressions are exact for finite-rate concurrent H and reduce, at large rates, to the posterior of three conditionally independent noisy character observations. They give a six-parameter benchmark with no arbitrary-state generator searches. An explicit feasible candidate gamma/r=(16,16,17), eta=(.5,.5,.53) gives capacities approximately (.254608,.254608,.252671), w=1.076700, alpha=18.598976. A 30-start exploratory SLSQP run in the six parameters found w≈1.043935 at alpha=20 and capacities .25 (gamma/r≈12.9948,12.9948,26.4388, eta≈.502634,.502634,.507539); this is a floating-point candidate, not certified feasibility at the exact boundaries or an upper bound on H performance. No claim of a global H optimum. The explicit slack candidate and formulas are independently checked against the full 32-state generator.

**Open distinction:** J may outperform the best concurrent H, but S3 does not prove it. The lower certificate for P cannot be applied to H because the concurrent hybrid exploits joint observations. Its exact achievable region is obtained by evaluating this recursion and taking valid prepared convex mixtures; establishing sharp analytic bounds over its continuous, potentially unbounded rate domain, or over all communicating local networks, is an open problem. The new result is not contingent on solving it.

## 6. Physical interpretation and next bridge

The same task distribution has a rigorously solved regime favoring local sufficiency and another where integrated coupling expands the ideal achievable region. This realizes the core research question: which physical interactions are useful for which tasks under which resource constraints? State count is not hardware size. A physically implemented interaction may cost more than the modeled margin; the witness's energy and barrier controls are not free in a real device. The [implementation accounting note](Physical%20interaction%20and%20digital%20baseline.md) states an explicit conditional cost threshold, a digital baseline and the missing physical information. The [proof audit](Posterior%20frontier%20proof%20closure.md) gives boundary qualifications and prior-art comparisons. Prioritize those gaps before claiming actual substrate advantage.

**Verification:** run node 04_Experiments/multitask_architecture_check.js. Exact rational inequalities, 200 posterior-orbit identities, explicit 16-state witness, 41 full hybrid generator comparisons, and a separate exact-rational history certificate. Floating-point max scaled residuals <1e-14, not formal proof of optimality. New mathematical statements still require a separate referee. No novelty claimed.

**Resolution of the specific H comparison (subsequent result):** [Certified concurrent hybrid separation](Certified%20concurrent%20hybrid%20separation.md) proves a componentwise static-channel bound for every S4 hybrid, and an exact polynomial supporting inequality yielding w>=0.86 at the three quarter-capacity demands even for all visible H mixtures with unlimited activity. A certified finite mixture gives w<0.922, alpha<20 with slack. The four-state S3 witness strictly beats the entire declared H class, not arbitrary concurrent or communicating networks. The earlier open distinction is resolved only for this direct-bit family. [Manuscript proof core](../06_Manuscripts/Task-dependent%20resource%20frontiers.md) supplies self-contained S1/S2 attainment/compression and generalizes the finite-activity topology comparison. Separate referee pending.
