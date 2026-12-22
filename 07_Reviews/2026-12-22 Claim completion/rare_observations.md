# RO1 / RO2: manuscript-level proof reconstruction and adversarial audit

2026-12-22. Source snapshot entries 11–12. Closest prior work: Dobrynin and Stroujkova, *Logarithmic thermodynamic cost of prediction from rare observations*, arXiv:2611.20248 v1, supplement S4–S11, https://arxiv.org/abs/2611.20248. S11 specifies two rate-cap questions: two-state quadratic bound and perfect-accuracy general logarithmic bound. The cap-free imperfect-accuracy general bound and the lower constructions are theirs. Below is a separate reconstruction of repository arguments, with a perturbative derivation of the S9 lower asymptotics. This is not a submission or independent human referee report.

## Exact model

Y=±1 flips at r/2, held sensor Z=±1 flips at f(1-eta YZ)/2, 0<eta≤1. A finite autonomous memory M evolves with generator W_z at fixed held Z. No direct Y, pulse, timestamps, feedback or simultaneous transitions. W_z finite for each f, with no uniform bounds on rates, memory order or relaxation times across models. Work: reciprocal memory-channel flux times log forward/reverse rate ratio, divided by theta=k_B T to obtain dimensionless P_m/theta (irreversible occupied edges with infinite dissipation cannot improve finite budgets). Total P=f E_s+P_m, E_s>0 fixed. If generators are driven by modulated energy landscapes, the realization must additionally account for input switching and controls; the theorem compares precisely this channel-accounted model.

For any stationary distribution define row vectors a_z(i)=Pr(Z=z,M=i), b_z(i)=E[Y 1_(Z=z,M=i)], p=a_++a_-, c=b_++b_-. Delete zero mass memory states; for each retained i the autonomous (Y,Z) process is irreducible even at eta=1 and has finite rates, giving positive joint input support. No stationary uniqueness assumption. Each a_z has mass 1/2. Summing the master equation over Y with and without its sign yields

    0=a_z W_z+(f/2)(a_-z-a_z+eta z c),
    0=b_z W_z-r b_z+(f/2)(b_-z-b_z+eta z p).

Set x=f/r. Let L0 be the generator on (Z,M) with W_z and symmetric sensor flips f/2; then b=(f eta/2)(p,-p)(rI-L0)^(-1). The resolvent is the integral of exp(-rt) exp(tL0); stochastic contraction implies ||b||_1≤eta x and ||c||_1≤eta x.

Posterior capacity C_O=E[E(Y|O)^2] bounds mutual information about Y at fixed prediction lag tau: q=exp(-r tau), Phi(s)=[(1+s)log(1+s)+(1-s)log(1-s)]/2, q² C_O/2≤I(Y_future;O)≤Phi(q) C_O. The power series in even powers proves the inequalities, including endpoint limits.

## RO1: rate-independent two-state memory-only bound

Fix a state i, p_i>0. For z let u_z enter i, v_z exit, k_z=u_z+v_z. The sensor outflux across block z is at most f a_z(i) and influx nonnegative, so stationarity gives u_z/2≤(k_z+f)a_z(i)≤p_i(k_z+f).

In the auxiliary L0 dynamics start memory with p and fix either initial sensor sign. Conditional on a whole auxiliary sensor path, occupancy m(t) solves m'=u_z-k_z m. At barrier g=2p_i(1+ft), derivative m'≤2p_i f=g'; initial m(0)=p_i≤g(0). Scalar comparison works for arbitrary finite rates and any finite path; g>1 does not harm an upper bound. The absolute difference between occupancies for either initial sign is ≤g (nonnegative probabilities, not a sum). Integrating the signed resolvent gives |c_i|≤p_i eta x(1+x). Therefore

    C_M ≤ min(1,eta² x²(1+x)²).

No cap on memory kinetics, no joint sensor-memory readout. A fast copy memory approaches M=Z, C_Z=(eta x/(1+x))², sharp leading coefficient for optimization over rates at fixed f without a fixed work constraint. This does not determine the optimized low-power coefficient.

For a fixed-rate reciprocal copy memory with bit M, let mean relaxation d and bias beta∈(0,1), rate d(1-beta ZM)/2. The exact stationary moments A=E[YZ], B=E[YM], D=E[ZM] satisfy A=f eta/(r+f), B=d beta A/(r+d), D=(f eta B+d beta)/(f+d). The modeled heat is theta d(beta-D) log((1+beta)/(1-beta))/2=O(f), with positive leading coefficient. M is fair by symmetry, C_M=B²=Theta(f²). This verifies the inherited two-state lower order with fixed rates, fixed eta and finite tau; choosing proportional f meets any sufficiently small budget P. Positivity of P_m below gives converse Theta(P²) in the enlarged class.

## RO2: cap-free log bound including perfect sensor accuracy

First P_m≥0. The full input X=(Y,Z) is autonomous. Its stationary law is fixed and the input dynamics contract relative entropy of P_XM to P_X P_M; the input contribution to mutual-information derivative is nonpositive. Stationarity gives nonnegative memory contribution I_dot_M. Paired reciprocal memory flux inequality yields partial entropy production sigma_M=P_m/theta-I_dot_M≥0 (stationary marginal of M). Thus P_m/theta≥0, also when some input edges have zero reverse rates.

