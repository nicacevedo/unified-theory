# Certified concurrent-hybrid separation and work-only reduction

**29 November 2026; base 71b2261.** Resolves the specific open comparison identified in the [local review](../05_Research_Journal/Review%20of%20multitask%20architecture%202026-11-29.md). Same frozen benchmark as [S1–S4](Simultaneous%20tasks%20and%20architectural%20optimality.md): two independent fair autonomous telegraphs, each flips at r/2; targets X1, X2, X1 X2; capacities C_i are normalized MMSE capacities at a stationary observation instant; w=W/(r theta), alpha=A/r, theta=k_B T. Full output and independent prepared label observed; no raw input or history at readout. Mean resources, finite reciprocal rates, counted signal and auxiliary work. Source/transducer construction, readout, gate preparation and reuse are not yet included in this ideal comparison.

**H** means exactly the S4 three direct bits, respectively coupled to X1, X2 and X1 X2, with independent transition noise, no other interaction or communication, arbitrary positive finite relaxation rates and alignments 0<=eta_i<1. Correlations induced by shared input history are included. Every finite visible prepared mixture of these branches is permitted, with the same input prior in each. The theorem does not cover arbitrary multi-state character sensors operating concurrently or arbitrary communicating architectures.

## 1. Exact static-channel upper bound (S6)

Normalize relaxation rates g1,g2,g3 by r and write k=(1,1,2). Set x_i=g_i/(g_i+k_i), q_i=eta_i x_i and u_i=eta_i q_i=eta_i² x_i. Define the rate-only pair moments h_12=x1*x2, h_13=x1*x3(1+2/(g1+g3+1)), h_23=x2*x3(1+2/(g2+g3+1)), and

    R=(g1 h_23+g2 h_13+g3 h_12)/(g1+g2+g3).

By the character recursion, q_ij=eta_i eta_j h_ij and q_123=eta1 eta2 eta3 R. Let B_i denote an auxiliary *static* independent noisy observation of the i-th target, with symmetric conditional fidelity sqrt(u_i) (conditional mean sqrt(u_i) times its target). This is a mathematical comparison channel, not a physically free observation. Its three capacities are

    S_i(u)=(u_i+u_j u_k-2u1 u2 u3)/(1-u1 u2 u3),

where j,k are the complementary indices. The actual hybrid capacities satisfy

    C_i(H) <= S_i(u),    w(H) >= F(u1)+F(u2)+2F(u3),
    F(s)=sqrt(s) atanh(sqrt(s)).

The work inequality follows directly from w=sum k_i q_i atanh(eta_i): u_i=eta_i q_i, eta_i>=sqrt(u_i), and atanh(t)/t increases on [0,1). The zero-alignment limit is continuous.

**Capacity proof (exact polynomial certificate).** For each i put a=x_i, b=x_j*x_k, h=h_jk, e=eta_i², f=eta_j² eta_k². Then the actual capacity and static bound respectively are

    C=(e a²+f h²-2ef a h R)/(1-ef R²),
    S=(e a+f b-2ef a b)/(1-ef a b).

The denominators are positive at finite rates and eta<1: R is an average of conditional character correlations of magnitude <=1, and e f<1. Thus S>=C iff the following polynomial in e,f is nonnegative:

    e(a-a²) + f(b-h²) + 2ef(a h R-a b)
    + e²f(a³b-a R²) + ef²(a b h²-b R²)
    + 2e²f²(a b R²-a² b h R).

For a completely reproducible algebraic proof, let g=g1, h0=g2, k=g3, d1=g+1,d2=h0+1,d3=k+2, f1=h0+k+1,f2=g+k+1,T=g+h0+k and M=d1 d2 d3 f1 f2 T. The four rate quantities a,b,h,R have denominator M. Their numerators are:

| i | a M | b M | h M |
| --- | --- | --- | --- |
| 1 | g d2 d3 f1 f2 T | h0 k d1 f1 f2 T | h0 k d1 (f1+2) f2 T |
| 2 | h0 d1 d3 f1 f2 T | g k d2 f1 f2 T | g k d2 (f2+2) f1 T |
| 3 | k d1 d2 f1 f2 T | g h0 d3 f1 f2 T | g h0 d3 f1 f2 T |

    R M=g h0 k [d1(f1+2) f2+d2(f2+2) f1+d3 f1 f2].

Multiply the displayed difference by M^5, positive for positive rates. Let P_ab(g,h0,k) be its monomial coefficients in e^a f^b. In the degree-(2,2) Bernstein basis on [0,1]^2 the coefficient polynomial for index (m,n) is

    B_mn = sum_{a<=m,b<=n} P_ab binom(m,a) binom(n,b) / [binom(2,a) binom(2,b)].

