# Joint posterior–dynamical design: tagged transport and exact binary co-design

**30 November 2026 UTC.** Final author-side extension before independent review, based on e33a827. The preceding S16–S20 results give a composition rule and a marginal transport relaxation. Here S21 imposes actual dynamical balance on the temporal transport, and S22 solves a concrete joint upstream/readout optimization analytically. Both use stationary finite-state systems, one bath theta=k_B T, autonomous input X, no simultaneous input/device jumps, and mean resource rates. A physical symbol is a function of device state alone; input jumps do not change the symbol. Work includes the declared input compensation, auxiliary work and readout compensation; fabrication, gross transfer recovery and preparation are not inferred. No general substrate ranking or originality claim.

## 1. Dynamical transport: a common generator must support the age-tagged flows (S21)

Fix positive lambda and introduce a mathematical tag I holding the physical output Z at the last event of an independent Poisson process of rate lambda. This is an auxiliary probabilistic construction, not a free physical observer added to the device. At a stationary instant the tag has the distribution of Z at an independent exponential age. For output labels i,j, current input x, let

    Gamma_x[i,j] = Pr(X=x, I=i, Z=j),
    U[x,j] = Pr(X=x,Z=j),
    V = lambda (lambda I_matrix-Q_X^T)^(-1) U.

As in S20, Gamma>=0, its row sums are V[x,i], column sums U[x,j] and sum over x is T_Z(lambda). Define the tag-resolved visible device flow

    F^i_x[j,k] = expected rate of physical transitions Z:j->k
                 at fixed input x, tag I=i, for j != k.

Hidden device jumps that keep Z unchanged are not included in F but are included in the upstream resolved activity A. All flows are nonnegative. Summing the stationary equations of the actual augmented generator over hidden device states gives

    sum_(k!=j) (F^i_x[j,k]-F^i_x[k,j])
       = d^i_xj := sum_y Q_X[y,x] Gamma_y[i,j]
                    + lambda (1{i=j} U[x,j]-Gamma_x[i,j]).

Input autonomy gives the first term; tag resets replace I by Z and give the second. A tag reset changes no upstream physical state, and is not part of upstream physical activity. Necessarily

    sum_xijk F^i_x[j,k] <= A,
    (1/2) sum_xij |d^i_xj| <= A.

If each microscopic device state has total device exit rate bounded by K_max then also

    sum_(k!=j) F^i_x[j,k] <= K_max Gamma_x[i,j].

Graph constraints on visible transitions give F=0 on the prohibited edges. These are linear constraints for fixed U and lambda (absolute values can be linearized). Thus the S20 conditional transport LP can be strengthened with actual stationarity, activity and rate-cap constraints, even with hidden internal states. Readout work/activity are the same linear functions of Gamma as before. With only an upper activity bound A, use the K8 lower bound ell+H_A(D) for the physical base; with variable upstream A and a total budget use the joint budget as in S20. No assumption that the tagged entropy production is a lower bound on the untagged physical dissipation is made: conditioning physical fluxes on a history variable generally increases the apparent flux entropy, so that inference would be incorrect.

**Exact constraint for a fully observed finite device.** Suppose Z is the full device state (there are no hidden device variables), U[x,j]>0 on all retained states, and the allowed reciprocal edges are specified. Write f_x[j,k]=sum_i F^i_x[j,k]. The missing constraint is

    U[x,j] F^i_x[j,k] = Gamma_x[i,j] f_x[j,k].

It holds because the actual device rate at (x,j) cannot depend on the auxiliary tag. Conversely, if the marginals, nonnegative flows, balance equations and these factorization equalities hold, set k_x[j,k]=f_x[j,k]/U[x,j]. Summing balances over i gives the upstream stationary equations. The full tag generator consists of this upstream generator and independent resets of the tag to Z. Its stationary law with the given upstream marginal U is unique: coupling two tag initial states using the same upstream trajectory and reset clock makes them coincide at the first reset, of probability 1-exp(-lambda t). The displayed tagged balance proves that its stationary law is Gamma. Thus the conditional coupling and flows characterize **exact** one-rate realizability in the specified fully observed class, provided the physical rate ratios are admissible. With arbitrary energies/auxiliary affinities, any reciprocal positive finite edge rates can be implemented (e.g. flat energy and work theta log(k_forward/k_reverse) per oriented transition). For purely passive energies one must additionally impose cycle/energy-family constraints; they are not removed by the factorization. Parallel resolved channels can be merged for a *minimum-work* calculation in the unrestricted driven-allowed class by log-sum, but may not be physically interchangeable if their individual constraints matter.

