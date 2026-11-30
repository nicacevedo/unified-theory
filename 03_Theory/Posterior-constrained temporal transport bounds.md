# Posterior-constrained temporal transport bounds

**30 November 2026 UTC.** A final consequence of S16, bridging its exact composition rule and the K8 posterior frontier. Same stationary autonomous finite input and strictly positive thermal refresh interface, with modeled mean net work and resolved activity. This is an outer relaxation of physical realizability, not a new exact characterization of all dynamical realizations.

## 1. Conditional coupling constraint (S20)

Let U[x,i]=Pr(X_t=x,Z_t=i), pi the input marginal, and let S be an independent exponential age of parameter lambda. Define

    V=lambda(lambda I-Q_X^T)^(-1) U.

By autonomous input evolution, V[x,i]=Pr(X_t=x,Z_(t-S)=i). The three-way joint mass Gamma_x[i,j]=Pr(X_t=x,Z_(t-S)=i,Z_t=j) necessarily satisfies

    Gamma_x>=0, sum_j Gamma_x[i,j]=V[x,i],
    sum_i Gamma_x[i,j]=U[x,j],
    sum_x Gamma_x=T_Z(lambda).

The proof is marginalization and conditional independence of the autonomous future input given its past state. This is a necessary constraint on the oriented temporal transform given the one-time posterior. It uses no assumption that the observable Z is Markovian. Each row of U and V sums to pi_x.

For a positive readout kernel K, set c_ij=KL(K_i||K_j) and b_ij=1-<K_i,K_j>. S16 gives exactly

    W_R/theta=lambda sum_xij Gamma_x[i,j] c_ij,
    A_R=lambda sum_xij Gamma_x[i,j] b_ij.

Consequently the set of pairs of added modeled work/activity achievable at a fixed U is contained in the linear image of a finite product of transportation polytopes. Any nonnegative weighted sum of these two costs has a lower bound from independent finite transportation LPs with costs lambda*(weight_work*c_ij + weight_activity*b_ij), using W_R/theta for work units. Joint resource budgets can be tested by adding two linear inequalities to the common Gamma constraints. Optimizing the two costs separately need not yield one common feasible Gamma.

For upstream memory activity budget A>0, combine with K8:

    W_total/theta >= L(U)+H_A(D(U))
                        +lambda min_Gamma sum_xij Gamma_x[i,j] c_ij.

Here L(U) is the signal learning term ell in K8, D(U)=sum|Q_X^T U|, and H_A(v)=v atanh(v/(2A)) with its extended-value conventions. If instead only total activity is prescribed, introduce an upstream activity variable A_Z>=0, enforce A_Z+lambda sum Gamma b<=A_total and use H_(A_Z)(D(U)) in the objective. This gives a valid lower bound for any fixed U; optimization over U subject to final task constraints U_R=VK gives an outer relaxation of the full design problem. The K8 traffic term is a convex perspective jointly in (D,A_Z) and nondecreasing in D on its finite domain. Final finite-action loss constraints are linear after specifying the decoder or enumerating it; arbitrary posterior score constraints need not be convex. No global convexity claim for arbitrary tasks is made.

The bounds count the base memory work and the added readout work only once. They apply to the declared direct physical interface, not to an unmodeled measurement or controller. If extra technology constraints prohibit the K8 optimal upstream realization, the lower bound remains valid but may loosen. The relaxation may admit Gamma that cannot arise at any finite rate from a stationary Markov device; it need not be tight. It is not a complete characterization of the joint (U,T,W,A) frontier.

## 2. Simpler corollaries

Since Gamma_x couples the two conditional distributions, its off-diagonal mass is at least their total variation times pi_x. Thus

    1-trace(T_Z(lambda)) >= TV(U,V).

For the symmetric noisy-copy kernel on m symbols with beta in [0,1), g_R=log[(1+(m-1)beta)/(1-beta)], S14 yields

    W_R/theta >= lambda beta g_R TV(U,V),
    A_R >= lambda[(1-1/m)(1-beta^2)+beta^2 TV(U,V)].

The activity term includes thermal readout jumps even if the upstream symbol never changes. This gives a universal model-specific bound expressed entirely in one-time statistics, even though the exact cost is not determined by them.

A second lower bound for arbitrary positive K follows by the log-sum inequality applied to the conditional mixture over i,j: for each x with pi_x>0, the two mixtures of K rows with weights Gamma_x/pi_x have marginals (VK)[x,:]/pi_x and (UK)[x,:]/pi_x. Joint convexity of KL gives

    W_R/theta >= lambda KL(VK || UK),

where the KL is over the entire labeled input/readout joint mass. The old/new redraw distributions also yield A_R>=lambda TV(VK,UK), by the coupling inequality for their change probability. The latter is often weak because null input changes do not eliminate thermal noise. These bounds do not require equilibrium or reversible input dynamics.

## 3. Exact strict-gap example

Take a symmetric binary telegraph flipping at rate 1/2, and a direct memory bit with correction rate 5/2 and reverse rate 1/2. The stationary joint mass U has diagonal entries 3/8 and off-diagonal 1/8. At lambda=2,

    V=[[1/3,1/6],[1/6,1/3]],
    T=[[23/60,7/60],[7/60,23/60]].

Then TV(U,V)=1/12 < 7/30=1-trace(T). For the symmetric kernel K with diagonal 3/4 and off-diagonal 1/4 (beta=1/2), the actual added activity is 13/15, whereas the posterior-based activity lower bound is 19/24. The symmetric-copy work lower bound is (ln 3)/12 versus actual (7 ln 3)/30. This does not disprove tightness over all upstream generators with that U; it demonstrates strictness for this concrete realization. The exact rational verification constructs the full four-state generator, computes its resolvent and the conditional Gamma, and checks all margins and inequalities.

## 4. Consequence for the research direction

The exact posterior frontier, exact interface composition, and new necessary temporal-transport constraints now provide a rigorous sandwich for design: an outer lower relaxation and achievable physically specified generators. An exact general joint realization theorem remains open, particularly for multiple refresh rates, rate caps, communication and feedback. This is a substantive obstacle: separately feasible couplings at different ages need not originate from one common continuous-time process. Further claims require either a justified realization class or new constraints coupling the time statistics. The elementary coupling and KL tools are established mathematics; this application is a restricted model-specific deduction, not a novelty claim. Separate referee needed.

**Stronger dynamical constraint:** [S21–S22](Joint%20posterior-dynamical%20design.md) adds tag-resolved stationary flow balances, exact shared-rate factorization in the fully observed finite class, and a strictly stronger rate-cap lower example. It also solves a binary fixed-posterior/fixed-activity co-design problem, showing upstream minimum work need not minimize total work after observation.
