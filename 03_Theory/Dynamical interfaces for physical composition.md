# Dynamical interfaces for resource-aware physical composition

**30 November 2026 UTC; revision based on 0c82052.** This is the next mathematical bridge between the stationary posterior-resource theory and composition. It proves a sufficient and, in a specified operational sense, necessary abstraction for *serial compensated thermal refresh interfaces*. It does not claim a universal representation of arbitrary physical computation. Work and activity are stationary mean rates; preparation, fabrication, reservoir maintenance, physical propagation and decoder costs not explicitly modeled remain outside the boundary. New results S16–S19 require a separate referee.

## 1. Model and why the posterior is no longer sufficient

Let X be an autonomous finite CTMC with row generator Q_X and stationary prior pi. The upstream device, including any hidden internal variables, has a finite stationary joint CTMC with X, full generator Q and stationary column mass p. Its externally available physical symbol Z takes m labeled values. Let C be the indicator matrix of the symbol (one 1 per full state row), U[x,z]=Pr(X=x,Z=z), and p_Z=U^T 1. Write

    B_Z(t)[i,j] = Pr(Z_0=i,Z_t=j), t>=0,
    T_Z(a) = integral_0^infinity a exp(-a t) B_Z(t) dt
           = C^T diag(p) a(a I-Q)^(-1) C, a>0.

B_Z(t) is an oriented two-time joint probability matrix, not a centered covariance and not assumed symmetric; both margins are p_Z. T_Z(a) is its normalized Laplace transform (a matrix-valued resolvent). The original posterior and its weight are equivalent to U when symbol probabilities are positive. Retain the upstream modeled net work W and activity A as separate coordinates. Neither need be inferable from U or T.

For direct one-time decisions U suffices. The earlier readout model S14 showed that a physical downstream readout also charges a temporal statistic. The following theorem characterizes exactly what must be retained for an entire declared family of such interfaces, rather than guessing a new universal capability scalar.

## 2. A general thermal refresh interface (S16)

Fix a strictly positive row-stochastic matrix K from m upstream symbols to n downstream symbols, and a refresh rate lambda>0. At a refresh event, draw R from K[Z,·]. Actual state-changing rates at fixed Z=i are lambda K[i,v] from any R != v. They are reciprocal and satisfy local detailed balance at energy E_R(i,v)=-theta log K[i,v], theta=k_B T. An independent Poisson refresh representation is a mathematical construction of the jump generator; redraws to the same value are not counted as physical jumps. No separate zero-cost physical clock is asserted. Compensate changes of E_R on all upstream transitions by resolved work, preserving their original marginal dynamics. This includes changes of prior readout states in a cascade. The added readout dissipation is supplied by that compensation, and must not be counted twice. No feedback from R changes upstream rates. The available final symbol is R, not the upstream hidden variables or refresh age.

The stationary age of the last refresh is exponential of parameter lambda, independent of the entire upstream process. Conditional on its age and the upstream symbol then, the current R was drawn from the corresponding row of K. Therefore the labeled input/readout joint law and stationary marginal are

    U_R = lambda(lambda I-Q_X^T)^(-1) U K,
    p_R = K^T p_Z.

Indeed the joint mass of (X_t,Z_(t-h)) is exp(h Q_X^T) U by autonomy of X, even with hidden upstream memory. This recovers S14 for the symmetric noisy-copy K. It also covers arbitrary finite strictly positive K without requiring uniform symbol probabilities or eigenfunction task targets. Any one-time bounded decision loss about X at R follows directly from U_R.

The joint mass of current Z and current R is T_Z(lambda)^T K. At a refresh the new symbol is conditionally distributed as K[Z,·]. Hence the additional resolved physical jump activity and net work rate are exactly

    A_R = lambda [1 - sum_ij T_Z(lambda)[i,j] <K_i,K_j>],
    W_R/theta = lambda sum_ij T_Z(lambda)[i,j] KL(K_i || K_j).