For several readout rates use a separate Gamma and F for each mathematical tag with the **same** f_x and U; necessity and sufficiency follow from the same construction, since all tags can be defined on the one upstream process. This is a finite-dimensional constrained generator realization formulation, not a convex characterization: the shared-rate factorization is bilinear in unknown masses/flows. For fixed strictly positive U, finite K_max, finite state count and finite work, the driven-allowed minimum of a nonnegative weighted sum of actual readout work and physical work is attained whenever feasible with finite value (include the upstream work with strictly positive weight). Indeed nonnegative Gamma,F,f lie in bounded closed polytopes, the factorization is closed, and the physical entropy perspective (f-g)log(f/g) is lower semicontinuous with zero at f=g=0 and infinity for one-sided positive flux. The readout costs are continuous linear contractions of Gamma. A finite optimizer has reciprocal support and yields a generator by division by positive U. This is prepared stationary attainment; additional irreducibility may make the domain nonclosed. Hidden states, unbounded order and unbounded rates are not covered by this compactness argument.

### A strict rate-cap strengthening of S20

Use the S20 binary example with input flip rate 1/2, lambda=2, U diagonal 3/8 and off-diagonal 1/8, V diagonal 1/3 and off-diagonal 1/6. Parameterize all conditional couplings by nonnegative s,t:

    Gamma_0 = [[1/3-s, s], [1/24+s, 1/8-s]],
    Gamma_1 = [[1/8-t, 1/24+t], [t, 1/3-t]].

The S20 minimum mismatch probability is 1/12, at s=t=0. However the tag divergence at cells (x,i,j)=(0,0,1),(1,1,0) sums to 1/24-2(s+t). The exit-cap inequalities give 1/24-2(s+t)<=K_max(s+t). Therefore for any physical realization with that U, including hidden states under the specified microscopic exit cap,

    1-trace(T_Z(2)) = 1/12+2(s+t)
                    >= 1/12 + 1/[12(K_max+2)].

For every finite K_max this is strictly stronger than the S20 marginal lower bound. In particular K_max=5/2 gives 11/108≈0.101852; S20 alone gives 1/12. The actual direct memory in the example has mismatch probability 7/30, so even the strengthened bound is not claimed sharp. The symmetric readout work and activity bounds improve by multiplying this mismatch lower bound by the coefficients in S20. The example also shows why a coupling with zero entries can be dynamically inadmissible: positive outflow would be required from cells with no mass. The script checks the divergence algebra and all tagged stationary balances of the actual four-state generator.

## 2. Exact co-design of a binary memory and a thermal readout (S22)

A concrete issue remains even if the upstream posterior and mean activity are completely fixed: does an upstream minimum-work realization minimize total work after physical observation? The following theorem proves that this need not hold, with a complete optimizer within a minimal no-hidden-state class.

Let X,Z∈{-1,+1}. The fair autonomous input flips at r/2, r>0. Fix the entire stationary joint law

    U(x,z)=(1+a x z)/4, 0<a<1.

There is one reciprocal memory edge at each fixed input x. Allow independent positive rates at the two input values. All such generators with this U are parameterized by the sum of their correction/reverse rates gamma_x=G+d x, and bias b_x=u_x-v_x. Stationarity gives

    b_x=a(gamma_x+r),
    u_x=((1+a)gamma_x+a r)/2,
    v_x=((1-a)gamma_x-a r)/2.

Thus G>m:=a r/(1-a) and |d|<G-m are necessary and sufficient for finite-work positive reciprocal rates. This follows directly from the stationary net correction current r a/4 at each input value. Each such memory is passive at fixed input with energy E(x,z)=-(theta/2)log(u_x/v_x) x z; compensated input flips maintain the autonomous source. The mean upstream activity and work are

    A_Z=[(1-a²)G-a² r]/2,
    W_Z/theta=(r a/4) sum_(x=±1) log(u_x/v_x).

The latter is stationary heat on the two memory edges. At fixed a and G, all these generators have exactly the same U and mean activity. Their work-only unique optimum is d=0: the log-ratio is strictly convex in gamma on its finite-rate domain, or use the derivative below. This recovers K8 for this posterior. No additional fuel is needed for the memory.

Attach one binary symmetric compensated thermal refresh readout at rate lambda>0 and alignment 0<beta<1 (probability rows (1±beta)/2). Define

    g_R=log[(1+beta)/(1-beta)],
    P=lambda integral_0^infty exp(-lambda t) E[Z_0 Z_t] dt,
    C_final=[a beta lambda/(lambda+r)]².

The final task capacity is the same for every d. The added work and activity, from S16, are

    W_R/theta=(lambda beta g_R/2)(1-P),
    A_R=lambda(1-beta² P)/2.

**Exact autocorrelation.** Let H=XZ-a, whose stationary mean and covariance with Z are zero. The backward generator obeys

    QX=-rX,
    QZ=-G Z-d H+a(G+r) X,
    QH=-(G+r)H-d Z+a d X.