For L=log(r/f)≥10, T=L/2, r_z=2a_z, define clipped divergence J=sum (r_+-r_-) clip(log(r_+/r_-),-T,T). Coarse graining to (Z,M) by log-sum gives nonnegative coarse memory partial entropy production; stationarity of its entropy gives

    P_m/theta ≥ H_Z
      = (f/2) sum (a_+-a_--eta c) log(a_+/a_-).

For each pair a,b, a negative discarded remainder from clipping has magnitude at most 2 min(a,b)|log(a/b)|≤2 max(a,b)/e. Summing yields ≤2/e before the f/2 factor. Clipped c term ≤eta T||c||_1. Thus

    J ≤ 4P_m/(theta f)+2 eta T||c||_1+4/e ≤4P_m/(theta f)+3.

This avoids bounded posterior ratios at eta=1. Let K_z=r(rI-W_z)^(-1) be a stochastic frozen-memory resolvent. From signed balance b_z=eta x z p K_z/2+e_z, sum ||e_z||_1≤eta x²; ordinary balance gives ||r_z K_z-r_z||_1≤2x using ||r_z W_z||_1≤2f. No mixing estimate.

Set A_z={i: |b_z(i)|/a_z(i)>1/L}. Then a_z(A_z)≤eta x L and (r_z K_z)(A_z)≤B=2x(L+1). Define h_z as r_-z mass where r_-z>exp(T)r_z. The two tails are disjoint and h_++h_-≤J/[T(1-exp(-T))]. Positivity gives (r_-z K_z)(A_z)≤exp(T) B+h_z, hence

    sum_z (p K_z)(A_z) ≤ B(1+exp(T))+J/[2T(1-exp(-T))].

Outside A_z bound b_z²/a_z by |b_z|/L, inside by |b_z|. Combining with the frozen-resolvent error gives

    C_(Z,M) ≤ eta x/L
        + eta x/2 [B(1+exp(T))+J/(2T(1-exp(-T)))] + eta x²
      ≤ eta x(4+J)/L
      ≤ eta (7 f+4 P_m/theta)/(r log(r/f)).

The second inequality uses Lx≤1, 1-exp(-T)≥1/2 and L B(1+exp(T))≤4 (the expression decreases for L≥10 and is <4 at 10). Jensen yields C_M≤C_(Z,M). Uniform in finite state count and all finite rates. At P<r E_s exp(-10), this bounds mutual information by Phi(q) eta/r times max(7/E_s,4/theta) times P/log(r E_s/P). No assumption that memory order is fixed across f. An explicit converse for retaining C of order f/r: memory work is at least theta (r L C/eta-7f)/4. Fixed E_s>0 is essential to the stated power conversion. Nothing claimed for directly observed pulses or continuous/infinite generators.

## Reconstructed S9 lower construction, attributed to antecedent

Take three states A,B,C. W_+: A→B rate u, B→C rate d; reverse rates a f times forward. W_-: C→A rate u, B→A rate d; reverse rates a f times forward. u,d,a>0 fixed and f small. At f=0, W_+ absorbs at C, W_- at A, with transient blocks nonsingular. With fixed sensor masses 1/2, their zero-sum restrictions are invertible, and rI-W_z is invertible because r>0. The coupled stationary equations therefore imply a_z=half the absorbing law+O(f), b_z=O(f), and analytic first-order limits (use the finite-dimensional linear equations on the zero-sum subspace and continuity of their inverse). Expanding the mass balances:

    a_+A / f → 1/(4u),
    a_+B / f → 1/(4d)+a/2,
    a_-B / f → a/2,
    p_B/f → h=1/(4d)+a.

In the frozen bias equation b_z/f→eta z p_0 (rI-W_z^0)^(-1)/2, p_0=(1/2,0,1/2). The + block resolvent from A through B has B entry u/[(r+u)(r+d)], whereas the - block has none from A or C; therefore c_B/f→j=eta u/[4(r+u)(r+d)]. Other states have nonzero limiting masses and O(f) bias. Consequently I(Y_future;M)/f→h Phi(q j/h)>0. The four net forward currents divided by f tend to 1/4,1/4,1/4,0 respectively (A→B, B→C under +; C→A, B→A under -). All four log rate ratios equal log(1/(a f)), so P_m/[theta f log(1/(a f))]→3/4. Taking f sufficiently small proportional to budget/log(inverse budget) yields matching lower order. Additional states can be omitted on retained stationary support, or approximated by negligibly coupled states if exact irreducible order is required; the claim here is the at-most-n class. These derivations reproduce the prior construction, not claim its novelty.

## Validation, limitations and publication gate

The original JavaScript checks passed. A genuinely separately assembled full (Y,Z,M) generator with exact rational stationary solve, interval logs, and 24 finite models over rates varying by many decades also passed RO1/RO2 comparisons, including eta=1. S9 leading mass, bias and heat checked at eta=1 and .6. Finite tests cannot prove universal inequalities; the analytical arguments above are the basis. No counterexample found. Closest documented questions are confirmed in S11. No later-literature exhaustive clearance or independent human certification; this proof package is ready for mathematical referee examination, not a claim of established priority. A focused manuscript should include the precise model and two cap-free upper-bound theorems, clearly credit antecedent lower bounds and eta<1 general cap-free result, and avoid asserting exact finite-power optimality. The joint-readout two-state lag extension and sharp pulse-access frontiers are distinct claims; neither automatically follows from RO1.
