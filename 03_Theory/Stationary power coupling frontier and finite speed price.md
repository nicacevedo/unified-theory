# Stationary power–coupling frontier: hidden distinctions and finite-speed price

Conversation A, baseline 5386079. Author derivations, deterministic numerical checks, not independently refereed or novelty-cleared. This note answers the stationary power bottleneck of C1–C8. It is a restricted physical-realization theorem, not a universal measure of computation. Companion check_stationary_efficiency.py (NumPy/SciPy). All powers and energies below divided by theta=k_B T; times in fixed units.

## D1. Problem, quantifiers, and main conclusions

Input X is an autonomous binary CTMC with positive rates q_01,q_10, stationary marginal pi, J=pi_0 q_01=pi_1 q_10>0 (flux in each direction). Target Y=(X,Z) is an irreducible finite stationary bipartite CTMC with stationary mass U>0, device rates g_x(z,z') of reciprocal support, K0=max device exit rate, A=mean device activity. Write P_x(z)=U(x,z)/pi_x, t0=TV(P_0,P_1), and w=target full stationary entropy production (binary input intrinsic EP=0; equals the direct minimum K8 work, prior A1). Assume w>0. If w=0, detailed balance of the full target implies P_0=P_1 and common reversible equilibrium of g_x; direct passive realization with input-independent energies works (ideal kinetic gating).

Candidates: finite stationary one-bath passive CTMC with autonomous X exactly Q_X, microscopic state h, deterministic fixed projection z=f(h), reciprocal device support, local detailed balance, positive stationary mass on retained joint support. Energy e_x(h)=E_x(h)/theta. Bound B=osc_h(e_1-e_0) (not absolute modulation or energy span); device microscopic exit cap K. No auxiliary work. Input compensation counted, intrinsic input maintenance, controller, fabrication and preparation excluded. All variables even under reversal. Required TV convergence on each fixed finite joint visible path [0,H]; the lower bounds actually need only convergence on one fixed H>0. State count and total stable-energy span may grow.

Define W_B(K) as the infimum of limiting inferior dimensionless stationary work over such approximating sequences with fixed cap K and modulation span <=B, infinity if no sequence. W_rel(B)=inf_{K<infinity} W_B(K). This order of limits permits different fixed finite K for different points approaching an infimum; it does not assert uniform finite K for that infimum.

Main conclusions:
1. If t0>0 and B>w/(Jt0)=Bcrit, then W_B(K)=w for every K>K0 (also K=K0>0 by a diagonal slow-down argument in D4). If B<Bcrit then W_B(K)>w or infeasible for every finite K, with a positive gap even after inf over K. If t0=0 and w>0 no finite B attains zero gap. This is asymptotic approximation, not exact stationary realization.
2. D3 gives an exact scalar frontier W_rel(B) for B>Bmin. No approximation with fixed finite cap exists for B<Bmin. Boundary B=Bmin is not settled. At B=Bcrit the relaxed value is w when Bcrit>Bmin; fixed-cap attainment at that boundary is not asserted.
3. If Bmin<B<Bcrit (Bcrit=infinity if t0=0), W_B(K)>W_rel(B) or infinity for each finite K. D6 proves this strict finite-speed price and gives a quantitative implicit bound. Thus taking the kinetic limit is essential in the hidden-refinement region. No exact formula for W_B(K) there.
4. D7 extends the zero-gap strict-slack criterion to general finite autonomous inputs by a finite linear program. Exact general-input relaxed frontier not derived.

## D2. Converse: work acquisition and hidden information loss

For a stationary candidate let R_x(h)=p(h|x), P'_x(z)=sum_{h in z}R_x(h), t=TV(R_0,R_1), t'_0=TV(P'_0,P'_1). The input work per unit time is

    W/theta = J sum_h (R_0(h)-R_1(h))(e_1(h)-e_0(h)) <= B J t.

The input flux entropy production is J Jeff(R_0,R_1), Jeff(P,Q)=KL(P||Q)+KL(Q||P). Coarse input EP is J Jeff(P'_0,P'_1); their difference D_in>=0 by the KL chain rule. Device flux EP contracts under aggregation by log-sum, with excess D_dev>=0 (includes within-block edges). Therefore for the aggregate stationary flux generator with total EP w_c,

    W/theta = w_c + D_in + D_dev <= B J t.

This identity is exact whether or not the observed trajectory is Markov. Positive microscopic stationary support and reciprocity ensure finite KL. For a sequence with fixed exit cap, local visible path TV convergence gives convergence of stationary masses and stationary directed jump fluxes: projected jump counts are bounded in second moment by a common Poisson domination, hence uniformly integrable. Coarse EP is lower semicontinuous (zero target edges can contribute nonnegative excess), so liminf w_c>=w. No convergence of unbounded microscopic energies is required.

A quick gap certificate: write F_z=J P'_0(z), G_z=J P'_1(z), r_xz(h)=R_x(h)/P'_x(z) in block z and v_z=TV(r_0z,r_1z). Then

    J(t-t'_0)<= sum_z min(F_z,G_z) v_z
             <= sqrt(D_in * C),   C=sum_z min(F_z,G_z)^2/[2(F_z+G_z)].

First bound is triangle inequality for F r0-G r1, second is Pinsker in the conditional KL expression and Cauchy–Schwarz. Thus if limiting W/theta=w+Delta, Delta>=0,

    w+Delta <= B J t0 + B sqrt(C_target Delta).

For B<Bcrit this yields positive Delta or infeasibility (quadratic discriminant test). For B=0 and w>0 impossible. A sharper bound and matching achievability below.

## D3. Optimal hidden posterior refinement and relaxed frontier

Use equal-prior comparison even if actual pi is unequal: s_z=(P_0+P_1)/2, m_z=(P_0-P_1)/(P_0+P_1), t0=sum s_z |m_z|. For fine states use mass s_h=(R_0+R_1)/2 and m_h=(R_0-R_1)/(R_0+R_1). Conditional mean of m_h in block z is m_z. Jeff(R_0,R_1)=4 E_s f(|m_h|), f(a)=a atanh(a), strictly increasing and strictly convex on [0,1). If a_z=E[|m_h||z], then |m_z|<=a_z<1 and t=sum s_z a_z. Jensen bounds hidden EP by

    D(t) = 4 J min { sum_z s_z [f(a_z)-f(|m_z|)] :
                        a_z>=|m_z|, sum s_z a_z=t }.

The minimizer is a_z=max(|m_z|,lambda), with lambda chosen for the weighted sum. Proof: exchange an increment between two nonbound coordinates with unequal a; strict increase of f' makes the lower one cheaper. Equivalently KKT of separable convex program. Attainment: split each z into signed classes +a_z,-a_z with probabilities (1+m_z/a_z)/2, (1-m_z/a_z)/2 under s_z, and set fine distributions to s_h(1+/-m_h). Omit zero weights; if a_z=0 use one class. Both conditional distributions are positive on retained classes and aggregate to P_x. At most two fine classes per z suffice for this informational optimum. D(t0)=0, D strictly increasing for t>t0, convex and continuous, diverges as t->1. This is the conditional refinement version of standard symmetric f-divergence versus variation bounds.

Thus every limiting passive sequence with fixed K has subsequential t in [t0,1), W/theta>=w+D(t), W/theta<=BJt. Bounded work and Jeff>=4t atanh(t) exclude t->1. This statement follows also by extracting finite vectors a_z as P'_x->P_x and applying Jensen, so no continuity assumption on high-dimensional hidden probabilities. Define

    Bmin=min_{t in [t0,1),t>0} (w+D(t))/(J t);
    t*(B)=min{t in [t0,1): w+D(t)<=BJt}.

The minimum defining Bmin exists for w>0 (divergence at t->1 and w/t at t->0). B<Bmin impossible. For B>Bmin there is a strictly feasible t; convexity of D means t* can be approached by strictly feasible t. Therefore the lower bound W_rel>=w+D(t*) is attainable as an infimum by D4–D5. If B>=Bcrit and t0>0, t*=t0 (provided B>Bmin for stated equality). If t0=0 use Bcrit=infinity.

In the uninformative case P_0=P_1, D(t)=4J t atanh(t). Then Bmin is min_{0<t<1} [w/(Jt)+4 atanh(t)]. For B>Bmin the root is the smaller feasible solution w+4J t atanh(t)=BJt; W_rel=BJt. As B->infinity, t*=w/(BJ)+O(B^-3), excess W_rel-w~4 w^2/(J B^2)>0 for every fixed feasible B. This is not a bound on information-theoretic computational complexity. It arises because the required output itself cannot extract input work. A stationary ring independent of input, rates cw=2c, ccw=c, c=w/log2, gives a fully visible target with this same w and t0=0.

## D4. Efficient passive lifting with strict harvest slack (constructive proof)

This is the key new upper-bound mechanism. It replaces the lossy independent latch/charger from C2 by weak reservoir-dependent modulation of energies attached to computational states themselves.

In fact use any finite autonomous input (reciprocal irreducible Q_X, stationary pi) and finite irreducible target Y=(X,Z) as in C1. w=target full EP minus intrinsic input EP, equal to sum U g log(g/g_reverse), and assume w>0. Suppose dimensionless coarse energies e_x(z) are admissible with strict slack in the input modulation span bounds and their target source work exceeds w. Scale them to a reference family b0 e_x(z) supplying exactly w, with b0>0 and slack remaining. Write c=sum_{x,y,z} U(x,z)q_xy(e_y(z)-e_x(z))>0, b0=w/c. In binary case choose e_0=0, e_1(z)=sign(P_0(z)-P_1(z))/2, so c=Jt0 and span 1 when t0>0. Fix Kcap>K0; choose a fixed ladder rate R>0 with 2R<Kcap-K0. Choose eta down to zero, b(n)=b0-eta for n<0 and b0+eta for n>=0, delta=eta^(3/4) (reference numerical units, sufficiently small). Device states (z,n), -L<=n<=L, energy

    E_x(z,n)/theta = -delta*n + b(n) e_x(z).

Input autonomy unchanged; span cap satisfied by slack, in binary <=b0+eta. Stable-state span may grow. For oriented reciprocal edge i->j at x with f=g_x(i,j), r=g_x(j,i), set residual a(b)=log(f/r)+b(e_x(j)-e_x(i)). On an infinite region of constant b, split reverse rates r_l=r*weights as in B3 on adjacent lattice points k delta,(k+1)delta bracketing a(b); forward rates f_l=f*(r_l/r)*exp(l delta-a(b)). Then sums are r and f, ratio exp(l delta+b(e_i-e_j)) exactly. Across the interface choose forward rates using b(n) at source (i,n) and shifts l; define reverse rate from (j,n+l) as forward times exp(E_x(j,n+l)/theta-E_x(i,n)/theta). Remove reciprocal pairs outside interval. For each z ladder (z,n)->(z,n+1) at rate R and reverse via LDB. Thus all transitions passive; each jump energy change uniformly bounded as eta->0 (residual shifts delta*l bounded, e finite). Target device edges may have zeros; omit missing pairs. All finite joint chains irreducible: use ladder to move to n=0, follow any target edge with nonzero split channel, input edges unchanged, ladder again. L chosen larger than max shift d. No extra latch/controller.

Interior observable rate error uniformly tends to zero: forward oriented rates sum exactly f unless boundary truncation. Reverse at (j,n) uses weights evaluated at b(n-l), multiplied by exp((b(n)-b(n-l)) e_j). Compare with reverse rates at b(n) for homogeneous lattice. Triangular reverse-weight functions of a have Lipschitz constant O(1/delta) on their support (differentiate linear interpolation of exp(a) between adjacent grid points; ratio <=exp(delta)/delta); only a bounded number of shifts in the union of supports because eta/delta->0. Thus absolute sum rate error <=nu=O(eta/delta+eta)->0. Ladder reverse bounded R exp(O(eta)) and forward R; actual device exit <=K0+2R+o(1) except boundary, where removal only reduces it. Same estimates with arbitrary finite target energies. At fixed eta,delta, d is finite. Away from interface/boundary all observable rates exactly G.

Mean drift of energy-coordinate S=delta*n in each homogeneous tail, under stationary target U, is

    mu(b) = w-b c + extra(b,delta) + delta R(1-exp(-delta)),
    0<=extra<=A delta^2/8.

Proof: mean residual target affinity equals w+b sum U g(e_j-e_i)=w-bc by stationarity of e_X(Z). Split channel excess = sum of forward/reverse flux times allocation KLs, bounded by delta^2/8 each (B3). Ladder term is O(delta^2). Consequently mu(b0-eta)>0 and mu(b0+eta)<0 since delta^2=o(eta). This is a two-sided restoring drift, paid for by a modulation change tending to zero.

Boundary concentration lemma (proof included because a naive reflected Lyapunov can fail when corrector changes sign at a removed edge):
Fix eta,delta,R so the two tail means have opposite inward sign. Pick central finite band C={|n|<=d+1}; boundary strips B_L={|n|>L-d}. In either homogeneous tail before hitting C or B_L, use outward coordinate S_out=+delta*n on right, -delta*n on left. Its conditional drift b_y has negative U mean mu_out. Solve finite Poisson equation G v=mu_out*1-b with Uv=0. Then drift of S_out+v(Y) is exactly mu_out<0. Its jumps and rates are bounded at fixed parameters. Taylor expansion with bounded remainder gives generator of exp(lambda(S_out+v)) nonpositive for sufficiently small fixed lambda>0. Stopping at first hit C or B_L bounds probability that an excursion from C reaches B_L by C1 exp(-c1 L): start within d levels of C, boundary coordinate at least delta(L-d)-osc(v). Optional stopping justified by finite domain, or stop at bounded times then take limit. Dynkin for linear corrected coordinate also bounds expected time to hit C or B_L from an interior tail by O(1+L).

From any point in B_L choose fixed depth M (in levels) large enough that at distance M from B_L the same exponential bound gives probability <=1/2 to revisit B_L before C. A prescribed run of <=M+2d+2 inward ladder jumps has probability bounded below in a fixed time, uniformly in L, because ladder rates bounded below, total rates bounded above, and no missing inward edges. Repeated time blocks therefore reach this depth or C in uniformly bounded mean time; prior to reaching depth, states lie in the bounded-width outer strip. Once there, the interior hitting-time bound applies and probability of returning to B_L before C <=1/2. Iterate (geometric number of attempts). Expected time from B_L to C is O(1+L), uniformly over boundary entry states at fixed parameters. For large L, depth remains in homogeneous tail; both signs handled identically. Excursion counting at stationarity: rate of exits C is at most common total exit cap; each has probability <=C1 exp(-c1 L) of ever hitting B_L and expected remaining duration <=C2(1+L). Stationary fraction in B_L is bounded by their product (renewal reward or stationarity/Palm formula for exits and subsequent occupation, finite irreducible chain). Thus stationary boundary mass tends to zero. Constants may diverge as eta->0; no uniform logarithmic state scaling asserted.

Couple stationary candidate on [-T,H] to target started at its visible state at -T using common jumps; failure hazard <=nu+2Kcap 1_{B_L}. Therefore joint path TV on [0,H] <=mu_G(T)+(T+H)(nu+2Kcap P(B_L)). For every H,epsilon first choose T for target mixing, then eta small, delta as above, then L large. Diagonalize over H and epsilon to get local convergence. Dimensionless source work = sum p(x,z,n) q_xy b(n)(e_y(z)-e_x(z)); as b(n)->b0 uniformly and visible marginal->U this tends to b0 c=w. Work never supplied by hidden auxiliary channels. This proves zero-gap sufficiency under strict coarse harvest slack. Kcap=K0>0 is possible by first scaling target device rates by 1-s (input unchanged), keeping strict energy slack by continuity of finite stationary law and w, and applying result with Kcap to each slowed target before diagonalizing s->0. Kcap<K0 impossible by convergence of stationary fluxes and positive target masses. No sharp reservoir state count or preparation cost here.

## D5. Attaining the relaxed binary frontier

For any strictly feasible t (w+D(t)<BJt), construct the optimal fine distributions R_x(z,a) from D3, with conditionals r_xz(a), all positive on retained common label support for each z. Define an augmented target device (z,a):
- Input flips leave z,a unchanged.
- At any target device transition z->z', sample destination a' from r_xz'(a'), independently of source a. Rate g_x(z,z') r_xz'(a'). Reciprocal support; exact strong lumpability to original target. In prescribed mass U(x,z) r_xz(a), normalized forward and reverse pair flux distributions both r_xz times r_xz', so device cross-block EP exactly equals coarse device EP.
- Within block (x,z), use reset rates gamma rho_xz(a') for a'!=a, with
    rho_xz = r_xz - [sum_y q_yx U(y,z)(r_yz-r_xz)]/(gamma U(x,z)).
  (sum over y!=x). For sufficiently large finite gamma all entries positive and sum to one. Direct substitution shows exact stationary balance: the target z-divergence cancels the input's coarse divergence, leaving the bracketed hidden input residual, which the reset cancels. For singleton block no residual or reset.
- Internal reset EP is O(1/gamma): forward/reverse stationary fluxes order gamma with differences O(1) and relative difference O(1/gamma); finite fixed positive r. Input EP is precisely coarse input EP + D(t).

Hence augmented target work w_aug=w+D(t)+O(1/gamma), with exact visible target trajectory law. Its observable input distinguishability as a target on (z,a) is t. Choose gamma finite large enough that w_aug<BJt. Apply D4 to augmented target using its own finite K0_aug, then project a and reservoir out. This gives passive approximations at some finite Kcap with work tending to w_aug. Let gamma->infinity and take t->t*(B) through strictly feasible points in the outer inf over K. Together with D3 proves W_rel(B)=w+D(t*). The internal label refinement is an intermediate target, not a claim that two physical hidden states suffice for the entire passive realization. Fixed speed limit matters, as below.

## D6. Strict finite-speed penalty for hidden refinement

This uses the full required Markov path, not just stationary fluxes. For sequences approaching target locally at fixed K, let D_dev be excess microscopic device EP over aggregated device EP. Along a subsequence suppose D_dev->d finite. Let c=(x,z), b=(x,z') be a positive target device edge. Define conditional forward microscopic exit rates r_i into b, and time-reversed exit rates s_i into b, given microscopic i in c. Reversed generator q*_ij=p_j q_ji/p_i has same total exit as forward by stationarity, so both <=M=K+max_x q_x. Conditional means a=F_cb/U_c and a'=F_bc/U_c (use actual aggregate flux and mass along sequence, limits positive). Define v_e=TV of the normalized microscopic pair flux distributions forward vs reversed on the edge. Log-sum chain rule and Pinsker give v_e<=sqrt(D_dev/[2(F_cb+F_bc)]), and source marginal contraction gives E_c|r_i/a-s_i/a'|<=2 v_e.

Observed Markov law fixes a further moment:
    E_c[r_i s_i] -> a_target a'_target.
Proof: stationary observed triple b,c,b at times 0,t,2t equals U_c times E_c[P_i^*(Y_t=b) P_i(Y_t=b)] by conditional past/future independence. Uniform rate cap M gives each factor t*s_i or t*r_i plus O(M^2 t^2), uniformly in microscopic order, by uniformization (for small t). Take sequence limit for fixed t<H/2, then t->0. Target Markov triple gives stated product. Thus
    E_c[(r_i/a-1)^2]
      <= (M/a) E_c|r_i/a-s_i/a'| + o(1),
and similarly for s_i/a'-1. Follows by adding/subtracting E(r_i s_i)/(aa') and using exact means. Hence limsup E|r_i-a| <= sqrt(2 M a_target) [d/(2(F_cb^*+F_bc^*))]^(1/4), and analogous for s_i. For absent target edges, mean r,s->0 suffices; no ratio needed. No independence of hidden transitions is assumed.

Stationary microscopic balance at c=(0,z): net device cross-block plus internal flux cancels input imbalance. Subtract coarse balance multiplied by conditional r_0z(h). This leaves incoming input flux times (r_1z-r_0z), bounded in L1 by sum over outgoing device neighbor rate deviations times U_c plus absolute intra-block divergence. Intra-block EP D_int<=D_dev and activity <=K imply total L1 intra-block divergence <=sqrt(2K D_dev): edge inequality (F-G)log(F/G)>=2(F-G)^2/(F+G) then Cauchy–Schwarz. Therefore with limiting fine distinguishability t,

    2 J(t-t0) <= C_K d^(1/4) + sqrt(2 K d),
    C_K = sum_{c=(0,z), b=(0,z'), positive target edges}
       U_c [sqrt(2M a_cb)+sqrt(2M a'_cb)]/[2(F_cb^*+F_bc^*)]^(1/4).

Here a_cb=F_cb^*/U_c=g_0(z,z'), a'_cb=F_bc^*/U_c. Indeed J(t-t0)<=sum_z min(J P0,J P1) TV(r0z,r1z), no larger than half the weighted L1 of the incoming input residual summed at x=0. Constants finite; bound conservative. This is an asymptotic inequality under local path convergence, not a finite-epsilon formula. In particular d=0 forces t=t0. If t>t0 it gives strictly positive minimum d by scalar inversion.

Combine with D3: any limiting power must satisfy W/theta>=w+D(t)+d, W/theta<=BJt and the preceding relation. This is a stronger computable fixed-K outer relaxation. Suppose Bmin<B<Bcrit and W_B(K)=W_rel finite. Then there exist arbitrarily accurate fixed-K candidates approaching W_rel (diagonalize if infimum not attained); t subsequential limit must satisfy t>=t* by feasibility, D strictly increasing above t0 implies t=t*>t0 and d=0 by equality of lower bounds. Contradiction. Therefore positive finite-speed excess (or infeasibility) for every fixed K. The relaxed frontier requires outer K->infinity in this region; no claim of quantitative sharpness of C_K. This strengthens the initial question: finite speed can be unnecessary for zero-gap informative targets but is an unavoidable thermodynamic constraint for targets requiring new hidden input distinctions. General exact fixed-K frontier still open.

## D7. General finite inputs: strict-slack zero-gap criterion

For an autonomous finite irreducible input, allow per-edge modulation bounds B_xy=osc_h(e_y-e_x). Define maximum coarse source work C(U,B) by the finite linear program

    maximize sum_{x,y,z} U(x,z) q_xy (e_y(z)-e_x(z))
    subject to osc_z(e_y(z)-e_x(z))<=B_xy on each allowed input edge.

Span constraints are linear pairwise difference inequalities. Energy gauges (input-dependent constants independent of z, and common z-dependent functions) leave objective and constraints invariant; fix e_ref(z)=0 and e_x(z_ref)=0 to make feasible set compact via graph paths. Under bounded rates and exact local trajectory approximation, zero excess w implies hidden input EP contraction gap tends to zero. Conditional KL along each positive input edge, with positive U, gives TV(r_xz,r_yz)->0; connect to a reference input via graph paths. Define effective coarse energies as microscopic expectation under common reference conditional r_ref,z. Their modulation spans obey constraints by averaging, and actual source work differs from coarse objective by at most sum input flux times B_xy TV(r_xz,r_ref,z) ->0. Gauges harmless by stationary input. Compactness of the LP and convergence of U then force w<=C(U,B). Conversely w<C(U,B), w>0 permits scaling a maximizing coarse energy family to w with strict slack on positive budgets, then D4. Zero-budget edges remain exact under scaling if their energy differences are identically zero after gauge (the only constant difference at fixed z is removed by e_x(z_ref)=0), so no problem across n. Thus strict-slack criterion generalizes. Exact relaxed frontier for multivalued input requires optimizing over posterior refinements and joint energy span constraints; not solved here. No uniform across-context power optimum: a load may change stationary U, w and the energy-harvest geometry.

## D8. Numerical checks and implications

Executed check_stationary_efficiency.py. Informative prior target w=.8561882025504062, A=7/3, K0=11/3, t0=1/3, J=1/2. Bcrit=5.1371292153, Bmin=4.1444720324 (scalar floating optimizations). Representative relaxed frontier: B=4.14861650 -> t*=.47162553, W=.97829672; B=4.35169563 -> t*=.40999971, W=.89209698; B=4.97336644 -> t*=.34461662, W=.85695237; B=6 -> W=w. Uninformative matched-w ring: Bmin=5.5868446188, Bcrit=infinite; B=6 -> W=1.18788684, B=10 -> .92551332, B=20 -> .87141407. These are floating evaluations of analytical frontier, not finite-device optimizers or interval-certified thresholds.

Efficient lift, R=.1, (eta,delta,L)=(1,.5,256),(.5,.25,512),(.25,.125,2048),(.125,.08,4096),(.0625,.05,8192): device states 1539,3075,12291,24579,49155; one-unit path TV upper estimate .2410931,.1003386,.0308077,.0083942,.00219091; W .8056938,.8167481,.8424211,.8528245,.8556346. Last exit cap 3.8679245, B=5.1996292. Work slightly below w at finite approximation error is allowed; no claim of beating exact minimum. For fixed eta=.5 etc, numerical errors from sparse solve, no interval certification. All detailed balance, balance residual, split bounds, drift signs and 1000 random input converse checks passed. Earlier attempt used incorrect channel forward ratio (omitted coarse energy change); test caught it, corrected to f*(r_l/r)*exp(l delta-a). First sparse solve with dense normalization row exhausted memory at largest cases; corrected using one fixed component then normalize, all listed runs completed. Augmented gamma=10,100,1000, fixed slightly positive refinement with D_in=.0826981982: extra reset EP .0191638310,.00190300956,.000190290877, matching O(1/gamma). Fine-refinement marginal and Jeff identities tested at computed frontier points. No independent verification of proof or physical experiment.

Foundational synthesis: required stationary representation determines potential to harvest input work, target temporal law determines required work, hidden posterior refinement bridges the mismatch at a precisely quantifiable thermodynamic cost, and finite kinetics can impose a further irreducible price. Distinguish the statistical optimum (D(t)), physically attainable relaxed frontier, and fixed-rate frontier. No claim that all information is thermodynamically useful, or that information alone determines physical costs across substrates. The current construction has unpriced kinetic gating and high hidden state count; preparation and hardware locality remain separate. The previous C1 existence result has fixed coupling and rates but can have high power; D4 closes the zero-gap case with strict harvest slack and D5 gives a general binary relaxed optimum.

## D9. Prior art and next step

Established ingredients: TV duality, log-sum/chain-rule contraction, bipartite entropy balances, posterior mean-preserving refinement, convex water filling, hidden Markov rate splitting, Markov-additive drift and coupling. Closest leads inspected in this pass:
- Gilardoni, On the minimum f-divergence for given total variation, C. R. Math. 343 (2006) 763–766, doi:10.1016/j.crma.2006.10.027 (publisher abstract including symmetric formula; corrigendum exists, not read); direct antecedent of unconditioned Jeffreys/variation lower bound.
- Blackwell (1951/1953), comparison of experiments; established convex order. Bergemann and Morris, Information Design: A Unified Perspective (2019), doi:10.1257/jel.20181489 (search excerpt; posterior refinement). Our conditional water filling is an elementary optimization, novelty not assumed.
- Barato, Hartich, Seifert, Efficiency of cellular information processing, arXiv:1405.7241 (2014), doi:10.1088/1367-2630/16/10/103024 (abstract; K8 predecessor). Horowitz and Esposito PRX 4 031015 (2014) (abstract).
- Esposito and Parrondo, Stochastic thermodynamics of hidden pumps, arXiv:1310.2987v3 (2015), doi:10.1103/PhysRevE.91.052114 (HTML abstract/intro accessed; time-dependent reversible pumps and fast-pump limits, not our autonomous input-only work source; full theorem comparison pending).
- Bryant and Machta, Energy dissipation bounds for autonomous thermodynamic cycles, PNAS (2020), https://pmc.ncbi.nlm.nih.gov/articles/PMC7035472/ (read derivation through Eq. 9; directed stochastic control and thermodynamic friction in diffusion models, different accounting boundary).
- Shiraishi, Funo, Saito, Speed Limit for Classical Stochastic Processes, PRL 121 070601 (2018), doi:10.1103/PhysRevLett.121.070601 (abstract). Standard current/activity inequality; D6 adds observable Markov triple and hidden-flux equality constraint.
- Markov-additive stability/reflection literature: Asmussen and others; Boundary problems for additive processes defined on a finite Markov chain (Cambridge, search excerpt); Potential Measures of One-Sided Markov Additive Processes with Reflecting and Terminating Barriers (Cambridge, search excerpt). Excursion/Poisson-corrector methods are standard.
- Boyd et al., Non-Markovian momentum computing, PRResearch 3 023164 (2021), doi:10.1103/PhysRevResearch.3.023164 (abstract): further warning that even-variable rate-equation constraints cannot be universal.

Novelty not established; the main candidates are D3–D5 sharp power–coupling frontier for an entire prescribed observable Markov process with hidden passive devices, D4 zero-gap fixed-rate strict-slack lift, D6 finite-speed separation, D7 general-input harvest LP. Full closest-theorem originality comparison and independent adversarial proof audit required. The highest-value next problem is exact W_B(K) in the intermediate region (and critical boundary B=Bmin), then general finite-input relaxed frontier and uniform contextual work acquisition; do not spend first effort on numerical reservoir tuning. Also develop locality-constrained realizability and independent proof audits. Main branch unchanged.
