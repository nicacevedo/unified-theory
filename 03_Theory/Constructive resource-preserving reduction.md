# Constructive resource-preserving reduction of stationary physical devices

30 November 2026. Candidate result connecting the two papers. Standard ingredients: stationary flux aggregation, log-sum inequality, Markov lifting and path relative entropy. No claim that those ingredients are new. See the literature audit for Geiger et al., Hilder–Sharma and Esposito.

## 1. Precise problem and construction

Let a finite stationary bipartite continuous-time Markov chain have states (x,h), autonomous input transitions Q_X(x,y) independent of h, and reciprocal device transitions k_x(h,h'). Let p(x,h)>0 on the retained support; assume finite entropy production. Device work uses the existing K8 boundary (input compensation plus auxiliary work, excluding intrinsic input maintenance), temperature theta=k_B T, and mean resolved device jumps A. Let a=f(h) be a partition independent of x. If there is a physical output label z, require z=g(a) for exact preservation of that label. No feedback from the readout.

Put Ubar(x,a)=sum_{h:f(h)=a} p(x,h), and F_x(a,b)=sum_{h in a,h' in b} p(x,h) k_x(h,h') for a!=b. Define kbar_x(a,b)=F_x(a,b)/Ubar(x,a). Keep Q_X. Summing stationary equations shows the new chain is stationary at Ubar. Reciprocal support follows from microscopic reciprocity. Its output label law U_{X,Z} is identical. If a itself replaces h as the mathematical decision output, the loss may increase; this is a different interface.

The new generator is physically admissible in the ideal driven-allowed class: choose flat energies and antisymmetric auxiliary work theta log(kbar_forward/kbar_reverse) on each reciprocal transition. This is not an implementation on the original hardware. Passivity, restricted interaction topology, energy-span constraints, or costs of constructing the partition need separate checks.

## 2. Resource guarantee

Abar<=A since interblock stationary flows are unchanged and intrablock jumps removed. A uniform microscopic device exit-rate cap is preserved by conditional averaging. For every aggregated unordered edge the log-sum inequality gives
(F-G) log(F/G) <= sum_l (f_l-g_l) log(f_l/g_l).
Thus partial device entropy production sigmabar_Z<=sigma_Z. The input learning term ell=-sum_x,h (Q_X^T p)_{xh} log(p(x,h)/pi_x) also contracts: write it as sum_{x,y,h} pi_x Q_X(x,y) phi(p(x,h)/pi_x,p(y,h)/pi_y), phi(s,t)=s log(s/t)-s+t, and aggregate using joint convexity and homogeneity. K8 identity W/theta=ell+sigma_Z therefore gives Wbar<=W. These are mean resources at the declared boundary, not pathwise energy or actual fabrication costs. Exact equality of observed output laws at all times is NOT implied.

For direct bounded decision loss in [0,1] with full h available originally, the additional Bayes risk from revealing only a is at most E_h TV(p(X|h),p(X|f(h))). Proof: apply the old experiment conditional on a, compare each conditional action risk to its value under the block posterior, and minimize. This includes posterior quantization without any assumption about future observations.

## 3. Computable dynamical error

Write micro i=(x,h), macro c=(x,a), q_{ij} for the full generator, r_{i,b}=sum_{j in macro b}q_{ij}, for b!=c. The aggregate generator has qbar_{cb}=E[r_{i,b}|c]. Define the nonnegative rate
E = sum_i p_i sum_{b!=c(i)} phi(r_{i,b}, qbar_{c(i),b}).
Input contributions vanish because the input is autonomous and the partition does not depend on x. E has units inverse time. For every fixed horizon H>=0,
KL(P_{projected original path[0,H]} || P_{reduced path[0,H]}) <= H E,
TV <= min(1,sqrt(H E/2)).
Both start at the stationary macro law.

Proof: construct an auxiliary lift on the original micro space, initialized at original p. Keep all intrablock rates. For a target macro block b with r_{i,b}>0, multiply all rates from i into b by qbar_{cb}/r_{i,b}; if r_{i,b}=0 and qbar>0 distribute qbar arbitrarily in b. The lift is strongly lumpable and has exactly the reduced macro path law. It need not be stationary microscopically or thermodynamically admissible; it is a proof device only. Whenever an original transition has positive rate, the lift has positive rate (p_i>0). The finite CTMC path likelihood ratio consists of jump log ratios and integrated escape-rate differences. Taking the original stationary expectation gives precisely H E. Project the two path laws, use data processing and Pinsker. The stationary conditional-mean macro rate minimizes this lift-based upper bound among alternative macro rates, since sum_i p_i phi(r_{i,b},q) is minimized at the conditional mean. **Correction (3 December 2026):** it also minimizes the exact forward projected-path KL among homogeneous macro CTMCs initialized at the same stationary macro law (for H>0, unique on positive stationary-mass rows). Indeed expected macro jump counts under the projected stationary law are H Ubar(c) qbar_cb and expected occupation times H Ubar(c); subtracting the two macro likelihood cross-entropies gives KL(P||M_g)−KL(P||M_qbar)=H Σ_c Ubar(c) Σ_(b≠c) φ(qbar_cb,g_cb) whenever finite, with the usual extended-value support convention. This does not imply that qbar minimizes reverse KL or that the projected process is Markov. The correction is due to the [foundations-branch proof](https://github.com/nicacevedo/unified-theory/blob/e0ddeb32ba4c323c18d2a6039502a2b5941f8a9d/03_Theory/Stationary%20contextual%20substitution.md). E=0 iff strong lumpability on the support; exact weak lumpability can occur with E>0.

## 4. Contextual physical substitution

For a common feedforward network of finite positive thermal refresh kernels, independent Poisson clocks and compensated interaction work, condition on clock histories and expand a final query backward to its finitely many distinct root observations. The oldest required root age is a nonnegative random H independent of the root path. Include X_0 in the path segment. By the path bound, stochastic postprocessing and averaging, TV of the final joint task law is at most delta(H)=min(1,sqrt(E E[H]/2)). Consequently every common bounded loss in [0,1] has optimal risk discrepancy <=delta. A direct bank with independent exponential ages lambda_j has E[H]<=sum 1/lambda_j; for identical rates lambda, E[H]=Harmonic(n)/lambda. This is a sufficient, possibly loose bound.

For each reader j, expand the parent tuple at time zero and at an independent exponential age with rate lambda_j; use its own H_j. Its added modeled work discrepancy is at most theta lambda_j log(1/kappa_j) delta(H_j), and added activity discrepancy <=lambda_j delta(H_j), by S16 and the range of row KL/inner-product costs; kappa_j=min positive kernel entry with all rows strictly positive. For a direct single readout H_j has mean 1/lambda_j. For the entire fixed common graph, sum these bounds; the upstream work/activity are no larger, not necessarily equal. The resulting reduced physical device meets original task and resource budgets up to explicit error slack. There is no guarantee of global state-count minimality or of an improved total cost if the downstream error bounds exceed upstream savings.

This gives a constructive bridge: choose a partition by state count, posterior error (if output changes), dynamical residual E and resource savings, then implement its aggregated generator. It is not a universal minimum-size algorithm. Time-dependent control, feedback, nonreciprocal microscopic support, hardware-specific admissibility and equilibrium preparation need further work.

## 5. Checks and limitations

check_literature_bridges.js checks 100 stationary eight-state examples with an unobserved switching rate mode, aggregation to four joint states, partial entropy/activity contraction and 600 pair-resolvent comparisons with the bound. Floating-point checks only. E is a rate, not physical entropy production. The proof is an explicit application of established path-space Markov approximation; novelty could reside in the combined admissible physical replacement and downstream thermodynamic error budget, subject to close prior-art comparison.