Here K_i is row i, inner product is the ordinary dot product, and KL uses natural logarithms. To derive the work identity, each refresh changes the readout energy from -theta log K[j,R_old] to -theta log K[j,R_new] at current Z=j. Its expected heat to the bath is theta lambda times the expected difference of log probabilities (new minus old). The pair of old upstream symbol i and current j has law T_Z(lambda). Equal stationary margins replace the new-row entropy term by the corresponding old-row term in the sum, giving KL(K_i||K_j). Stationarity balances this heat against the compensated changes of readout energy on upstream transitions. All KL terms are nonnegative, even if Q is nonreversible. The units of W_R/theta and A_R are inverse time. Total work and activity are W+W_R and A+A_R when counted edges and transfers are disjoint as specified. For symmetric copy K=(1-beta)1/m+beta I the KL terms are zero on diagonal and beta*g_R on distinct labels, reproducing S14 with H=trace(T_Z(lambda)). Neither formula assumes Markovianity of Z.

### Serial composition rule

The output pair law is itself computable without reconstructing the upstream full state:

    B_R(t) = exp(-lambda t) diag(p_R)
             + integral_(s=0)^t lambda exp(-lambda s)
                 integral_(u=0)^infinity lambda exp(-lambda u)
                    K^T B_Z(t-s+u) K du ds.

Proof: with probability exp(-lambda t) no refresh occurred in (0,t], so the two R values agree. Otherwise, let s be the last refresh age at t (s<t), and u the last age at 0. Independent increments of the Poisson process give the stated unnormalized density in s and independent exponential u. Conditional on the two upstream symbols, the two refresh draws are independent. Their lag is t-s+u. Integrating proves the equation, including null refreshes, without a Markov approximation of Z.

For mu>0 this is equivalently the transfer rule

    T_R(mu) = mu/(mu+lambda) diag(p_R)
               + lambda/(mu+lambda) K^T D_(mu,lambda)(T_Z) K,

    D_(mu,lambda)(T) =
        [lambda T(mu)-mu T(lambda)]/(lambda-mu),  if mu != lambda,
        T(lambda)-lambda T'(lambda),              if mu = lambda.

Here D is a weighted double exponential-age integral of B, not a derivative of a noisy fitted curve. Derivation: apply Fubini to the bounded matrix entries, set t=s+v, integrate s to obtain lambda/(mu+lambda); the remaining double integral has density mu*lambda*exp(-mu v-lambda u). The convolution density of u+v is mu*lambda*(exp(-mu h)-exp(-lambda h))/(lambda-mu) when distinct and lambda^2*h*exp(-lambda h) when equal. This proves both branches, including repeated rates. Derivatives exist for every positive rate by dominated differentiation. The resulting T_R is again a normalized two-time law transform.

**Composition theorem.** Under the above fixed boundary, (U,T_Z(·),W,A), with common input Q_X and labeled interface, is closed under appending any finite serial cascade of these thermal refresh modules. Apply the two equations for joint laws and the transfer rule, adding each module's modeled work and activity. By induction the final one-time task scores, total mean work/activity and the final two-time law are determined exactly. Existence follows from constructing the full finite cascade generator with all back-action compensations and selecting the stationary law of the upstream; positive readout rates yield its unique conditional stationary extension. Independent visible prepared mixtures may be treated branchwise, with resource and expected loss averaging. A branch label not provided by the physical interface cannot be used in the decoder or copied without modeling it.

This is a restricted compositional *substitution theorem*: equal abstractions imply equal specified final outcomes for every such serial cascade. It does not say that the two upstream devices have identical physical implementation costs, path distributions, transient response, or behavior under feedback, fan-out with joint observations, external interventions or arbitrary temporal tasks. Equal net work does not preserve gross energy recovery. Those require their own coordinates and proofs. In particular, do not assume this is an exact abstraction for arbitrary parallel or adaptive physical composition.

## 3. Necessity relative to the declared interface tests (S17)

It is important to specify what "minimal" means. Fix the same labeled alphabet, p_Z, input Q_X, and measure *incremental* readout work (or subtract known base W). If for a fixed lambda the additional work agrees for all strictly positive binary-output K, then T_Z(lambda) is identical. Thus even the oriented off-diagonal entries are operationally relevant in general, not just return probability or a symmetric covariance.

Proof: let Delta be the difference of the two T matrices. Its row and column sums are zero. Choose K_i=(p_i,1-p_i), 0<p_i<1, and put l_i=log(p_i/(1-p_i)). Expanding binary KL and using the zero margins, equality of incremental work divided by theta lambda is equivalent to

    sum_ij Delta_ij p_i l_j = 0

