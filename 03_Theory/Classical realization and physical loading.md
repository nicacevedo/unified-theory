# Classical realization and physical loading: two bridges to the foundation papers

**30 November 2026.** Baseline 0237898. These are author derivations based on old literature (through 2019), not externally reviewed or novelty-cleared. The resource boundary is the same ideal stationary one-bath Markov model as the other notes. In particular, abstract state count is not hardware volume, incremental work is not preparation or lifecycle cost, and compensated readouts are not free noninvasive measurements.

## A. Physical loading versus insulation (Paper I and interface boundary)

The old literature already identifies the price of preserving modular dynamics: Del Vecchio, Ninfa and Sontag, [Modular cell biology: retroactivity and insulation](https://pmc.ncbi.nlm.nih.gov/articles/PMC2267736/) (2008); Barton and Sontag, [The energy costs of insulators in biochemical networks](https://doi.org/10.1016/j.bpj.2013.01.056) (2013). Willems (1972) and Oster, Perelson, Katchalsky (1971/1973) provide general dissipative and network-thermodynamic antecedents. These are direct conceptual prior art, not evidence of novelty.

### A1. Exact loaded model and comparison class

Let fair X flip at r/2, and Z,R be two thermal binary degrees of freedom. Use dimensionless couplings j,k>0, physical energy E=-theta(j X Z+k Z R), theta=k_B T, and set eta=tanh j, beta=tanh k. In the **loaded passive class** the Z flip rate is gamma/2 [1-Z tanh(j X+k R)], and R flips at lambda/2 [1-beta ZR]. There is no auxiliary work on these two edges. Maintain X autonomy as in K8, counting its induced energy work but excluding intrinsic source maintenance. These are positive finite heat-bath rates and satisfy local detailed balance.

Put q=gamma/(gamma+r), s=lambda/(lambda+r), and
    u=eta(1-beta^2)/(1-eta^2 beta^2),
    v=beta(1-eta^2)/(1-eta^2 beta^2).
Then tanh(j X+k R)=u X+v R, by the addition law. Global sign reversal leaves the unique stationary law invariant. If a=E[XZ], b=E[XR], c=E[ZR], the closed generator equations give
    a=q(u+v b), b=s beta a,
    c=(gamma(u b+v)+lambda beta)/(gamma+lambda).
Hence a=q u/(1-q v s beta), b=s beta a. The complete stationary mass is (1+a xz+b xR+c zR)/8. R's final normalized MMSE capacity for X is b^2; binary classification risk is (1-b)/2. The work and total physical device activity are
    W_load/theta=r a atanh(eta),
    A_load=gamma(1-u a-v c)/2+lambda(1-beta c)/2.
Source flips occur at r/2 and each changes the input coupling energy by 2 theta j XZ.

The **insulated** comparison uses the same r,gamma,lambda,beta, but Z flip rate gamma/2 [1-eta_c XZ] independent of R; its energy is -theta[atanh(eta_c)XZ+k ZR]. Preserve these rates by resolved auxiliary work equal to the change of the ZR energy on Z jumps, as in S16. Choose eta_c=a/q=u+v b; this matches both a and b exactly, with eta_c<eta, since eta_c/eta=(1-beta^2)/(1-beta^2[eta^2+q s(1-eta^2)])<1. Its correlation c_c=(gamma eta_c b+lambda beta)/(gamma+lambda). The extra compensation work equals lambda theta k(beta-c_c), by the stationary balance of the ZR energy. Thus
    W_ins/theta=r a atanh(eta_c)+lambda atanh(beta)(beta-c_c),
    A_ins=gamma(1-eta_c a)/2+lambda(1-beta c_c)/2.

### A2. Strict activity dominance but no universal work dominance

At the matched one-time posterior and readout rate, c-c_c=gamma v(1-b^2)/(gamma+lambda)>0. Also c>ab: c_c is a convex combination of eta_c b and beta, both strictly above ab (q<1 and b=s beta a). Consequently
    A_ins-A_load=gamma v(c-ab)/2+lambda beta(c-c_c)/2>0.
The loaded passive design uses strictly less mean activity at fixed rates and task representation. It generally changes temporal behavior and does not preserve all downstream interface tests. Its input coupling is stronger; a common upper coupling budget must allow both choices.

There is no universal work ranking. For r=1,gamma=3,eta=4/5,beta=3/5, at lambda=2 the loaded model has a=480/881,b=192/881, eta_c=640/881, c=10911/22025,c_c=6500166/19404025. Both have final capacity ~0.0474953. Loaded work ~0.598563, insulated ~0.869263; activities ~1.450504 vs 1.705314. Exact log enclosures certify (W_ins-W_load)/theta>0.27.

At lambda=1/10 the same eta,beta,gamma give a=10560/20921,b=576/20921, eta_c=14080/20921. Loaded work ~0.554531, insulated ~0.450997, activities ~0.907074 vs 1.039324. Exact log enclosures certify (W_ins-W_load)/theta<-0.10. Both comparisons match task statistics within the indicated lambda; the target capacity differs between the two rates. They are feasible designs, not global optima of unrestricted passive or driven classes. By continuity at fixed eta,beta,gamma,r at least one sign crossover occurs between the two rates. The slow-readout limit also gives a strict work advantage to insulation in this fixed-parameter comparison: eta_c tends u<eta, and its compensation work tends zero. No claim of unique crossover.

This supplies a concrete reason to distinguish a physical coupling port, its load, and an explicitly insulated interface. Composition theorems for compensated modules remain correct; they cannot be assumed to rank the optimum of an uninsulated physical system. The two architectures trade input coupling strength, activity, work and response. The result does not establish that active insulation always wastes energy or that reciprocal coupling always helps. Physical implementation of a real buffer/compensation device remains outside the ideal boundary.

## B. Necessary and sufficient state complexity for scalar readout resource approximation (Paper II)

The mathematical antecedents are classical: Kalman (1963), Ho–Kalman (1966), Mayo–Antoulas, [A framework for the solution of the generalized realization problem](https://doi.org/10.1016/j.laa.2007.03.008) (2007), and Eckart–Young (1936). The Loewner matrix rank condition and low-rank approximation are not new. The candidate contribution here is their quantitative physical resource interpretation and matching-order constructive finite-state bound in a restricted class.

### B1. Operational problem

Take a stationary finite **passive reversible** Markov root with no nontrivial input (or a constant input), a fair binary observable z in {-1,+1}, and positive stationary mass. It has zero modeled net work. Define C(t)=E[Z_0 Z_t], P(lambda)=integral_0^infty lambda exp(-lambda t) C(t)dt. The compensated binary symmetric thermal reader, fixed beta in (0,1), has incremental work W_R/theta=lambda beta atanh(beta)(1-P(lambda)), and activity A_R=lambda(1-beta^2 P(lambda))/2 (S16). Thus normalized incremental work per refresh, divided by theta beta atanh(beta), identifies 1-P(lambda). Compare absolute error in this **dimensionless normalized probe work**, uniformly over lambda>0. This is not uniform absolute work-rate tolerance; slow readers' raw work rates are small. The one-time fair label is also preserved. We seek a smaller physical root, not a numerical approximation of the output transfer alone.

### B2. Constructive upper bound

For an irreducible reversible root, self-adjointness of Q in L^2(p) gives a spectral probability measure mu on positive relaxation rates alpha such that
    C(t)=integral exp(-alpha t) dmu(alpha),
    P(lambda)=integral lambda/(lambda+alpha) dmu(alpha).
Weights are squared coefficients of the fair sign in orthonormal eigenmodes and sum to one. Also integral alpha dmu=-C'(0)=2 A_visible<=2 A_root. The equality follows by writing the Dirichlet form of the sign; a change of binary output has squared difference four. This is standard reversible spectral theory.

Partition the probability quantile variable in m equal intervals. Replace the relaxation rate in each interval by the smallest rate in that interval, with weight 1/m (combine duplicates). For every bounded decreasing function f in [0,1], the approximate expectation is no smaller, and its excess is at most 1/m: bound each interval by its endpoint oscillation times 1/m and sum the telescoping oscillations. The mean relaxation rate does not increase. Consequently C' and P' (prime here denotes the reduced functions, not derivatives) satisfy uniformly
    0<=C'(t)-C(t)<=1/m, 0<=P'(lambda)-P(lambda)<=1/m.

Realize this new spectral distribution as a prepared mixture of m independent fair thermal bits, one branch with probability 1/m and flip rate alpha'_j/2 in that branch. The branch is hidden from the reader. This has at most 2m physical states, reciprocal transitions, zero work and A'_root=mean(alpha')/2<=A_root. If the microscopic original exit-rate cap is K, all relaxation rates <=2K by the spectral bound for a reversible finite rate matrix, so the new exit cap is <=K. Prepared stationary mixtures are allowed; no free preparation or branch-selection implementation is claimed. An irreducible approximation is possible with arbitrarily small activity and spectral error slack: add a small rate rho of full-state resampling from the stationary branch/sign distribution and reduce the within-branch sign-flip rates by rho/2. The observable mode decay rates remain alpha'_j when rho<min alpha'_j, but activity has a small positive overhead. If strict activity matching is required, slow all modes slightly first and allow corresponding error slack. The exact upper bound here is for the prepared class. Irreducible target is sufficient for the lower bound.

Taking m=ceil(1/epsilon) gives at most 2ceil(1/epsilon) physical states with no greater root mean resources, normalized incremental work error <=epsilon for every symmetric probe and activity-rate error <=lambda beta^2 epsilon/2. Both additional costs in fact decrease under the lower-rate quantization. The full two-time joint law of a stationary fair binary sign is determined by C(t), so its uniform TV error <=epsilon/2, and S18 gives corresponding common serial cascade guarantees. This is a scalar spectral resource-compression result, not a theorem for arbitrary nonreversible roots or arbitrary temporal tasks.

### B3. Loewner lower bound for every stationary finite Markov replacement

Use n distinct positive probe pairs mu_i,nu_j (no coincident rates). Form the scaled divided difference
    L_ij=sqrt(mu_i nu_j)[P(nu_j)-P(mu_i)]/(nu_j-mu_i).
For ANY stationary N-state CTMC with binary sign z and generator Q, write P(lambda)=lambda z^T diag(p)(lambda I-Q)^(-1)z. The resolvent identity factors L as a product through -Q:
    L_ij=sqrt(mu_i nu_j) z^T diag(p)(mu_i I-Q)^(-1)(-Q)(nu_j I-Q)^(-1)z.
Its rank is <=rank Q<=N-1. This needs neither reversibility, irreducibility nor a fair alternative; all candidates are stationary finite Markov roots. Thus a full-rank n-by-n L forces at least n+1 states for exact agreement. If probe discrepancies are <=epsilon in P, then
    |Delta L_ij|<=2 epsilon sqrt(mu_i nu_j)/|nu_j-mu_i|.
The spectral norm is bounded by the square root of the maximum row and column absolute sums' product. In particular any rank-deficient L' must differ from L by at least sigma_min(L) in spectral norm (test a unit null vector of L'). This turns finite accuracy of physical work probes into a necessary state count, independent of any optimization algorithm.

### B4. Robust explicit family and matching scaling

Choose n modes alpha_i=256^(i-(n-1)), i=0,...,n-1, equal weights; mu_i=alpha_i, nu_i=2 alpha_i. A reversible irreducible physical root with 2n states (mode j, sign z) realizes this exactly: at rate rho=alpha_0/2 redraw the entire state uniformly, and flip the sign within the current mode at rate (alpha_j-rho)/2. Count only state-changing redraws. All rates are reciprocal with uniform stationary mass and flat energy. Each mode-sign observable 1{mode=j}z has decay alpha_j, and the sign is their sum. The total microscopic exit rate is <=(1+rho)/2<=1; base work zero and activity <=1. There is no expensive unbounded-rate root hidden in this construction.

The target L factors as L=(1/n) A B^T, with A_ij=sqrt(mu_i alpha_j)/(mu_i+alpha_j), B_ij=sqrt(nu_i alpha_j)/(nu_i+alpha_j). Their diagonals are 1/2 and sqrt(2)/3. The off-diagonal row and column sums are bounded respectively by 2/15 and 2sqrt(2)/15 by the geometric series in 16^(-|i-j|). Thus sigma_min(A)>1/3 and sigma_min(B)>1/4 (use triangle inequality for operator norm and the row/column-sum bound), giving sigma_min(L)>1/(12n). The matrix sqrt(mu_i nu_j)/|nu_j-mu_i| has diagonal sqrt(2) and off-diagonal entries <=2sqrt(2)16^(-|i-j|); every row and column sum is <=sqrt(2)+4sqrt(2)/15<2. Hence ||Delta L||_2<=4 epsilon. If N<=n, L' has a null vector and necessarily
    epsilon > 1/(48n)
(with a non-strict lower bound also sufficient for the conclusion).

For each small positive epsilon choose n=floor(1/(96 epsilon))>=1. The explicit family cannot be approximated to normalized work error epsilon on just these 2n rates by any stationary N<=n-state Markov root. Together with B2, worst-case physical state count for the specified scalar readout-resource approximation is Theta(1/epsilon) (prepared upper class, even irreducible reversible lower targets, unrestricted stationary Markov competitors). Constants are deliberately coarse. Reader rates are <=2, but the slowest is exponentially small in n, and the normalized cost metric prices each probe per refresh; no fixed minimum reader rate, fixed deadline, uniform absolute power-error, or fixed-width bandwidth lower bound follows. With finite available rate range the family only fits n up to its logarithmic width; better upper/lower scaling in that regime is open. No task-accuracy separation for an informative input is claimed here. It is a necessity result for resource-preserving contextual equivalence.

## Verification and priority

Run node 04_Experiments/check_historical_bridges.js. Exact rational stationary balances, activities and compensation balance for both loaded/insulated witnesses, rational 40-term atanh enclosures of the work ordering, 204 exact unscaled Loewner identities and geometric norm inequalities, 100 randomized spectral quantile checks (16,000 floating-point comparisons). The proofs establish the general results; the tests do not substitute for independent review. These results do not need a universal new terminology. They address the original simplicity/necessity/physical mechanism question in declared, reproducible settings. The next steps are independent review, comparison with closest pre-2019 and recent literature, and physically justified rate/energy/port constraints rather than arbitrary benchmark overheads.

## C. Fixed bandwidth: logarithmic worst-case state complexity

### C1. Positive moment matching upper bound

For the reversible fair binary root of B, suppose the microscopic exit cap is K>0, so its spectral probability distribution mu has support in (0,2K]. Fix lambda_min>0. Match moments of degrees 0,...,d, d>=1, by a positive measure on at most d+1 original spectral nodes using Carathéodory in R^d. Equivalently, eliminate linear dependences among the moment vectors (1,alpha,...,alpha^d) until at most d+1 nonzero weights remain, always preserving nonnegative weights. In particular the mean relaxation rate is unchanged.

For f_lambda(alpha)=lambda/(lambda+alpha), expand about alpha=K. The degree-d geometric polynomial has uniform remainder <=q^(d+1), q=K/(lambda_min+K)<1, since the expansion ratio is -(alpha-K)/(lambda+K) and the prefactor lambda/(lambda+K) cancels the geometric tail denominator. Moment matching therefore gives sup_(lambda>=lambda_min)|P_hat-P|<=2q^(d+1). Realize the measure by the prepared mixture of at most d+1 thermal bits in B2, with no greater root mean work/activity or exit cap. Thus O(log(1/epsilon)) physical states suffice. On any fixed finite probe interval, normalized error and absolute incremental work-rate/theta error at fixed beta in (0,1) are equivalent up to constant factors. The activity-rate error is bounded by lambda_max beta^2 epsilon/2. This is not a uniform-in-time full pair-law guarantee. Classical positive cubature and Gaussian quadrature are the established mathematical antecedents.

### C2. Matching lower order on fixed interval [3,6]

For n>=2 choose alpha_j=1+j/(n-1), mu_i=3+i/(n-1), nu_i=5+i/(n-1), i,j=0,...,n-1. Equal mode weights. Construct the target as in B4 with full-state uniform resampling rho=1/2 and within-mode sign flip (alpha_j-rho)/2. This gives an irreducible reversible 2n-state root with exit cap and mean activity <=5/4, zero modeled work, and exact spectral law.

Again L=(1/n)AB^T, A_ij=sqrt(mu_i alpha_j)/(mu_i+alpha_j), B analogous with nu. For C_ij=1/(x_i+alpha_j), the absolute Cauchy inverse formula is
|(C^-1)_ji|=prod_k(x_i+alpha_k)prod_k(x_k+alpha_j)/[(x_i+alpha_j)prod_(k!=i)|x_i-x_k|prod_(k!=j)|alpha_j-alpha_k|].
Numerator factors <=8. For either equispaced unit grid with m=n-1, each difference product is i!(m-i)!/m^m >= m!/(2^m m^m) >= (1/(2e))^m >6^(-m), from the binomial bound and the integral bound on log(m!). Hence absolute inverse entries <=48^(2n). The diagonal scaling factors sqrt(x_i),sqrt(alpha_j) are >=1, so ||A^-1||_2,||B^-1||_2<=n48^(2n), giving sigma_min(L)>=1/[n^3 48^(4n)].

For any stationary Markov replacement with N<=n, rank L_hat<=n-1 by B3, even if nonreversible. Therefore ||L_hat-L||_2>=sigma_min(L). Uniform error epsilon at the 2n probe points gives each divided-difference entry error <=2epsilon sqrt(4*6)/1<10epsilon, and operator norm <=10n epsilon. Necessarily epsilon>=1/[10n^4 48^(4n)]>=c^(-n), c=160*48^4 (use n<=2^n). For sufficiently small epsilon choose n=floor(log(1/epsilon)/(2 log c))>=2; then no N<=n competitor can attain epsilon.

Combined with C1, this proves Theta(log(1/epsilon)) worst-case physical state complexity at fixed root exit cap 5/4 and fixed reader band [3,6], for normalized or absolute incremental work-rate error and for preserving both work and activity. Upper class permits prepared mixtures; lower targets are irreducible and competitors arbitrary stationary finite Markov roots. Constants deliberately coarse, not practical numerical state predictions. The earlier Theta(1/epsilon) bound over all normalized reader rates relies on probing increasingly slow modes. No claim of general nonreversible-target, informative-task, hardware-size or fixed-deadline complexity follows. All results await independent review and a close novelty comparison with classical Stieltjes/rational approximation and passive network synthesis.

Verification: node 04_Experiments/check_fixed_bandwidth.js passed 568 exact rational Cauchy inverse entry checks and inverse bounds, plus 60 exact positive moment/response checks. General proof is analytical; these tests do not prove the asymptotic quantifiers.

### C revision note (30 November 2026, independent review)

A review found no mathematical error in C1–C2 and checked every step. It does correct the wording "matching"/"closes". The two bounds agree **in order only**. With K=5/4 and band [3,6], C1 needs about 1.63 ln(1/ε) states, while C2 gives about ln(1/ε)/41: a factor of roughly 67. C2 becomes non-trivial (n ≥ 2) only for ε ≤ e^{−82}. At n=2 the true σ_min(L) is about 1.9×10⁻⁵, against the proved 4×10⁻¹⁵. The result is a qualitative Θ(log 1/ε) separation from the all-rates Θ(1/ε) law, not a quantitative state prediction. Closest mathematical antecedents, which should be cited as prior art: Markov's theorem on Gauss quadrature and Padé convergence for Markov–Stieltjes functions (geometric convergence away from the support, behind C1); Zolotarev-number bounds on the singular values of Cauchy and Loewner matrices, Beckermann and Townsend, *On the singular values of matrices with displacement structure*, SIAM J. Matrix Anal. Appl. 38 (2017), arXiv:1609.09494 (a sharp version of C2's coarse estimate); Braess and Hackbusch, Numer. Math. 158 (2025/26) 455–490, doi:10.1007/s00211-025-01523-1 (exponential-sum and rational approximation of Stieltjes functions; the cited Theorem 4.6 has not been checked here). The novelty is limited to the physical-resource interpretation and the realizability of the competitors.
