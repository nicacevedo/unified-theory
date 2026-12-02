# Conversation A — Foundations: exact stationary reduction and contextual substitution

2 December 2026. Baseline main: 6c4780dc476808483fae6284a7a16b1e62832378. Author derivations; no independent referee or novelty clearance. This note is on a separate Conversation A branch to avoid interfering with manuscript work.

## Role and shared question
Conversation A investigates the general principles of physical computational suitability: representation, realization, equivalence, composition, resource constraints, task-dependent architecture and substrate independence. Conversation B develops, verifies and communicates concrete contributions. Both use the same evidence record. The immediate question is when a physical mechanism can be replaced by a simpler one while preserving task behavior and resource guarantees in a declared class of contexts. A universal theory is a hypothesis, not an established outcome.

## 1. Correction to Constructive resource-preserving reduction, section 3

For a stationary finite CTMC I_t of generator Q and positive stationary mass p on retained support, let C_t=f(I_t) be the projected process. Denote macro masses pi_c and micro exit rates r_ib=sum_{j:f(j)=b} Q_ij for b != f(i). Set bar q_cb=E[r_ib | C_t=c], as in the earlier note. Fix H>0. P denotes the exact projected path law on [0,H], M_g a homogeneous macro CTMC with generator g and initial law pi. M_bar uses bar q. For g positive on all edges with bar q>0, the exact identity is

    KL(P || M_g) = KL(P || M_bar) + H sum_c pi_c sum_{b!=c} phi(bar q_cb,g_cb),
    phi(a,b)=a log(a/b)-a+b.

Use phi(0,b)=b, phi(0,0)=0, phi(a,0)=infinity for a>0. For a different initial law nu add KL(pi||nu), provided support permits. Thus bar q uniquely minimizes exact finite-horizon projected-path KL over all homogeneous macro CTMC generators on the fixed positive-mass macro alphabet, not only the earlier lift-based bound. The earlier statement "It need not minimize the exact projected path KL" is incorrect under these stationary, forward-KL assumptions. This does not extend to reverse KL, arbitrary nonstationary preparation, a changed projection, constrained generator families, or arbitrary non-Markov replacements.

Proof: the projected path law is absolutely continuous relative to M_bar, since all possible macro jumps have positive bar q and a finite chain is nonexplosive; ordered jump-time densities follow by integrating out hidden paths. Finiteness of KL follows also from the earlier lift bound. The log density ratio of the two Markov path models is the sum over observed jumps c->b of log(bar q_cb/g_cb), plus the integral of exit rate differences sum_{b!=c}(g_cb-bar q_cb). Stationarity gives expected time in c equal to H pi_c, and expected c->b jumps equal to H pi_c bar q_cb. Take expectations under P and use the chain of log density ratios. Nonnegativity and strict equality of phi give uniqueness, including zero-rate edges. If g forbids an edge of positive stationary flux, P assigns positive mass to a jump event excluded by M_g and KL is infinite.

## 2. The actual observable memory cost

Let F^C_{t-} denote the history of C from time zero up to just before t (including C_0). Define the predictable exit intensity a_tb=E[r_{I_{t-},b}|F^C_{t-}] for b!=C_{t-}. On the other b set the intensity to zero; sum only over exits. The standard conditional-intensity likelihood formula for a finite marked jump process yields

    D_H = KL(P || M_bar)
        = integral_0^H E sum_{b!=C_{t-}} phi(a_tb,bar q_{C_{t-},b}) dt.

The likelihood is a product of conditional jump intensities times the exponential of minus integrated total intensity; taking the expected log ratio uses the compensator of each marked jump count. Both models start at pi; no initial term. Positive microscopic support, finite rates, and the macro support condition above justify the expression.

For the earlier lift residual E_lift = sum_i p_i sum_{b!=f(i)} phi(r_ib,bar q_{f(i),b}), conditioning gives the exact identity

    H E_lift - D_H = integral_0^H E sum_{b!=C_{t-}} phi(r_{I_{t-},b},a_tb) dt >= 0.

Indeed conditional expectation cancels the cross term (r-a)log(a/bar q); on a=0 the hidden r is zero almost surely. The lift penalty includes microscopic variation not necessarily inferable from observable history. D_H measures the portion that is relevant to full macro path replacement. It is a statistical discrepancy, not entropy production or an energy cost.

D_H=0 iff these path laws agree on [0,H]; for all H iff stationary projection is itself a homogeneous Markov process with generator bar q. This is weaker than strong lumpability, which requires the exit rates to agree for every microscopic preparation. For any bounded loss in [0,1] on the macro path, the risk discrepancy is at most min(1,sqrt(D_H/2)). For the earlier autonomous, stationary root and common feedforward positive thermal refresh contexts, condition on independent clock histories and replace H E_lift by D_H inside the corresponding averaged Pinsker bound; Jensen gives min(1,sqrt(E_clock D_H/2)). The same TV contraction applies to the bounded row-KL and inner-product reader costs with the existing prefactors. This preserves the physical construction and mean upstream resource contraction in the earlier note. It does not cover feedback, hidden-state interventions, loading without insulation, unbounded resource transfers or arbitrary preparation. The exact D_H requires filtering, so the old residual remains useful as an inexpensive certificate.