for every choice p. Set all p_i=1/2 except one, which is 3/4. This implies Delta_ii=0. Set all but i,j to 1/2, and choose (p_i,p_j)=(3/4,7/8), then the swapped values. With diagonal terms gone and zero margins, obtain two equations in Delta_ij,Delta_ji with coefficient pairs ((1/4)log 7,(3/8)log 3) and their swap. Their determinant is nonzero: both coefficients positive, and equality would imply 2 log 7=3 log 3, or 49=27. So both entries vanish. All entries vanish, as claimed. At most m^2 such work-probe choices suffice at that rate when the margin is known; no zero-probability or infinite-energy channel is needed. Equality of T on all positive rates is equivalent to equality of B(t) by uniqueness of Laplace transforms (continuous pair probabilities). For the finite CTMC case the rational-transform argument in §4 also gives this implication by expansion at infinity and analyticity of the matrix exponential.

The labeled one-time law U is also recoverable from the labeled final joint law of X and R for a single strictly positive invertible square K at any lambda: lambda(lambda I-Q_X^T)^(-1) and K are invertible. This is a statement about all labelled joint statistics, or all specified bounded losses including fixed actions, not about only optimized Bayes risks or label-free comparisons. For the latter, further quotienting can be possible. The upstream resource coordinates must be preserved if equality of total (not incremental) resources is required.

Consequently, within the interface tests that report the labeled input/output law, the upstream resource coordinates, and added work for arbitrary positive binary refresh kernels at all rates, the equivalence relation induced by (U,T,W,A) is exactly the observable equivalence relation (at common margins/Q_X and labels). Calling it "minimal" means no coarser equivalence of these descriptors preserves all those tests. It does not mean the entries are algebraically independent, that this is a minimum-dimensional realization, or that every task/context needs the whole descriptor. For a single fixed symmetric copy the added cost requires only trace(T(lambda)), together with the one-time law for the task; a fixed arbitrary K requires only its two contractions with T(lambda). The richness of the permitted physical interface determines the appropriate abstraction.

## 4. Finite representation and stable approximate substitution (S18)

For full upstream state count n, each entry of T(a) is rational in a with numerator and denominator degree <=n (adjugate formula). No poles on a>0. Two such transforms of degrees bounded by n1,n2 that agree entrywise at n1+n2+1 distinct positive rates must agree identically: after cross multiplication a polynomial of degree <=n1+n2 has too many roots unless zero. Thus with known full-state upper bound N, 2N+1 exact positive-rate matrix samples suffice to identify the equivalence class within that bounded-order family. This is an exact algebraic uniqueness guarantee, not a stable interpolation or experimental system-identification guarantee. Model order bound and exact data are crucial. It does not identify a minimum physical generator, and different hidden realizations can have the same transfer. Conventional rational realization theory is direct prior art for this algebra.

For a finite planned cascade, its finite list of rates suffices for the transform evaluation if no rate repeats; when rates repeat, include derivatives up to multiplicity minus one at each rate. This follows by induction from the divided-difference transfer rule: evaluation at a previous rate invokes the continuous limit, and a derivative of order j there may require one additional order. Alternatively retain the rational transfer and evaluate directly, avoiding near-coincident divided differences in numerical work. The required derivative data are upper bounds on sufficient information, not minimal sample counts.

