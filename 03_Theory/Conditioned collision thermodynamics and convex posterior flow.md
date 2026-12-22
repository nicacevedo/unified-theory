# Literature-driven extensions: conditioned collision thermodynamics and convex posterior flow

2 December 2026. Author deductions motivated by primary-text follow-up, not independently refereed. Baseline 4ee88a1. Established tools: Strasberg et al. PRX 7,021003 (2017), §IV.B Eqs 90,103–107; Petkov Hexagon 2611.00656v1 §3 call functions; convex perspectives and data processing. No claim of novelty for those ingredients.

## 1. Physical accounting of a Poisson collision

The reciprocal pulse model charges resolved CTMC medium heat; that is a declared local-detailed-balance implementation, not a thermodynamic identity for any external logical map. Strasberg et al. derive the effective Poisson interaction generator L0+f(J-I) and explicitly include the free energy of the units and switching work. Their Eq 107 already contains the relative entropy of the arrival state relative to the current state. The following conditioned classical version shows why our main pulse converse can survive a different, precisely charged external implementation.

Finite autonomous irreducible source X, stationary prior pi, source generator Q, memory M with fixed source-independent energies E_i, source-independent reciprocal background W (may be driven, with resolved LDB heat). Assume exogenous independent Poisson attempts f, fixed finite sensor O(x,o). At a pulse an observation o is available, and an incoming finite unit with law k_o is freshly prepared, independent of M conditional on x,o. Its energy spectrum is fixed during that collision (may depend on o). A bijection of the joint memory/unit labels, chosen by o, is performed without heat exchange; its external work is the exact joint energy change. It leaves source and mark unchanged. Outgoing units leave, no additional retained side information or persistent controller memory. No credit for recovering cross-correlations between an outgoing unit and M; allow even the generous credit of its marginal free energy conditional on x,o. Charge positive acquisition cost f E_s plus all background driving, collision work and net conditional unit free energy consumption. Additional actual sensor/control/clock preparation and switching costs must be covered by E_s or added; not assumed universally bounded. This is an ideal externally clocked repeated-interaction model, not an autonomous microscopic realization or a joint hardware-size bound.

