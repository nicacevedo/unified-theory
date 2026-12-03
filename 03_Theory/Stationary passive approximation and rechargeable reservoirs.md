# Stationary passive approximation with a rechargeable reservoir

Baseline 4d9bf7d. Author proof, not independently refereed or novelty-cleared. Extends the preceding finite-horizon reservoir and exact Markov-interface notes. Time expressed in a fixed reference unit, theta=k_B T. Companion check_stationary_recharge.py was executed locally (NumPy/SciPy); numerical results are not interval certificates.

**Review status (3 December 2026):** see [Report G](../07_Reviews/2026-12-02%20Repository-wide%20assessment/reports/G%20-%20Branch%20conversation-a.md), a read-only second-session AI review of the prior snapshot, not human peer review. Scientific originality is unconfirmed. The reviewer did not separately check C3 constants or the C5 compactness proof. Post-cutoff citation leads require direct source verification; do not rely on the Hexagon index as primary literature.

## C1. The stationary density theorem (main result)

Fix an irreducible finite autonomous input X, with m>=2 values, generator Q_X, reciprocal support, stationary marginal pi, and 0<q_min<=q_x=-Q_X(x,x)<=q_max. Fix a finite irreducible stationary bipartite target (X,Z) with generator G, reciprocal fixed-input device rates g_x(z,z'), stationary law U, K=max device exit rate. All variables even under reversal. Use K8 accounting, one bath, ideal input-dependent kinetic barriers, no intrinsic input-maintenance, fabrication or controller costs. Physical device h is allowed to include hidden degrees of freedom, and output is a deterministic map independent of x.

For every H>=0 and epsilon in (0,1), a finite *stationary*, passive, autonomous-input device approximates the target joint observable path law on [0,H] in TV <=epsilon. One family has, with constants independent of H and epsilon:
- zero auxiliary work;
- fixed finite cap on device exit rates and on absolute energy changes of device jumps;
- fixed finite bound on input modulation span and on input energy changes per switch;
- stationary mean supplied work rate bounded independently of H and epsilon;
- N=O(1+log((1+H+log(1/epsilon))/epsilon)) device states, with stable-state energy span of the same order.

The constants depend on the target, including its input dwell rates; no uniform target-independent constant or efficiency optimum is claimed. A clamped input (m=1) is excluded. The global input is a continuing source of work, not an equilibrium bath. Exact all-time equivalence need not be possible. Passive refers to fixed-input detailed balance only, not joint equilibrium.

## C2. Construction with a single bounded-energy latch and scalar reservoir

First use B3 of Finite-horizon physical realization and reservoir tradeoffs: choose any fixed delta>0. For each reciprocal target edge f=g_x(i,j), r=g_x(j,i), put k0=floor(log(f/r)/delta), t=(exp((k0+1)delta)-f/r)/(exp((k0+1)delta)-exp(k0 delta)). Split reverse rates r*t,r*(1-t), and forward rates by multiplying with exp(k0 delta), exp((k0+1)delta), respectively; omit zero channels. Orient i->j, channel shift s=k0 or k0+1, reverse shift -s. Let d>=1 bound all |s|. K>0 in nontrivial case (the constant-output target needs no construction).

Hidden device state is (z,a,n), where a is an m-valued latch, n integer in [-L,L], and L>=max(d,k,1) to be chosen. Energies, in units theta:

    e_x(z,a,n) = -delta*n + B 1{a!=x}.

B,k,R0,u,v are positive constants chosen below, k an integer. Allowed transitions are:
1. Target channels: (z,a,n)->(z',a,n+s), rates exactly the split target rates, unchanged latch. Reverse edges reciprocal. Remove an edge in both directions if an endpoint lies outside range.
2. Passive ladder: (z,a,n)->(z,a,n+1) at rate R0, reverse R0 exp(-delta), whenever both endpoints in range.
3. Charging: at fixed x, for each a!=x and n>=k, (z,a,n)->(z,x,n-k) at rate u, reverse v, with B=delta*k+log(u/v). Both endpoints nonnegative; reverse edge removed at upper boundary if unavailable.
4. Unshifted latch reset: for a!=x and n<k, (z,a,n)->(z,x,n) at rate u, reverse u exp(-B).
5. Input transitions leave all device coordinates unchanged and have exactly Q_X, independently of device.

Every device edge obeys log(q_ij/q_ji)=e_x(i)-e_x(j); there is no ongoing auxiliary driving. The input changes only the latch mismatch energy, by 0 or +/-theta B. The charging step reduces latch energy B while raising reservoir energy theta delta*k. The ladder releases excessive stored energy and ensures accessibility. The latch can be changed at n=-1; ladder reaches every n; to execute any target device edge first move n to 0 and use a nonzero split channel. Along joint target paths this proves irreducibility of the finite joint process. If each g_x is irreducible, clamped microscopic generators are also irreducible. If additionally requiring clamped irreducibility with reducible g_x, add tiny symmetric z-only transitions (energy independent of z), bounded rate eta and path error <=eta(H+T), tending to zero; this is optional and not needed for the stated theorem.

All constants fixed before choosing L. Exit cap <=K+R0(1+exp(-delta))+u+(m-1)(v+u exp(-B)) (loose common bound). Device transition energy change <=theta max(delta*d,delta,B,|B-delta*k|). Input modulation span <=2 theta B; absolute changes <=theta B. Clamped energy span <=theta(2delta L+B). Mean source work W_L is nonnegative at stationarity and <=theta B A_X, A_X=sum pi_x q_x, by per-switch bound. Thus even a pointwise cap on input energy changes is preserved, not merely their mean. The source's own cost to maintain autonomy is not included. N=|Z| m(2L+1).

## C3. Uniform exponential localization of stored resources (proof)

Use the piecewise Lyapunov function V(x,z,a,n)=e^{-lambda n} for n<0, and c(x,a)e^{lambda n} for n>=0, with c=2 if a=x, c=1 otherwise. It dominates exp(lambda |n|). Pick constants explicitly, in reference time units:

    R0=2(e K d+1)/(1-exp(-delta/2)),
    lambda=min(delta/2,1/d,1,q_min/[8e(K d+R0)]),
    k=ceil(log(4)/lambda),
    u=4(q_max+q_min+1),
    v=q_min/[4(m-1)exp(lambda k)],
    B=delta*k+log(u/v)>0.

For n<=-d-1, latch transitions have zero shift, V independent of input and latch. Target contribution divided by V <=K(exp(lambda d)-1)<=e K d lambda. Ladder contribution is -R0(1-exp(-lambda))(1-exp(lambda-delta))<=-R0 lambda(1-exp(-delta/2))/2. Thus total <=-lambda. At a lower boundary only outward negative shifts with positive V increments are removed; bound is preserved.

For n>=k+d+1, target plus ladder positive contribution divided by V <=K(exp(lambda d)-1)+R0(exp(lambda)-1)<=q_min/8. In match state a=x all input changes reduce c by factor 1/2, giving <=-q_min/2. Each reverse charging edge increases V by factor exp(lambda k)/2, with total contribution <=(m-1)v exp(lambda k)/2<=q_min/8. Total <=-q_min/4. In mismatch state, input term <=q_max; charging forward changes V by factor 2 exp(-lambda k)<=1/2, contribution <=-u/2. Total <=-q_min/4. At upper boundary all removed outward edges (including reverse charger) have nonnegative V increments. Central strip |n|<=k+d+1 has bounded V, bounded jump sizes and bounded exit rates independently of L. Consequently Q_L V<=-gamma V+b, gamma=min(lambda,q_min/4)>0 and some finite b independent of L. For example choose b from maximum total exit cap times maximum V on central strip enlarged by max(k,d,1), plus gamma times that maximum. This bound is very conservative; numerical illustrative parameters are different and not claimed to satisfy these sufficient constants.

Taking stationary expectation gives E V<=C=b/gamma. Hence P(|n|>L-d)<= C exp(-lambda(L-d)). No hidden mixing-time estimate or growth in power is needed to localize the reservoir. If the input never changes, the negative input term in the matched upper tail disappears; this explains precisely why the proof cannot apply to a clamped input.

## C4. Stationary trajectory error and state count

At interior |n|<=L-d all target output rates are exactly g_x, independent of latch and reservoir. Else rates are subsets of target channels. Couple stationary candidate over [-T,H] to target initialized at its visible state at -T, use identical input and common target Poisson proposals until first discrepancy. Conditional rate of disagreement while matched <=K 1{|n|>L-d}; all other transitions invisible. Therefore probability of discrepancy <=(T+H) K C exp(-lambda(L-d)), by stationarity and integration over candidate marginal. The ideal target at time 0 is within mu_G(T)=sup_initial TV(law(Y_T),U) of U. Subsequent path TV contracts. Thus

    TV(P_L[0,H],P_target[0,H]) <= mu_G(T)+(T+H)K C exp(-lambda(L-d)).

Finite irreducible target has exponential mixing (choose a positive-time transition matrix, minorize rows and iterate); choose T=O(1+log(1/epsilon)) so mu_G(T)<=epsilon/2. Then L>=d+ceil(lambda^-1 log(2(T+H)K C/epsilon)), and L>=k+d+2, suffices. This proves C1. The numerical stationary-marginal plus stationary mismatch hazard bound is often far tighter than this uniform theoretical certificate. A simpler first attempt used a reset after every input switch with high input modulation and reset speed; another used one separate bank per input value. Neither is needed: the latch/ledger construction above keeps both modulation and rates fixed and uses a single coordinate.

Fixed L gives a stationary finite process and therefore sustained local behavior. It does not give uniformly small TV of the full trajectory for every H. If stationary ergodic observable laws differ, there is a bounded finite-window test with different means; empirical averages of its shifts converge to those different means, so TV on expanding windows tends to one. Thus the result is about local-TV closure of passive laws, not an exact infinite-path equivalence.

## C5. Sharp capacity order in a joint horizon-tolerance regime; state versus energy storage

Suppose a clamped target g_x is irreducible and nonreversible. Fix tau>0 and a bounded path test in B2 of the previous note giving d_tau(eta)>c>0 for sufficiently small eta. Choose target burn-in L0 fixed with clamped convergence error below half that small eta. For candidate stationary trajectory TV<=epsilon on [0,H], condition on input fixed x through L0+h, where h=min(H-L0, log(1/epsilon)/(2q_x)) (require h>2tau). The event has common probability omega=pi_x exp(-q_x(L0+h)), so conditional TV<=epsilon/omega<=exp(q_x L0)*sqrt(epsilon)/pi_x. After burn-in the target is close to clamped stationary g_x. Candidate clamped evolution is passive and consumes at most its initial excess free energy, bounded by theta(log N+Bspan_x), Bspan_x=osc_h E_x(h)/theta. Applying the adjacent-block converse B2 on h gives

    log N+Bspan_x >= c(floor(h/tau)-1)

for sufficiently small epsilon. In particular capacity is Omega(min(H,log(1/epsilon))) up to additive constants. Combined with C1, in regimes H>=c0 log(1/epsilon) and log(1+H)=O(log(1/epsilon)), the order of the necessary log-state-plus-energy-span capacity is Theta(log(1/epsilon)), for targets with such a nonreversible clamp. Not a sharp coefficient; not a logarithmic lower bound at fixed H. Stationary power lower bound W_L>=theta(w-o(1)) as local TV tends to zero follows from observable forward/reverse path KL lower semicontinuity and subtracting the input EP (B2). The construction's power can be much higher than that bound.

Exact state-energy substitution: choose delta=log 2 for the C2 family. For each n replace (z,a,n) by M_n=2^{floor(alpha(n+L))} copies, alpha in [0,1]. Each copy energy e'_x=e_x+log M_n, distribute each device rate uniformly over destination copies, and keep input transitions copy-preserving. Rates obey LDB exactly since ratio acquires factor M_source/M_destination. Aggregated process and stationary law are exactly preserved (lift stationary mass by uniform conditional copy). Device exit cap unchanged, input modulation unchanged, mean work unchanged; each device jump energy change remains bounded independently of L because log M_n varies by at most delta*(|shift|+1). The new clamped energy span <=B+2(1-alpha)delta L+2delta; log N_new<=2alpha delta L+log N. At alpha=1, e'_x=delta L+B 1{a!=x}, so stable-state energy span is exactly B for m>=2: stored capacity resides in multiplicity, not in energy range. N_new=|Z|m(2^{2L+1}-1). Thus bounded energy span, bounded input modulation, bounded kinetics and bounded power are simultaneously possible by allowing state count polynomial in (1+H+log(1/epsilon))/epsilon (exponent target-dependent). The lower bound above implies polynomial-in-1/epsilon state necessity at bounded energy span in the specified growing-H regime, but exponents are not matched. Discrete state count is not separately fabricated hardware volume; high graph degree and preparation costs remain unpriced.

Additional compactness consequence at fixed H>0: with both N and microscopic exit cap fixed, no sequence of finite passive candidates can approximate a target having a nonreversible irreducible clamp to zero TV on [0,H], even with unbounded energy spans. Proof: fix partition along subsequence; rates and stationary masses have convergent subsequence, giving finite stationary limit, cylinder laws converge by matrix exponentials. Equality on H extends to all finite-time cylinder laws by real analyticity of products of semigroups on the open simplex of positive durations with sum<H. Each clamped limit generator inherits all cycle product identities (polynomial identities, including zeros); each recurrent communicating class has reciprocal edges because a positive edge inside a class lies on a positive directed cycle, whose reverse product must also be positive. Cycle criterion yields reversibility inside each recurrent class. Long fixed-input dwells converge to a mixture of recurrent equilibria, whose projected stationary pair law is reversible. Target clamped irreducible generator must then be reversible, contradiction. No quantitative fixed-H floor or rate-unbounded extension from this argument. The necessity of irreducibility for microscopic clamped states in A2 can thus be relaxed for the reversibility-only conclusion (not automatically for its strong-lumpability or coupling-minimum claims).

## C6. Contexts and non-Markovian targets

For common finite physical context r with root transition multipliers M_{x,r}(z,z') satisfying local detailed balance for observable interaction energy V(x,z,r), multiply both split channels by M and add V to energy. Charger and ladder leave z,r unchanged. Context transitions depend only on x,z,r; preserve input autonomy. If all contexts have a common bound K on root exit rates, C3 works uniformly with that K; C4 applies to each irreducible stationary loaded target, uniformly if their target mixing bound is common. Account for physical context work separately; no sharp uniform contextual power optimum. Contexts sensitive to hidden ledger or latch are excluded.

If a desired non-Markov observable process has a finite bipartite hidden CTMC realization with the same autonomous input and reciprocal device transitions, apply C1 to its full latent target and project again. Thus the density result covers such non-Markov laws, without giving intrinsic bounds in terms of observable law alone. No stationary passive realization at clamped input follows.

## C7. Independent direction: reflection defect as finite-duration preparation cost

Time-reversal symmetry of observed law does not imply reversible microscopic realizability (see Aznagulov v2 and reflection positivity literature below). Extend the previous adjacent-block argument to arbitrary finite hidden time-homogeneous reciprocal candidates, stationary or not. For simplicity no input (or subtract intrinsic input EP as in B2). Let Sigma_t be integrated full EP over [t,t+tau], p_mid microscopic law at midpoint, A a common finite classification of reversed past half-path, B same classification of future half-path over [t+tau,t+2tau]. Conditional on microscopic midpoint i the two halves are independent. Let a_i,b_i be their probability vectors. Adjacent forward/reverse block KL from B2, with identical midpoint marginals, gives Sigma_t >= sum_i p_mid(i) KL(a_i||b_i) by conditional data processing. Hence

    J=sum_i p_mid(i) a_i b_i^T,
    J0=sum_i p_mid(i) b_i b_i^T,
    Sigma_t>=D(J||J0)>=inf_{C in CP probability matrices}D(J||C).

Here CP means a sum of nonnegative rank-one outer products, not quantum complete positivity. Proof: attach independent b_i on both comparison laws and project out i. At equilibrium J=J0. If f takes values in [-1,1], put A_i=a_i dot f, B_i=b_i dot f. Pinsker gives KL(a_i||b_i)>= (A_i-B_i)^2/2 >= -2 A_i B_i. Therefore Sigma_t>=2[-E f(A)f(B)]_+. For stationary target with reflected-history statistic c=E_target f(A)f(B)<0 and full path TV<=epsilon, each first interval needs Sigma_t>=2[-c-2epsilon]_+. Summing disjoint first intervals (overlapping second halves only as test windows) yields prep+operation cost in units theta >=2(floor(H/tau)-1)[-c-2epsilon]_+. Subtract H*s_X in bipartite input case. This bound works for arbitrarily prepared nonstationary candidates; it is not a sharp general minimum. CP is a necessary condition at equilibrium, not a sufficient one for compatible Markov dynamics. For stationary candidates, Aznagulov's reversible companion bound can yield a stronger stationary CP-distance floor; our scope is preparation-inclusive nonstationary approximation.

Example: hidden ring of 12 states, cw=4, ccw=1, uniform equilibrium of the driven generator (stationary, not detailed balance), visible f(j)=cos(2pi j/12). Reflection j->-j maps the generator to its time reversal and preserves f, so the entire visible stationary path law is time-symmetric. C(t)=.5 exp[-5(1-cos(pi/6))*t] cos(3 sin(pi/6)*t). At tau=pi/3, C(2tau)=-0.12293176036. The bound forces asymptotic resource rate >=0.2347823679 despite zero observable path irreversibility; actual ring EP 3 log4=4.15888308 is an attainable upper rate via previous B1 passive preparation construction. These values do not characterize the optimum. The non-Markov nature follows because reversible finite CTMC observation with even variables has nonnegative autocorrelation. Odd variables, inertial dynamics and quantum systems are outside scope.

## C8. Checks, prior art and status

Executed check_stationary_recharge.py. 100 random conditional-KL/CP/negative-correlation checks, ring analytic check, five finite irreducible stationary charged ledgers, all microscopic LDB ratios checked (max numerical log error <1e-14), stationary residual checks, conservative Lyapunov coefficient inequalities checked. For informative previous target w=.8561882, A=7/3, practical parameters delta=.5,k=6,R0=2,u=8,v=.02,B=8.99146455. L=8,16,32,64,128 gives N=102,198,390,774,1542, one-unit path TV coupling upper *numerical estimates* .46418348,.06807011,.002701406,4.842425e-6,1.564484e-11. Mean power/theta approximately 7.18319,7.16666,7.16228,7.16211,7.16211. Max device exit 14.87973 fixed. Input modulation span/theta 2B. Stationary solver floating values, final point close to numerical precision; no interval certification. Practical parameters not required to be the explicit conservative C3 constants (which are very large: k=17237 in this example).

Closest literature read/search scope:
- Wang and Qian, arXiv:1805.09530, infinite detailed-balance lift, already reviewed in B note.
- Esposito and Parrondo, Stochastic thermodynamics of hidden pumps, arXiv:1310.2987, PRE 91 052114 (2015), https://arxiv.org/abs/1310.2987 ; abstract/search excerpts. Hidden driven pumps can induce effective Markov rates/forces; must compare full construction and time-scale assumptions before novelty claims.
- Barato, Hartich, Seifert, PRE 87 042104 (2013), https://doi.org/10.1103/PhysRevE.87.042104 ; abstract, autonomous bipartite sensory networks.
- Barato and Seifert, Thermodynamic cost of external control, arXiv:1704.03480; abstract; autonomous control cost distinct from K8.
- Functional thermodynamics of Maxwellian ratchets, PRResearch 2 033334 (2020), https://doi.org/10.1103/PhysRevResearch.2.033334 ; abstract, input-output transformations and physical ratchets.
- Aznagulov, Thermodynamic Realizability of Hidden Markov Processes, arXiv:2609.14623v2, https://arxiv.org/html/2609.14623v2 ; verified Nov 20 revision, abstract and sections 1-2. Reversible companion path KL<=T sigma/4, completely monotone sojourn floor, explicit retraction of v1 zero-floor conjecture. Direct prior art against claiming all time-symmetric hidden laws can be cheap. Full proofs not independently verified.
- Raux, Maier, Seifert, arXiv:2608.03619v1, https://arxiv.org/html/2608.03619v1 ; abstract/intro, correlation asymmetry bounds, differs from reflected same-statistic negative correlation.
- Complete positivity and equilibrium realizations of reversible observations, https://hexagonmath.org/2611.00658v1 ; third-party preprint index/abstract only (not an arXiv identifier); claims all-window CP insufficient and dissipation bounds. Treat as literature lead, not independently validated result.
- Dechant, Thermodynamic bounds on correlation times, arXiv:2303.13038 ; abstract, time-symmetric observable dissipation inference.

Novelty not established. C1-C5 are the key candidates, especially fixed kinetic/input-energy/power caps with logarithmic energetic reservoir count, exact multiplicity alternative, and growing-window matching capacity order. The Lyapunov method, passive charging, hidden pumps, and lifting ingredients are standard. The C7 nonstationary extension is worth comparing directly with existing reflection/deletion-deficit and correlation bounds. Main remains unchanged. Next priority: sharp stationary power/coupling trade-off; can the recharge overhead be reduced to the target work floor at fixed finite rate and input modulation? Constrain graph locality, preparation, and control costs. Independent review and full closest-theorem originality audit are necessary before publication.