Apply these identities to the lagged correlations with Z_0, with initial correlations E[Z²]=1, E[ZX]=a, E[ZH]=0. The normalized exponential integral solves the two-by-two linear system for Z and H, since the X correlation is a exp(-rt). Put

    b=a² lambda/(lambda+r),
    N=lambda+b(r-lambda)>0,
    H0=lambda+G+r,
    C=(lambda+G)H0,
    y=d².

Solving gives

    P=b+N H0/(C-y).

Thus P strictly increases with y, reducing both readout work and readout activity even though the base task posterior and base activity have not changed.

**Global minimizer at fixed posterior and upstream activity.** Define

    Aplus=(G+a r/(1+a))², Bminus=(G-m)²,
    c=r a/4, K=lambda beta g_R/2.

The total work as a function of y∈[0,Bminus) is exactly

    W_total(y)/theta =
      c log[(1+a)²(Aplus-y)/((1-a)²(Bminus-y))]
      +K[1-b-N H0/(C-y)].

Aplus>Bminus>0, and C>Aplus: at lambda=0 the difference G(G+r)-(G+a r/(1+a))²
    =G r(1-a)/(1+a) - a² r²/(1+a)²
is positive since G>m, and C increases with lambda. Therefore the ratio of the positive upstream derivative to the absolute readout-work derivative is

    R(y)=c(Aplus-Bminus)(C-y)²/
          [K N H0 (Aplus-y)(Bminus-y)].

It is strictly increasing: its logarithmic derivative is -2/(C-y)+1/(Aplus-y)+1/(Bminus-y)>0. It diverges as y approaches Bminus. Hence if R(0)>=1, the unique minimizing y is zero; otherwise the unique optimum is the root R(y)=1 in (0,Bminus). The root solves a quadratic equation and both signs of d=sqrt(y) attain the same total work. The function diverges as y approaches the excluded boundary, so no optimum is missed. For beta=0, K=0 and d=0 minimizes upstream work with readout work zero. If a total activity cap is imposed at fixed G, A_Z is constant and A_R decreases strictly in y for beta>0; the feasible interval is [y_min,Bminus), if nonempty. The constrained minimizer is max(y_min,y_opt). These are exact optima in this fixed-posterior, fixed-upstream-activity, single two-state device class. They are **not** minima over arbitrary hidden-state sensors, variable posteriors, prepared mixtures, or other physical readout models.

**Strict constructive example.** Use r=1,a=1/2,G=3,lambda=2,beta=19/20. Compare d=0 with d=1. Both have A_Z=1, final capacity 361/3600, identical stationary posterior and one-time task scores. The rates (u,v) are (5/2,1/2) at each x for d=0, and (13/4,3/4),(7/4,1/4) for d=1. Both are passive at fixed x. Their exponential autocorrelations are 8/15 and 95/174, respectively. The asymmetric device's upstream work increases by (1/8)log(91/75), but the readout work decreases by (19/20)(11/870)log 39. Exact rational log-series enclosures certify

    [W_total(0)-W_total(1)]/theta > 19/1000,

and the asymmetric device has strictly lower total activity. The approximate decrease is 0.0198334 in units theta per input correlation time (here r=1). The fixed-G optimal asymmetric d can be computed from the derivative-ratio equation; the example is a separating witness, not a claim that d=1 is optimal. The exact script verifies the full generators, posterior, fluxes, activities, 60 rational autocorrelation cases, derivative identity and logarithmic inequality.

### Scientific interpretation

At fixed upstream activity, symmetry of a task and posterior need not imply symmetry of the optimal dynamics. Under an ordinary upper budget, S22′ instead proves symmetric dominance in this family; see §4. The readout charges changes to the observed symbol, and unequal state-conditioned rates can increase temporal persistence without changing the current representation or mean upstream activity. In this declared model the separate upstream optimization can therefore be strictly suboptimal. The mathematical mechanism is the dependence of the downstream resource objective on the resolvent. No claim of symmetry breaking for all physical measurement mechanisms or a universal optimal temporal code follows. This is a positive result about **joint** physical co-design, not merely another numerical architecture ranking.

## 3. Prior art and scope