Write q_x=Pr(M=.|X=x), q'_(xo)=q_x K_o for the collision-induced stochastic update, a_(xo) for the outgoing unit marginal, weights w_(xo)=pi_x O(x,o). Because the map is a bijection and initial distributions are conditionally product, the exact discrete conditional entropy identity is

    H(q'_(xo))-H(q_x)+H(a_(xo))-H(k_o)=I_(xo)(M':unit')>=0.

Let U be stationary joint source/memory law and J postattempt joint law as before. Delete zero-mass memory labels; q_x positive on remaining support by irreducibility of the source. The continuous-time pulse contribution to joint Shannon entropy is

    Sdot_p = f sum_(x,o) w_(xo) [H(q'_(xo))-H(q_x)+D(q'_(xo)||q_x)].

Indeed entropy derivative is -sum (q'-q)ln q; source marginal is unchanged. Source entropy contribution is ell(U)>=0 (contraction of joint relative entropy to product under autonomous Q), and background entropy contribution Sdot_W has sigma_W=Sdot_W+Qout_W/theta>=0. Stationarity gives ell+Sdot_W+Sdot_p=0.

Let P_coll be net resource consumption excluding acquisition: background work + collision external work + f sum w [F(k_o)-F(a_(xo))], with F=mean energy -theta H. At stationarity mean memory energy is fixed, source flips do not change E_i, so by energy balance total work minus net unit energy uptake equals heat rejected to the background bath. Hence

    P_coll/theta = Qout_W/theta + f sum w [H(a_(xo))-H(k_o)]
                 = ell(U)+sigma_W+f sum w [D(q'_(xo)||q_x)+I_(xo)(M':unit')]
                 >= f D(J||U) >= f D(u||p).

Last two inequalities are joint convexity/log-sum and marginal contraction. Conditional outgoing-unit credit is optimistic; accounting that discards outgoing units or cannot condition on the hidden source only increases the required preparation resource under this model. This statement excludes recovery of cross-correlations or extra feedback resources. This is a conditioned application of Strasberg's established result, not a new general second law.

Consequently every earlier upper argument relying only on the exact stationary age mixture, source-independent W, and f D(u||p)<=P_m/theta holds also with P_coll in place of P_m, even when the effective pulse kernel lacks reciprocal support. In particular the sharp multitask region, fixed K scalar-mode partition converse and rate-capped region upper bounds extend within this specific physical cost boundary. We do not infer that a microscopic cycle affinity bound can be read from the effective collision generator. If constraints are on its abstract rate ratios, that is another declared constraint, not a physical heat bound.

## 2. Matching realization for the sharp coefficient theorems

The earlier reciprocal rare-stage construction has a tree background (blank plus two or more chains), and its source-independent rates are detailed balanced with a fixed-for-each-f energy landscape. Choose E_0=0, E_last=theta ln(d_last/(f delta)) on each chain and E_j=E_(j+1)+theta ln(1/delta) at internal edges. Use units with identical spectrum and incoming law equal to the original reset row k_o (strictly positive at fixed regularization delta). Swap memory and unit. The swap conserves total bare energy, has no net switching energy in the ideal protocol, and produces exactly the original effective reset kernel. No hidden persistent state is supplied. Thermal background has no driving work.

Prepare each unit from its Gibbs law mu_i proportional to exp(-E_i/theta), at ideal reversible preparation cost theta D(k_o||mu); discard the outgoing unit into a bath with no credit. This is an upper bound in an ideal quasistatic preparation model; need not be an attainable finite-duration preparation with a uniform microscopic rate cap. A stream may be prepared externally, and its hardware/latency are not counted as memory labels. At fixed finite stage rates, delta>0 and acceptance parameters, mu_i=Theta(f) on each rare stage and mu_0=1-O(f). Thus

    D(k_o||mu)=k_o(R) ln(r0/f)+O(1),
    P_total=f E_s+theta f alpha_delta ln(r0/f)+O(f),

where alpha_delta=sum_o rho_o k_o(R) and rho_o=sum_x pi_x O(x,o). All O(1) constants are fixed at this limit step. Same stationary law and rare-stage posterior coefficients as prior construction. Use exactly the previous ordered limits (choose finite design, small positive delta, then sufficiently small f; let design tolerance tend to zero last). Positive acquisition floor and continuity in f supply arbitrary small budgets as before. Consequently the earlier sharp multitask, finite-K scalar-mode and kinetic coefficient lower bounds hold under this ideal fully priced unit-preparation boundary as well. This is a physical realization argument for the leading coefficients, not a claim that all collision protocols are free, autonomous, or realizable at finite interaction duration. External sensor/clock/mark cost must be bounded per attempt or explicitly included. Fixed positive overhead per attempt does not alter leading f ln(1/f); a growing overhead could.

For the bounded-local-bias ladder with E_i=theta A i and thermal background W, the observation-conditioned swap of 0 and m requires net work f theta A m J exactly, because its signed change in memory energy is theta A m per upward swap. Background releases this heat. This is the same cycle work previously computed from the stationary currents, not an additional leading cost to be double counted. The physical work of the swap is not capped by A merely because the abstract swap kernel is symmetric. For the global-affinity theorem, the effective cycle graph and real microscopic driving must be distinguished. This is why the extension is confined to the coefficient results above unless a more detailed cap is stated.

## 3. A finite-frequency convex task constraint

Petkov's rare-switching discrete-time posterior-covering argument uses convex call functions and Jensen contraction. Here is a continuous-time analog applicable to all pulse architectures, useful for finite-power outer relaxations.

For any differentiable convex posterior benefit g, let V(U)=sum_i p_i g(nu_i), nu_i=Pr(X=.|M=i). Its perspective is convex in joint columns. For arbitrary source-independent W, the instantaneous contribution to V from W is nonpositive by stochastic garbling. Pulse directional derivative is <= f[V(J)-V(U)] by convexity; by postprocessing, V(J)<=E[g(nu_(M,O))], with nu_(M,O) the Bayesian update before applying K_o. Source contribution is sum_i p_i grad g(nu_i) dot (nu_i Q). Thus stationarity implies

    -sum_i p_i grad g(nu_i) dot(nu_i Q)
         <= f [E g(nu_(M,O))-E g(nu_M)].

No claim the left side is nonnegative for every g and arbitrary Q. For scalar real eigenmode m_i=E[h(X)|M=i], Qh=-rh, it becomes r sum p_i m_i g'(m_i). For g(m)=(m-t)_+ use a subgradient equal to 1 on m>t and 0 otherwise; the same perspective inequality and stationary linear flux balance prove the threshold version including ties,

    r sum_(m_i>t) p_i m_i <= f [ E(m_(M,O)-t)_+ - E(m_M-t)_+ ].

These are finite-frequency necessary conditions, topology-independent, complementary to the stronger previous cuts that retain u(S) and price rare-arrival mass. For fair binary symmetric observation of alignment eta, m_(i,o)=(m_i+o eta)/(1+o eta m_i), with probability (1+o eta m_i)/2. The g=m² inequality gives

    2r C <= f E[eta² (1-m_M²)²/(1-eta² m_M²)]
           <= f eta²(1-C),
    C <= f eta²/(2r+f eta²).

At perfect observations the last bound is the freely available latest-age score; no general physical equality claim. At eta<1, useful as an all-f sensor-aware outer bound without a rate or memory cap. This is a direct deduction, likely connected to known filtering moment identities, not a novelty claim. Can intersect with thermodynamic and mass-cut bounds; does not solve exact finite-power optimization.

## 4. Evidence and next gates

Executed local checks: 48 exact rational stationary binary models (varied state count, rate, noise, pulse kernels), every tested convex square/threshold inequality passed, including thresholds equal to actual posterior values. 24 rational full stationary models with random reversible permutations on memory x unit, exact energy bookkeeping and marginal identities, floating entropy/log inequalities; all passed. Analytical derivations above are the evidence for generality. No independent referee or experimental implementation. Test script check_collision_review.py accompanies the note. Review the conditional resource accounting carefully, especially possible free recovery of correlations or timing cost, before changing manuscript claims. 
