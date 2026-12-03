# Minimum resources for exact informative Markov interfaces

2 December 2026. Baseline 84712082cbf639ca157bad5b362d4c28fed46bf8. Author derivations, not independently refereed or novelty-cleared. Companion check_contextual_realization.py (Python 3, NumPy, SciPy). This extends Constructive resource-preserving reduction and Stationary contextual substitution; it is not a general substrate-ranking theorem.

**Review status (3 December 2026):** see [Report G](../07_Reviews/2026-12-02%20Repository-wide%20assessment/reports/G%20-%20Branch%20conversation-a.md), a read-only second-session AI review of the prior snapshot, not human peer review. Scientific originality is unconfirmed. A2 overlaps the [forest lemma (P1)](Passive%20versus%20driven%20separation.md) §2; A4 was not separately checked. A6 was re-derived.

## A1. Exact resource minimum for a specified Markov interface

Let X be a finite irreducible autonomous CTMC (row generator Q_X), with stationary mass pi. Device h is finite, bipartite with X, with rates k_x(h,h') of reciprocal support, positive joint stationary mass, and one-bath local detailed balance (LDB) at theta=k_B T, allowing antisymmetric auxiliary work. Account for source energy compensation and auxiliary work, excluding intrinsic input maintenance, as in K8. The output z=f(h) is a fixed surjective partition independent of x, fully observed along with X. The specified target is a finite stationary bipartite CTMC on (x,z), same Q_X, reciprocal fixed-input rates g_x(z,z'), strictly positive joint law U(x,z). For the passive part assume each clamped microscopic generator irreducible; consequently g_x irreducible if exact. We may restrict the target class to irreducible g_x throughout. No simultaneous input/device jumps, hidden external controller, costs of fabrication or preparation, or momentum-like odd variables.