Related literature substantially predates the ingredients: [Dechant 2022](https://doi.org/10.1088/1751-8121/ac4ac0) minimum current/traffic dissipation; [Matsumoto and Sagawa 2018](https://doi.org/10.1103/PhysRevE.97.042103) sufficient statistics, sensory capacity and thermodynamic efficiency; [Govern and ten Wolde 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC4267345/) joint resource allocation in cellular sensing; [Ouldridge et al. 2017](https://doi.org/10.1103/PhysRevX.7.021004) accuracy/dissipation of biochemical copying; [Energy consumption and cooperation for optimal sensing 2020](https://www.nature.com/articles/s41467-020-14806-y) sensor cooperation with downstream time integration. Their setting and objective must be compared in detail before any originality claim. This revision checked accessible descriptions and primary abstracts, not all full-text proofs. In particular Matsumoto/Sagawa's sufficient statistic refers to a different information-thermodynamic notion than the labeled one-time posterior and serial-interface operational equivalence here. The exact tagged-flow constraint and fixed-posterior co-design optimizer are candidate model-specific results, not a new general concept of co-design or stochastic thermodynamics.

**Verification:** python 04_Experiments/check_joint_design.py, Python 3.9+, SymPy. The assertions are exact rational/symbolic. The proofs are not Lean-verified; no Lean installation was available. Separate referee required.

**Remaining boundary:** S21 is exact for a fixed positive U, fully observed finite device and shared admissible rates. It supplies a stronger relaxation when hidden states are allowed. S22 solves one minimal but nontrivial joint optimization completely. Neither characterizes arbitrary hidden-order joint posterior–temporal realization or physically justified rate/barrier constraints across substrates. Further generalization needs a sharper realization theorem, a specified richer interface or technology-grounded physical models. Do not turn the review-ready manuscript into an indefinite sequence of increasingly narrow examples.


**Review revision (30 November 2026).** S22 is correct at fixed mean relaxation rate G. If upstream activity is a budget rather than an equality, the asymmetry is never optimal. For any (G,d≠0), the device with G′=G−d²/(G+λ+r) and d=0 has identical P and readout costs, and strictly lower upstream work and activity (exact polynomial certificate, [check_codesign_dominance.py](../04_Experiments/check_codesign_dominance.py)). In the example, G′=17/6 gives total work ≈1.991463, below both 2.006705 (d=1) and the fixed-G optimum 1.997223. The co-design lesson is that downstream observation prices upstream activity, so the jointly optimal memory is slower; asymmetry is a second-best substitute. See [review](../05_Research_Journal/Review%20of%20S11-S22%202026-11-30.md).

## 4. Budget-optimal operating speed (S22′ simplified; S26)

The fdcc216 review correctly eliminates asymmetric dynamics under an upper activity budget. Let m=ar/(1-a), l=ar/(1+a), y=d²>0, H0=G+lambda+r. Set G'=G-y/H0. Since y<(G-m)^2 and H0>G-m, G'>m. P=b+N/(lambda+G-y/H0) is identical for G',d=0 (at this particular lambda, not for every lag). The capacity and readout costs agree and upstream activity decreases.

Let f(g)=log[(g+l)/(g-m)]=integral_(-m)^l dt/(g+t). At every t in this interval G+t>|d| and G+t<H0 because l<r. Therefore

    [1/(G+t+d)+1/(G+t-d)]/2
       =1/(G+t-y/(G+t)) > 1/(G+t-y/H0)=1/(G'+t).

Integration proves [f(G+d)+f(G-d)]/2>f(G'), hence strict work dominance without a polynomial certificate. Fixed-G S22 remains correct when equality is a real physical restriction.

For symmetric dynamics define D=(ra/2)(m+l), K=lambda beta log[(1+beta)/(1-beta)]/2 and b,N as in §2. Total work/theta is

    w(G)=(ra/2) log[(1+a)(G+l)/((1-a)(G-m))]
         +K(1-b-N/(G+lambda)), G>m,
    w'(G)=-D/[(G+l)(G-m)]+KN/(G+lambda)^2.

For beta>0 the positive-to-negative derivative ratio R(G)=(KN/D)(G+l)(G-m)/(G+lambda)^2 increases strictly from 0 to KN/D. Its log derivative is 1/(G+l)+1/(G-m)-2/(G+lambda)>0 by convexity of reciprocal and l<m. If KN<=D (including beta=0), w decreases strictly and the unrestricted infimum is the infinite-rate limit. If KN>D, a unique finite minimum is the root above m of KN(G+l)(G-m)=D(G+lambda)^2. A_Z strictly increases and A_R=lambda[1-beta²(b+N/(G+lambda))]/2 is nondecreasing. An upper base or total activity cap imposes an upper rate; clip the optimum to that endpoint, if feasible. Caps at or below the limiting activity at m admit no finite-work design. This is the complete variable-G solution in the fixed-posterior single-bit class, not a general symmetry theorem.

For r=1,a=1/2,lambda=2,beta=19/20, numerical evaluation of the analytic root gives G≈1.3482792463, w≈1.66293229849, total activity≈0.73602874, versus original symmetric G=3, w≈2.02653847456, activity≈1.51866666667. Final capacity 361/3600 is unchanged. The d=1 witness costs 2.006705 and fixed-G optimum 1.997223. The operating-speed criterion, not an intrinsic symmetry-breaking phenomenon, is the co-design result. Decimals are not interval enclosures. The integral identity was checked symbolically; general proof awaits separate review.