All monomial coefficients of all nine B_mn are nonnegative in g,h0,k for i=1 and i=3 (i=2 by symmetry). This is a finite exact expansion, checked in [certify_hybrid.py](../04_Experiments/certify_hybrid.py): 18 coefficient polynomials, 48,000 nonzero monomial coefficients, all nonnegative. The Bernstein basis functions are nonnegative for 0<=e,f<=1; the rate monomials are nonnegative for all nonnegative rates. This proves the inequality on the entire finite-rate domain without a grid, cutoff, floating-point tolerance or unbounded-rate extrapolation. At singular zero-rate/strong-alignment limits the statement about feasible finite-resource limits follows by taking limits of the uniform inequalities; we do not assign a unique stationary distribution at a zero-rate singularity. The script checks explicit coefficient signs rather than taking a symbolic inequality solver's verdict on trust.

**Exact H work-only frontier.** For any capacity demands d_i<1, the H infimum with unbounded activity, including visible mixtures, equals the following static variational problem:

    inf_mu E_mu [F(u1)+F(u2)+2F(u3)]  subject to E_mu S_i(u)>=d_i,
    0<=u_i<1.

Lower bound: the componentwise domination and work inequality apply branchwise. Converse: for each static atom choose eta_i=sqrt(u_i) and all g_i tending to infinity; the S4 moments tend to the independent static channel, with work converging to the displayed value. For capacity demands on the boundary, mix a small weight of a near-perfect finite-rate branch to create strict slack first; for d_i<1 such a branch exists, and the extra work tends to zero with that weight. A finite static optimum exists if feasible with finite work: extend cost by infinity at any u_i=1, take probability measures on the compact cube, using the fact that any finite-work bounded sequence has vanishing mass near such boundaries; S_i are bounded and continuous away from u1u2u3=1, and the limit has no mass there. For finite-value optimum, expectations of (S1,S2,S3,cost) are in the convex hull of their actual integrable values (supporting-hyperplane dimension reduction as in S1); Caratheodory then LP compression preserving three capacity moments gives at most four atoms. Finite-rate exact attainment is not claimed; this is the work-only infimum. The static reduction is a componentwise capacity comparison, not Blackwell dominance or a trajectory/resource equivalence. In particular it says finite-rate memory correlations cannot improve this work-only family relative to the optimal static channels, even though they matter for finite activity and actual observation laws.

## 2. Uniform work certificate including every mixture (S7)

On the entire static domain,

    F(u1)+F(u2)+2F(u3) + 1/25
          >= (13/20)(S1+S2) + (23/10) S3.

Here S3 denotes the third capacity S_3, not theorem S3. To prove this use F(s)>=P8(s)=sum_{j=1}^8 s^j/(2j-1), valid for 0<=s<1 by the positive series for atanh. Multiply by the positive denominator 1-xyz (x=u1,y=u2,z=u3) and verify the polynomial

    (P8(x)+P8(y)+2P8(z)+1/25)(1-xyz)
       -(13/20)(x+y+yz+xz-4xyz) -(23/10)(z+xy-2xyz)

is nonnegative on [0,1]^3. The degree in each variable is at most 9. The exact power-to-Bernstein transform uses b_i=sum_{j<=i} a_j binom(i,j)/binom(9,j) in each coordinate. Subdivide at dyadic midpoints by de Casteljau, cycling x,y,z. The leaves, where 0 denotes the left half and 1 the right half, are

    000, 001, 01, 10, 11000, 11001, 1101, 111.

They partition the entire cube; every Bernstein coefficient at every leaf is nonnegative by integer arithmetic. The verifier explicitly constructs and checks every coefficient, with no floating-point arithmetic or optimizer in the certificate. It uses a common positive denominator and positive integer rescaling after each midpoint split. The polynomial at the singular cube corner is zero; division is only used for finite-work u_i<1. Combining with S6 proves

    w(H) >= (13/20)(C1+C2)+(23/10)C12-1/25.

Average this linear inequality over any visible prepared mixture. At d=(1/4,1/4,1/4),

    w_H >= 43/50 = 0.86,