If any hidden realization reproduces the full stationary joint path law, then the stationary flux from (x,z) to (x,z') is F=U(x,z)g_x(z,z'). This follows by expected jump counts in any interval, even for weak lumpability. For each x,z, the conditional mean microscopic rate out of the block is sum_{z'!=z}g_x(z,z'). Thus the direct realization simultaneously minimizes device state count m=|Z|, mean activity A*=sum_{x,z,z'!=z}F, maximum microscopic device exit rate K*=max_{x,z}sum_{z'!=z}g_x(z,z'), and stationary modeled work

    W*/theta=ell(U)+sigma(F),
    sigma(F)=sum_x sum_{z<z'} (F-F') log(F/F').

ell is the K8 input-learning term, sum_{x,y!=x,z} pi_x Q_X(x,y) phi(U(x,z)/pi_x,U(y,z)/pi_y), phi(a,b)=a log(a/b)-a+b. Zero edges contribute zero. State count follows from surjectivity; activity and exit cap from the flux counts and conditional averaging. Work follows by the two log-sum contractions in Constructive resource-preserving reduction, section 2. Attainment: choose exactly m states with target rates; flat energies and work theta log(g/g_reverse) on reciprocal edges make the generator admissible in the ideal driven-allowed class. This also handles exact task and all noninvasive observation contexts. The work lower bound is for K8, not total implementation energy. These minima are largely an immediate corollary of known flux aggregation and the project's previous proof, not an independent novelty claim.

## A2. Passive exact realization iff all fixed-input generators are reversible

Passive means zero auxiliary work in all device edges. For each x, let R_x be the microscopic device generator, reversible for Gibbs mass nu_x(h) proportional to exp(-E_x(h)/theta), assumed irreducible. Necessity proof:
1. For any x and L,s>=0, condition the original stationary process and the target on X_0=x and no input jump through L+2s. This event has common probability pi_x exp(-q_x(L+2s)), q_x=-Q_X(x,x)>0 (also valid if q_x=0). By autonomy, conditional device evolution is exactly the clamped generator, initialized with the stationary conditional device law. Equality of full path laws implies equality of projected pair laws at times L,L+s and L,L+2s.
2. Send L to infinity. Finite irreducible clamped generators converge to their stationary laws; irreducibility of g_x also follows by projecting the connected microscopic graph, using positive stationary flux and reciprocity. In the limit the pair law of the microscopic equilibrium projection equals the stationary pair law of g_x. Reversibility of the microscopic equilibrium implies reversibility of its projected pair law, hence rho_x(z)g_x(z,z')=rho_x(z')g_x(z',z) by differentiation at s=0, where rho_x is the block mass of nu_x.
3. In L^2(nu_x), let Pi be conditional expectation onto block-constant functions. T(s)=Pi exp(s R_x) Pi restricted to its range. Equality of stationary pair laws gives T(s)=exp(s g_x) under the block identification. Therefore T(2s)-T(s)^2=B_s^*B_s=0, B_s=(I-Pi) exp(s R_x) Pi. For any s>0 the block subspace is invariant for exp(s R_x) and hence for R_x=s^{-1}log(exp(s R_x)) by finite self-adjoint spectral calculus. Strong lumpability follows: for every h in block z, the sum of rates into any other block z' equals g_x(z,z'). The entire microscopic joint generator is then strongly lumpable because input transitions are autonomous and the partition is fixed.

Sufficiency: if all g_x are reversible at their positive invariant rho_x, use direct states z and energies E_x(z)=-theta log rho_x(z). Detailed balance is exactly LDB with no auxiliary work. This is an equivalence for a specified Markov target, not a criterion for instantaneous inference or arbitrary non-Markov outputs. No separation of time scales is needed; the long-dwell event may be extremely rare. It is an exact-law argument, not a finite-data test without a mixing estimate.

## A3. Exact passive input modulation requirement

Define C_xy=osc_h(E_y(h)-E_x(h)), with osc=max-min. Block free energy F_x(z)=-theta log sum_{h in z}exp(-E_x(h)/theta) satisfies

    exp(-(F_y(z)-F_x(z))/theta)
      = sum_{h in z} nu_x(h|z) exp(-(E_y(h)-E_x(h))/theta).

So the block free energy change lies between the minimum and maximum microscopic changes in that block. By A2 the target clamped stationary distribution equals the Gibbs block mass. Thus osc_z(F_y-F_x)=theta osc_z log(rho_x/rho_y) <= C_xy. The direct passive realization in A2 attains equality for every input pair simultaneously, as well as the A1 minima. This applies to oscillation budgets, not absolute energy spans or per-edge peak work without a gauge specification. Input-induced changes in kinetic prefactors are allowed without further hardware cost in this ideal class.

## A4. Physical load preservation, and its exact boundary

Let R denote the context state r. Its own transition rates depend only on x,z,r. At fixed r, multiply microscopic cross-block device transition rates by a common positive factor M_x,r(z,z') for every edge between the same two blocks. Internal transitions can change arbitrarily without changing labels. Then strong lumpability from A2 implies exact loaded macro rates g_x(z,z') M_x,r(z,z'), together with the same context transitions and autonomous X. The whole observed process (X,Z,R) is identical to that of a direct realization for matched projected initial laws, including arbitrary microscopic initial preparation. The same holds for piecewise deterministic time-dependent rate protocols with these factors, when well-defined; only stationary resources are optimized here.

A physically consistent one-bath load adds energy V(x,z,r) and uses multipliers satisfying M(z,z')/M(z',z)=exp(-(V(x,z',r)-V(x,z,r))/theta); e.g. symmetric exponential splitting. The context transitions may be passive or use declared auxiliary work under LDB for its own energy plus V; the direct energies are F_x(z)+V(x,z,r)+context energy. Internal root transitions may be modified compatibly with LDB. Treat the combined root/context as the K8 device with input X. Under stationary operation, aggregation gives no larger total modeled mean work/activity and no larger maximum combined-device exit rate. The same root realization works for every load in this class; no free insulation assumption. This is not a claim that arbitrary physical coupling preserves behavior.

Counterexample: flat-energy reversible 4-state root, two blocks A={1,2}, B={3,4}. All cross-block edges have rate 1/2 in both directions and each intrablock pair rate 1. It is strongly lumpable at rate 1 each way. Modify just the symmetric barrier of edge 1<->3, doubling its rate to 1, with no change to energies. The process remains passive and uniform equilibrium, but A1 and A2 now exit to B at 3/2 and 1. Strong lumpability fails, and the reversible stationary projection is not Markov by A2's projection argument. Thus common energy perturbations alone do not identify admissible loading: how the load affects kinetic barriers matters.

## A5. Informative matched example

Let X be fair binary, flip rate 1 in each direction, and z=0,1,2. Fix conditional stationary laws p_0=(1/2,1/3,1/6), p_1=(1/6,1/3,1/2); U=p_x/2. The binary-target posterior means are (+1/2,0,-1/2), up to sign convention, so normalized quadratic capacity=1/6; optimal classification risk=1/3. For a passive target use g_x(i,j)=4 rho_x(j) for i!=j, rho_0=(7/12,1/3,1/12), rho_1=(1/12,1/3,7/12). Stationarity p_x g_x=p_x-p_{1-x}. The mean activity is 7/3, work/theta=log(7)/3, minimum coupling span/theta=2 log(7).

To create a driven target with exactly the same U, change only the x=0 conditional fluxes p_0(i)g_0(i,j): add J=1/12 on 0->1->2->0 and subtract J on each reverse edge. Divergence and sum of directed fluxes unchanged, all rates positive. The new clamped generator is

    [-5/3, 3/2, 1/6;
     25/12, -8/3, 7/12;
     17/6, 5/6, -11/3].

Cycle rate-product ratio=1071/125 !=1. The stationary law and activity 7/3 are exactly identical; no finite passive realization of the new entire Markov trajectory exists (A2). W*/theta approximately 0.856188203 versus passive 0.648636716; these decimals are floating-point evaluations of exact log expressions, not independent certificates. Direct rates give driven attainment. Clamped stationary law of modified generator is (669,406,95)/1170. At lag 1/4, half the TV distance of the stationary clamped pair law J to its transpose exceeds 0.0185, certified by rational uniformization in the script. Hence under an equilibrium-prepared clamped test every passive hidden candidate has pair-law TV error >0.0185. This is a test of a prescribed dynamics, not an argument that instantaneous estimation needs fuel.

## A6. Quantitative equilibrium certificate with no minimum-rate assumption

Fix a single reversible stationary root, clamped input, finite equilibrium mass nu>0, maximum exit rate K>0, m blocks. Work in L^2(nu). Let Q be the root generator, Pi the orthogonal block projection; T(t)=Pi exp(tQ)Pi restricted to range Pi; D(t)=T(2t)-T(t)^2=B_t^* B_t >=0. Let L=(I-Pi) Q Pi. All operator norms are induced by L^2(nu) (macro weights are equilibrium block masses). Then for every t>0,

    sqrt(||D(t)||)/t <= ||L|| <= exp(2Kt) sqrt(||D(t)||)/t.

Proof: Q self-adjoint with spectrum in [-2K,0] (Gershgorin and real spectrum). [Pi,exp(tQ)] = integral_0^t exp(sQ)[Pi,Q]exp((t-s)Q) ds up to ordering, so norm <=t||[Pi,Q]||. For A=exp(tQ), log A=integral_0^infty [(1/(1+s))I-(A+sI)^-1] ds. Commutator with Pi gives norm <=||[Pi,A]|| integral_0^infty (exp(-2Kt)+s)^-2 ds = exp(2Kt)||[Pi,A]||. For a self-adjoint operator the commutator norm equals that of its off-diagonal block; log A=tQ. D identity gives both inequalities. No spectral gap lower bound is needed.

Let E_eq be the equilibrium lift residual from the previous reduction note, sum over blocks c and b!=c of nu(c) E[phi(R_b,bar R_b)|c], R_b=sum_{j in b}Q_ij, bar R_b its conditional mean. For any nonnegative variable R of mean u>0 and variance v, E phi(R,u)=E R log(R/u)<=u log(E R^2/u^2)<=sqrt(v): use Jensen for the size-biased law with weights R/u, then log(1+a^2)<=a (derivative bound). Zero mean gives zero. By Cauchy-Schwarz over c, for each destination b the contribution is <=||L 1_b|| <=||L|| sqrt(nu(b)); the c=b term can be included in the variance bound using Q1_b (not a nonnegative exit there). Sum over b:

    E_eq <= sqrt(m)||L|| <= sqrt(m) exp(2Kt) sqrt(||D(t)||)/t.

Thus choosing t=1/(2K) gives E_eq<=2e K sqrt(m ||D(t)||). The exact equilibrium stationary projected-path KL to the stationary aggregated CTMC on [0,H] is <=H E_eq; TV <= min(1,sqrt(H E_eq/2)). The reduced model is passive, preserves stationary output mass, and has no greater mean activity or exit cap. Only two-time equilibrium statistics at lags t and 2t plus the microscopic rate cap enter the bound. No minimum positive transition rate, mixing time or hidden state count enters. If every positive aggregate exit rate >=g_min>0, phi(a,b)<=(a-b)^2/b gives E_eq<=||L||^2/g_min, since sum_b ||L 1_b||^2 <=||L||^2. Then the TV rate in D improves from fourth root to square root. Bounds can be loose; no sharpness claim. They concern a stationary clamped process, not arbitrary switching or loads without distribution control.

A limited extension to switching: if each actual stationary conditional microscopic distribution p(h|x) is dominated pointwise by M_x nu_x(h), then its lift residual using stationary conditional averages is <=sum_x pi_x M_x E_eq,x. Proof: the stationary mean rate minimizes the sum of phi, so use the clamped equilibrium aggregate rates as alternative, then dominate the nonnegative integrands. Same path KL/TV certificate applies to the stationary aggregate, but it need not itself be passive. Finding a uniform bound on M_x from physical constraints, and preserving passivity under approximate reduction, are open.

## A7. Robust obstruction with finite tolerance and mixing

For a nonreversible clamped target g_x, let a_x(s)=TV(J,J^T)/2 for its stationary lag-s pair law. Every equilibrium-prepared passive candidate is reversible, so pair-law error >=a_x(s) by triangle inequality. For a test using only the autonomous input, take the event X_0=x and no input jump for L+s. Its probability w=pi_x exp(-q_x(L+s)) is common. Let eta_H(L) and eta_G(L) bound worst-initial-law TV distances of the candidate microscopic clamped chain and target clamped chain to their respective equilibria at time L (target stationarity even if nonreversible). For any stationary full-path approximation with TV error epsilon on [0,L+s],

    epsilon >= w max(0,a_x(s)-eta_H(L)-eta_G(L)).

Proof: condition on common event (conditional TV <=epsilon/w), take pair at L,L+s, compare both to their equilibrium pair laws by Markov contraction. Candidate equilibrium projection is reversible. This is a robust obstruction if uniform mixing estimates are available, but deteriorates with slow hidden relaxation or rare long dwells. A positive uniform finite-horizon separation without mixing/preparation assumptions is NOT proved. Exact realizability does not imply a finite tolerance gap for unbounded hidden order.

## A8. Literature and evidence

Established antecedents, not claimed novel:
- Kemeny and Snell, Finite Markov Chains (1960; 1976 reprint), theorem 6.4.8 reversible weak-to-strong lumpability (discrete time), https://math.pku.edu.cn/teachers/yaoy/Fall2011/Kemeny-Snell1976.pdf (search excerpt).
- Ball and Yeo (1993), Lumpability and marginalisability for continuous-time Markov chains, J. Appl. Prob. 30, 518–528, https://doi.org/10.2307/3214762 (publisher abstract; full proof not read).
- Buchholz (1994), Exact and ordinary lumpability in finite Markov chains, https://www.cambridge.org/core/journals/journal-of-applied-probability/article/abs/exact-and-ordinary-lumpability-in-finite-markov-chains/2DC748F09D80BEEB03CCF18036E149D7 (abstract).
- Esposito (2012), Stochastic thermodynamics under coarse-graining, Phys. Rev. E 85, 041125, https://arxiv.org/abs/1112.5410, especially III.3 and IV (read relevant HTML sections on free energy and entropy balance; time-scale separation treatment differs from our exact lumpability). 
- Ehrich (2021), Tightest bound on hidden entropy production from partially observed dynamics, https://arxiv.org/abs/2105.08803 (abstract: Markov projection lower bound, more general hidden dynamics).
- Hartich and Godec (2023), Violation of local detailed balance upon lumping despite a clear timescale separation, https://doi.org/10.1103/PhysRevResearch.5.L032017 (abstract/intro; warns against inferring thermodynamic consistency from approximate Markov behavior).
- Formal error bounds for the state space reduction of Markov chains (2024), https://www.sciencedirect.com/science/article/pii/S0166531624000695 (abstract; compare full quantitative theorem).
- Manifestations of Projection-Induced Memory: General Theory and the Tilted Single File (2019), https://doi.org/10.3389/fphy.2019.00182 (search excerpt; CK tests and non-Markov dynamics).
- Markov-Type State Models to Describe Non-Markovian Dynamics (2025), https://doi.org/10.1021/acs.jctc.4c01630 (abstract/excerpts; compare equilibrium projection).
- Identification and quantification of irreversibility in stochastic systems (2026), https://pmc.ncbi.nlm.nih.gov/articles/PMC13067933/ (search excerpt).

A1 is a direct synthesis of existing results. A2-A4 (joint exact stationary law -> passive clamped strong lumpability -> simultaneous coupling minimum and explicitly admissible loaded preservation) and A6 (observable two-lag defect -> rate leakage -> rate-floor-free path KL bound) are the strongest directions to check for precise originality, not established novel. A5 rational balance/cycle/TV checks and A6 600 randomized floating checks passed locally. Random checks are not proofs. No hardware experiments, full primary-literature clearance or independent referee.

Next priority: finite accuracy, physically admissible loads and informative non-Markov interfaces. Seek matching necessary/sufficient approximation bounds under explicit rate, coupling, bandwidth, mixing and preparation budgets; determine when hidden memory can reduce those budgets rather than merely increase state count. In particular, investigate whether approximate Markov behavior can conceal a passive slow reservoir that imitates driven kinetics for ordinary input dwell times. This is the actual unresolved issue, not a claim to a finished universal theory.