## 3. Four-state physical witness: exact replacement despite positive lift penalty

Use a root with no informative external input (or an independent autonomous input), states A1,A2,B1,B2; rates in inverse time units:

    Q = [ -4,  1, 3/2,3/2;
           2, -3, 1/2,1/2;
         3/2,3/2, -4,  1;
         1/2,1/2,  2, -3 ].

All off-diagonal rates are positive; columns and rows sum to zero, hence p uniform. The partition is A={A1,A2}, B={B1,B2}. The rate of leaving a block is 3 or 1 depending on hidden index; bar q_AB=bar q_BA=2. Conditional uniformity within a block is preserved under observed survival: the uniform row times either killed within-block generator equals -2 times itself. A cross-block jump from the uniform row lands uniformly since the cross-block column sums are both 2. By induction over observed jumps and survival intervals, the stationary conditional hidden distribution is always uniform. Thus the macro path is exactly the symmetric two-state CTMC of rate 2, D_H=0 for all H. E_lift= (3 log(3/2)+log(1/2))/2 > 0 (about 0.261624 in inverse time units).

The original can be implemented in the ideal driven-allowed one-bath class with flat energy and auxiliary antisymmetric work theta log(q_ij/q_ji), theta=k_B T. At uniform stationary mass its mean work divided by theta is sum_{i<j}(p_i q_ij-p_j q_ji)log(q_ij/q_ji)=(log 2+log 3)/2. The two-state replacement is a flat-energy passive bit with zero root work. Original mean jumps per unit time = (4+3+4+3)/4 = 3.5; replacement =2. State count goes from four to two. Every common bounded task of the stationary macro path and independent input, and every modeled downstream cost in the existing feedforward refresh class, is identical; root costs strictly decrease. This witness does not establish informative sensing, hardware-size dominance, or advantage of driving. If prepared specifically in A1 rather than stationary conditional uniformity, the immediate exit hazard is 3 instead of 2; exact stationary replacement does not imply preparation-robust replacement.

## 4. A sharper equilibrium diagnostic (standard projection argument)

For a reversible finite stationary Q, let Pi be the orthogonal projection in L^2(p) onto functions constant on the blocks. With K=Pi Q Pi restricted to that subspace, the compressed observed semigroup is T(t)=Pi exp(tQ) Pi. For any t>0,

    T(2t)-T(t)^2 = B_t^* B_t, B_t=(I-Pi) exp(tQ) Pi.

This follows from self-adjointness of exp(tQ). Thus exact Chapman-Kolmogorov consistency at even one positive lag pair t,2t implies B_t=0. In finite dimension exp(tQ) has strictly positive spectrum and Q=t^{-1} log(exp(tQ)); its invariant block subspace is then invariant for Q (polynomial interpolation on the distinct eigenvalues). This is strong lumpability. Conversely invariance gives consistency at all t. The second-order defect at zero is Pi Q(I-Pi)Q Pi, also positive semidefinite. In equilibrium two-time tests can diagnose exact strong lumpability; in nonreversible stationary systems cancellations are possible (section 3). No quantitative bound on state count or arbitrary near-equilibrium dynamics follows from this identity alone. The reversibility/weak-to-strong principle is established prior art.

## 5. Scientific status and literature leads

Known ingredients: stationary flux aggregation, conditional-intensity likelihood, KL projection, weak lumpability/intertwining, self-adjoint projection. This is a correction and synthesis of our own physical reduction framework, not a claim to invent those mathematical principles. Closest references identified in this pass, checked at abstract/search-excerpt level, not comprehensively read:
- Kemeny and Snell, Finite Markov Chains, 1976 reprint, theorem 6.4.8 (reversible weak lumpability implies lumpability in the discrete-time regular case): https://math.pku.edu.cn/teachers/yaoy/Fall2011/Kemeny-Snell1976.pdf
- Rogers and Pitman, Markov Functions, Ann. Probab. 9 (1981), 573–582: https://projecteuclid.org/euclid.aop/1176994363
- Geiger et al., Optimal Kullback-Leibler Aggregation via Information Bottleneck (discrete-time direct antecedent): https://arxiv.org/abs/1304.6603
- Rasmussen, Lecture Notes: Temporal Point Processes and the Conditional Intensity Function (2018), likelihood: https://arxiv.org/abs/1806.00221
- Hilder and Sharma, Quantitative Coarse-Graining of Markov Chains, SIAM J. Math. Anal. 56 (2024), 913–954: https://doi.org/10.1137/22M1473996
- Path-space variational inference for non-equilibrium coarse-grained systems: https://arxiv.org/abs/1508.00289
- Recent lead, not evaluated: Hilder, van Meurs, Sharma, Non-equilibrium functional inequalities for finite Markov chains: https://arxiv.org/abs/2602.17579

The actual next foundational problem is constrained realization: determine the least physical resources required to approximate a specified *informative* task/interface law under bounded coupling, rates, observation bandwidth and preparation assumptions. Seek physically achievable upper bounds and matching necessity results, not a new name for standard sufficiency. Before a novelty claim, read the closest primary results in full and compare the exact optimization problem. This note has been checked algebraically by its author, not independently refereed. No experimental validation is claimed.