**even without an activity cap**. Thus it includes the proposed benchmark alpha<=20 and all allowed finite-resource singular limits. The earlier integrated witness has w_J=0.5 ln 5+atanh(1/40)=0.8297241665..., strictly less than 0.86 (the earlier rational enclosure is <0.837516). This is a proof of strict feasibility separation for the entire stated three-bit H mixture class, not an exact global J or H optimum, and not a universal separation over distributed networks. The same lower bound covers the earlier P portfolios, because their work-only atoms are the static special cases with one or two of the u_i zero. It therefore also covers mixtures of H and P. The proven ideal work difference from this feasible witness is at least 0.03027583349...; additional comparable interface costs can reverse the ranking.

**Certified finite-resource hybrid upper witness.** A simple mixture uses weight 0.19 on a local branch with g=(65,115,0.01), eta=(0.802,0.846,0), weight 0.19 on its exchanged local branch, weight 0.61 on parity-only g=(0.01,0.01,30), eta=(0,0,0.4), and weight 0.01 on idle g=(0.01,0.01,0.01), eta=0. All rates positive, inactive bits are independent noise; their small switching activity is counted. Label visible, input-independent. Exact rational capacity and activity calculations give C1=C2≈0.25218508, C12≈0.25254114, alpha≈18.65885686, and an atanh series upper enclosure gives w<0.922 (actual expression ≈0.92104249). All demands have strict slack. Hence for alpha=20 the H optimum is bracketed by

    0.86 <= inf w_H < 0.922.

The earlier single-hybrid candidate at ≈1.043935 should not be used as the mixture optimum. The analytic lower certificate is deliberately conservative; no exact hybrid optimum or optimizing architecture claimed. Optimizer exploration used only to guide the proof and candidate construction. This suffices to settle the targeted comparison; do not pursue a more precise hybrid optimum unless it supports a new explanatory question.

## 3. Why the result matters and what it does not say

The new theorem separates integrated information storage from any declared portfolio or simultaneous direct-character-bit hybrid. The cause is not simply greater activity, energy, or number of bits; it is the restriction that each physical bit tracks a prescribed character independently, whereas an integrated memory jointly organizes its transition probabilities. The shared input history has been treated exactly; the work-only comparison turns its correlations into a static channel bound. The [explicit source and interaction models](Explicit%20interaction%20and%20source%20accounting.md) explain how a communicating implementation can reproduce the integrated witness if it can exchange local mismatch information at zero delay and zero extra cost. That is an important boundary: no claim that a geographically centralized, non-modular, or particular physical substrate is necessary.

The proof depends on the S4 direct-bit relaxation law, not just passivity or graph size. It does not settle arbitrary concurrent multi-state specialists or communication with delay/noise and costs. The general task/mechanism question should now be tested under physically realizable coupling and communication constraints, not by endlessly refining this six-parameter benchmark.

## 4. Reproduction and evidence

Run python 04_Experiments/certify_hybrid.py (Python 3.10+, SymPy, NumPy; only exact polynomial/rational/integer arithmetic enters the assertions). The deterministic exact proof checks passed: 18 nonnegative Bernstein polynomials (48,000 monomials); all eight dyadic cubes nonnegative; finite mixture inequalities; exact source and common-refresh generator checks. The source/readout note includes a rational resolvent calculation. The proof and implementation require a separate referee; this is the author's new proof, not an independent review of it. The general prior art on modularity, distributed sensing, and Markov thermodynamics remains relevant; no originality claim for this specific inequality has been established.


**Review revision (29 November 2026).** All results above were checked and are correct ([review](../05_Research_Journal/Review%20of%20hybrid%20certificate%20and%20physical%20models%202026-11-29.md)). The 0.86 constant is not sharp: the same method with multipliers from the exact portfolio optimum proves w_H>=0.8762675, and a portfolio construction gives a work-only value below 0.8764. The H work-only frontier at this benchmark therefore coincides with P's to within 1.1e-4. A simpler P mixture gives w<0.907 at alpha<=20, improving the 0.922 mixture. The separation from S3 is thus the J-versus-P separation with an essentially exact constant. It is caused by the non-product joint posterior (parity–parity coupling), not by concurrency or transition topology.

**Further correction and scope (S11–S15):** H/P work-only near-equivalence is a certified interval, not an exact equality proof. The [kinetic realizability note](Energetic%20and%20kinetic%20realizability.md) proves the identical S3 generator can use additive stable-state energies and that positive leakage preserves a strict separation (w<0.865 at alpha<20). The advantage at direct observation is not caused by necessary four-body energy coupling, and S8b topology is a separate result. The [matched readout note](Matched%20readout%20and%20architectural%20reversal.md) proves a different ordering of the restricted J0 and P0 families with one common readout; S7' remains valid only at the direct-state interface.