**Approximation theorem.** For two upstream processes with common Q_X/labels suppose TV(U,U')<=delta and sup_(t>=0) TV(B_Z(t),B_Z'(t))<=epsilon, where TV is half the entrywise l1 distance of the probability matrices. Let the base absolute work and activity discrepancies be dW,dA. For any common serial sequence of strictly positive refresh kernels K_j and rates lambda_j,

    TV(U_final,U'_final) <= delta,
    sup_t TV(B_final(t),B'_final(t)) <= epsilon,
    |W_total-W'_total| <= dW + theta epsilon sum_j lambda_j log(1/kappa_j),
    |A_total-A'_total| <= dA + epsilon sum_j lambda_j,

where kappa_j=min_(i,v) K_j[i,v]>0. Proof: left stochastic input evolution and right stochastic output mapping contract total variation of the labeled joint law. The time-domain pair update is a convex combination of stochastic pushforwards of B at lags and the no-refresh diagonal distribution; the latter discrepancy is <=epsilon because the marginal is a contraction of B(0). Hence pair error does not amplify. Each T(lambda) is an average of the pair law, also within epsilon. KL rows are in [0,log(1/kappa_j)] and row inner products are in [0,1], so the work and activity discrepancies are bounded by the respective oscillations times TV. Sum per-stage errors. Any final loss in [0,1], including the best decision risk over a common decoder family, differs by <=delta. These are expected-resource/one-time-risk guarantees, not pathwise or tail guarantees. A guarantee for budget-constrained optimal design still requires coverage of the same admissible protocols or a valid fallback/slack argument; see the earlier approximate-region framework. The bound degrades for small kappa or large cumulative refresh rates; do not assume transparent measurement for free.

This supplies a practical resource-aware abstraction error criterion, not just an exact equivalence statement. Using the time-domain estimate avoids uncontrolled cancellations of close rates in the transfer formula. If only a finite set of noisy transform samples is known, the uniform pair error hypothesis has not automatically been verified.

## 5. Strict limits of the abstraction (S19)

### Current posterior and mean resources are insufficient

Take an upstream three-state device independent of any common autonomous signal, with uniform stationary law and flat energies. Compare (i) a complete graph with each off-diagonal rate 1, and (ii) a path with both reciprocal edge rates 3/2. Both are passive, have zero mean net work, activity 2 and identical U. Observe the three labeled states. At refresh rate 1 the two trace(T) values are respectively

    (1+2/4)/3 = 1/2,
    (1+1/(1+3/2)+1/(1+9/2))/3 = 29/55.

Any symmetric noisy-copy readout with beta>0 has different added work and activity in the two cases. The pair-law requirement is therefore material even when current representation and both original resources are identical. The example can be combined independently with any common informative upstream device if a nontrivial task posterior is desired; the pointwise traces of B(t) multiply, not their Laplace transforms. For this complete/path comparison the path trace is strictly larger at t>0 by convexity of exp(-t x) at eigenvalues 3/2 and 9/2 versus 3 and 3; multiplying by the common independent positive return probability preserves the integrated discrepancy. No assumption of noise-free measurement is used.

### Even the scalar return transform is insufficient for arbitrary kernels

Permute the labels of the path model so that symbol 0 becomes the center instead of an endpoint. The entire trace(T(a)) function is identical, as are U, work and activity. But a binary readout whose row for symbol 0 is (3/4,1/4) and other rows are (1/2,1/2) has different activity at rate 1: T[0,0] changes. The verifier checks the exact rational contraction. Preserving only return probabilities would be enough for the symmetric-copy cost, but not for this richer physical interface.

### Even the full two-time law is insufficient for arbitrary temporal computation

Construct two stationary hidden CTMCs. The hidden state is phase 0,1,2 and a triple of signs. Phase moves clockwise or counterclockwise at rate 1/2 each on the 3-cycle. A transition between phases 2 and 0 in either direction redraws the triple independently and uniformly from its allowed set; other phase changes preserve it. The output sign is the corresponding entry of the triple.

In device A the allowed triples are (a,b,ab), a,b independent fair signs; in B all eight triples of independent signs are allowed. Full state counts are 12 and 24 respectively. The generators have reciprocal equal rates on their edges, flat energies, uniform stationary state laws, zero work and activity 1 in each. An independent common signal can be adjoined, making their U identical. Both have pairwise independent signs within each newly drawn triple. Conditional on the phase trajectory and redraw times, the two outputs at any two observation times are the same random sign if the same triple and phase are used, and independent fair signs otherwise. Thus their entire B(t) functions coincide, not just a finite number of correlation values. The proof works despite possible phase revisits.

However, at three times 0,t,2t, the expected product is zero for B (any triple of sampled coordinates has an odd multiplicity of at least one independent fair bit). For A it equals the probability that all three samples are different phases of the same unreplaced triple; this is strictly positive for t>0, for instance when the two intervals each contain one non-redraw phase move along 0->1->2 or 2->1->0. Other phase patterns contribute zero. Expanding near t=0 gives t^2/6+O(t^3), whereas B gives identically zero. The script verifies the exact second-order coefficient and all 37 rate samples needed by the rational degree bound for the pair transforms. The hidden-state models are physically reciprocal finite-rate examples, not an irreversible deterministic sequence disguised as thermal dynamics.

This shows that even the proposed exact serial-interface descriptor, including mean resources, does not preserve every multi-time output objective or a context with access to such statistics. It does not claim failure for the one-time external-input tasks of S16. More general contexts can require higher-order conditional trajectory laws. The earlier joint behavior/resource and sequential abstraction modules remain the broader framework.

## 6. Consequences for the unified theory and next steps

We now have two complementary levels of exact optimization. At direct one-time observation the posterior ensemble can be optimized and physically realized by the K8 transport theorem. With a physical serial refresh interface the achievable design object is the *joint* set of (U,T,W,A) induced by physically admissible upstream generators. S16 maps it exactly into final task/resource space for each downstream design. It is a constructive composition rule and an exact comparison criterion, but not a characterization of the entire achievable (U,T,W,A) set. In particular the arbitrary posterior transport minimizer need not minimize output temporal cost, and an arbitrary rational function satisfying obvious positivity conditions need not be realizable by an admissible thermodynamic device. That realization/optimization problem is the next substantive mathematical obstacle. Treating U and T as freely and independently chosen would be invalid.

For practical design, use the exact posterior lower bound, a physically valid generator realizing candidate (U,T), and a common declared downstream interface to evaluate final costs; certify any approximation in the relevant pair-law norm. For arbitrary branching, feedback, temporal tasks or source models without autonomous X, derive the corresponding richer joint causal description rather than assuming pair sufficiency. For actual technology comparisons, still specify physical implementations, available couplings, gross-energy recovery, sensing and reuse. No new hypothetical hardware overhead is introduced.

### Prior art, reproducibility and evidence

Meyn and Tweedie's [generalized resolvents](https://meyn.ece.ufl.edu/wp-content/uploads/sites/77/archive/spm_files/Papers_pdf/resolvents.pdf) and their Markov-chain texts treat random sampling/resolvent kernels; rational system realization and Markov parameters are established (see [De Schutter, Minimal state-space realization in linear system theory: an overview](https://doi.org/10.1016/S0377-0427(00)00341-1)). Littman, Sutton and Singh's [Predictive representations of state](https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html) already characterizes dynamical state using predictions of future observations under actions. These are not novel ingredients of our theorem. Boyd et al.'s [Thermodynamics of modularity](https://doi.org/10.1103/PhysRevX.8.031036), Ouldridge et al.'s [Thermodynamics of computational copying](https://doi.org/10.1103/PhysRevX.7.021004), and [Energy consumption and cooperation for optimal sensing](https://doi.org/10.1038/s41467-020-14806-y) are important precedents for resource accounting and downstream readout. Ritort and Sollich's [kinetically constrained models review](https://arxiv.org/abs/cond-mat/0210382) makes the kinetic versus equilibrium distinction established prior art. The candidate contribution to check is the exact combination of a physical resource test, a necessary/sufficient operational two-time descriptor, closure under serial physical readouts and quantitative approximate substitution in this particular stationary thermodynamic interface. The literature search was targeted (abstracts and relevant excerpts, earlier primary-text comparisons); it is not exhaustive novelty clearance.

Run python 04_Experiments/check_dynamical_interface.py (Python 3.9+, SymPy). Eight rational directed upstream generators with a nontrivial symbol projection, two finite readout layers and 24 exact resolvent comparisons (including repeated rates), explicit stationary mass, work-log coefficients and jump activity checks; exact counterexamples. The script runs no floating-point assertions. This is author verification of finite examples/identities and exact rational certificates, not a machine-checked proof of the general theorems. Lean/Mathlib and Z3 were not available in the execution environment; no Lean proof is claimed. Independent referee review is required before submission.

**Further consequence:** [S20 conditional temporal transport](Posterior-constrained%20temporal%20transport%20bounds.md) constrains T(lambda) by U via a finite conditional transport relaxation, supplying posterior-only lower bounds on added work/activity and a combined K8 outer bound. It does not assert sufficiency or simultaneous realization across rates.

[Parallel interfaces](Parallel%20physical%20interfaces.md) provides S23–S25 and explicit proofs of the two S18/S20 review gaps. Serial equivalence need not preserve joint one-time tasks after fan-out.
