# Track I frontier audit and coupling-constrained physical optimality

**Audited revision:** b96388b4339e7d421922b7868f9a72dd9d6570ac (29 November 2026). Scope: stationary autonomous finite-state inputs, finite bipartite jump devices, one bath, resolved reciprocal channels, ideal preparation/readout/source boundary. Existing results below were reconstructed independently of their author. New results are proved here and checked numerically by their author; separate referee and novelty review remain necessary.

## 1. Posterior-ensemble theorem: independent reconstruction (K8)

Let Q be an irreducible input generator (row convention) with stationary law pi; U[x,i]=w_i p_i(x) specifies the indexed joint mass of input and output. Remove zero-weight columns. Every other column is strictly positive: irreducible autonomous input paths propagate mass while the device stays fixed. Define d[x,i]=(U[:,i]^T Q)_x, V=sum |d[x,i]| and ell=-sum d[x,i] log(p_i(x)/pi[x]). Device net outflow must equal d. The device second law gives W/theta=ell+sigma_Z; W counts signal-switch and resolved auxiliary work, excluding maintenance of the autonomous signal. For nonreversible Q this is not the total joint entropy production including the input.

For each unordered resolved device channel let f,g be the stationary directed fluxes, j=f-g, a=f+g. J=sum |j|>=V/2 by divergence balance. Jensen applied to 2s atanh(s) with traffic weights gives sigma_Z>=2J atanh(J/A_actual). Thus for informative ensembles, finite work requires V<2A, and the minimum at activity budget A is bounded below by

    W_min/theta = ell + V atanh(V/(2A)).

**Converse:** at each x, transport j_ij=d[x,i](-d[x,j])/S_x from positive d to negative d, with S_x=sum_i max(d[x,i],0); no edges when S_x=0. Put z=V/(2A), L=atanh(z), f=j(1/z+1)/2, g=j(1/z-1)/2. Divide by the respective stationary joint masses to obtain rates. This realizes the prescribed stationary law, activity A and sigma_Z=VL. The energies

    E(x,i)/theta = -log U[x,i] + L sign(d[x,i])

give exactly the required forward/reverse log-rate ratios even on cyclic transport supports. Hence the bound is attained passively. Greedy transport also gives a forest. V=0 implies all posteriors equal pi and the zero-work zero-activity device suffices (exact positive activity can require an independent reversible auxiliary).

**Irreducibility:** equality forces currents to go directly from positive to negative divergence and every positive-traffic edge to have the same positive current/traffic ratio. The union support must therefore lie in the compatibility graph (opposite signs for at least one x). Product transport realizes that whole graph. Joint irreducibility is equivalent to its connectedness, since the input is autonomous and irreducible. If disconnected, add zero-current bridges at one x joining components as a tree and reduce the main traffic by the added bridge traffic. Energy offsets can make the bridges passive; the joint law and A are unchanged, and work tends to the bound from above. No uniform mixing-time result follows.

**Coarsening and compression:** ell(p) is strictly convex on interior posteriors by the relative-entropy perspective phi(s,t)=s log(s/t)-s+t: equality under merging requires identical ratios on every input edge, hence identical normalized posteriors. V is convex by the norm. Coarsening cannot increase the optimal modeled work and strictly reduces it when distinct posteriors merge. Action or action-tuple coarsening preserves the selected Bayes risks; the LP over original posterior weights with prior, V and K risk equalities has an extreme optimum supported on at most d+K+1 states. These are one-time decision guarantees, not temporal or complete resource equivalences.

**Finite-action optimization:** the joint action mass polytope is compact, the loss constraints linear, ell and V convex; V atanh(V/(2A)) is convex nondecreasing in V and extended by infinity at V>=2A. With the closed relative-entropy perspective at zero, the objective is lower semicontinuous. Therefore every finite infimum is attained for the prepared class (discard zero columns), a stronger existence statement than just equality of infima. Irreducible attainment still needs the stated compatibility/slack conditions. The joint work/activity/exit-cap stationary flow program is convex and exact for the driven-allowed class; aggregation uses log-sum and cannot increase resources. Its symmetric multiclass reduction to mismatch-to-match edges is sound, subject to the correction below.

**Rate-only refinement:** for positive U and uniform cap K>0, any finite-work realization needs d[x,i]<K U[x,i] at every positive-divergence vertex. Conversely, if these inequalities hold, greedy forest transport with sufficiently small positive reverse traffic realizes U passively within K; at sinks the outward traffic can be arbitrarily small. With an activity cap A>0, also require V<2A for informative U; the same small reverse traffic meets both caps. Thus the rate-only LP infimum is unchanged by requiring passivity: a feasible LP mass obeys d_+<=K U, and mixing slightly with pi[x]/L gives positive columns and strict slack wherever d>0. The passive construction approaches its loss. This does not show that the work-minimizing rate-cap flow problem is always passive. Uninformative U and K=0 admit frozen independent actions.

## 2. Correction: symmetric multiclass joint rate/activity frontier

The reverse-flux formula B in Tracking and activity frontiers was correct, but its stated activity feasibility threshold had an extra factor of two. There are d(d-1) mismatch-to-match edges with net j=kt/d and activity j+2B on each. Consequently

    B>0 iff A>k(d-1)t and K>dk t/(1-t)

for 0<t<1, not A>2k(d-1)t. Example d=3,k=1,t=1/2,A=1.5,K=10: B=1/24, activity=1.5, W/theta=log(20)=2.995732..., finite passive rates. The previous threshold would incorrectly exclude this case. The frontier formula is unchanged. The adjacent large-alphabet asymptotics concern work/activity without an additional binding rate cap.

## 3. New exact passive frontier: bounded physical input-energy modulation

Use the frozen symmetric telegraph with flip rate r/2, theta=k_B T, b=W/(r theta), C=E[m²], v=E|m|, m=E[X|Z]. Impose the same physical coupling constraint on both classes:

    g(i)=[E(i,-1)-E(i,+1)]/theta,   osc_i g(i)<=delta.

This bounds signal-energy modulation, not the absolute state energy span or barriers. Passive devices prohibit auxiliary transition work; driven devices may use it. Allow prepared stationary mixtures and finite rates. Preparation, gates, source generation and readout remain uncharged.

**Theorem:** for finite b_budget>=0, A>0, delta>=0, the passive achievable (C,v) region is exactly (0,0) plus

    0<C<v<=sqrt(C),   rv<2A,
    H(C,v;A)=atanh(C/v)+atanh(rv/(2A)),
    v H<=b_budget,   4 H<=delta.

For A=0 only (0,0) is possible. For MSE minimize 1-C over the region; for classification minimize (1-v)/2. The classification optimum uses C=v² (direct bit).

*Necessity.* K2 gives b>=vH. All passive work enters through input flips, so b=(1/2)sum_i P(i)m_i g(i). Since E m=0, subtract the midpoint of g's range to obtain b<=delta v/4. Combine. The strict domain follows from finite rates, |m|<1 and traffic balance.

*Sufficiency.* Put a=C/v, p=v²/C, z=rv/(2A), eta=(a+z)/(1+az), gamma=ra/(eta-a). Prepare an idle branch with probability 1-p and a direct bit M with probability p, independently of the input. Active rates gamma(1-eta M X)/2 and energy -theta atanh(eta) M X, idle energy zero. Here 0<a<eta<1. The conditional mean magnitude in the active branch is eta gamma/(gamma+r)=a; thus C=pa² and v=pa. Its total activity is A, b=v atanh(eta)=vH, and g spans exactly 4 atanh(eta)=4H. The passive region is attained by at most three states, although necessity held for all finite sizes. At p=1 no idle state is needed. This is ensemble, not pathwise, feasibility.

**Sharp current-target separation:** with freely assignable auxiliary work a driven device can realize any rate tensor at flat energies using w_x(i->j)=theta log(k_x(i->j)/k_x(j->i)) on resolved channels. The same passive-gate rates therefore realize the unrestricted work/activity frontier even at delta=0, with unchanged total work and activity. At fixed finite positive work/activity budgets, let (C*,v*) denote the unrestricted MSE optimum (unique minimizing confidence). The minimum modulation span for passive attainment is delta_crit=4 b_budget/v*. Below it the passive optimum is strictly smaller: singular boundary points at positive C are excluded by finite work, and equality at C* would force v=v* and b=b_budget. This is a genuine physical-interface-dependent separation. Even a tree can need auxiliary work if the energy landscape is prescribed; forest equivalence presupposes free energy reassignment.

**Activity and modulation only (no additional work cap).** For delta>0 set s=tanh(delta/4), q=tanh(delta/8), c=r/(2A). Maximize C=v(s-cv)/(1-scv) over v>=0 with cv<1 and v<=(s-cv)/(1-scv). The derivative in z=cv has sign s-2z+s z² and its interior maximum is z=q. At that point a=q and v=q/c, feasible iff c>=1. Hence for A<=r/2 the exact maximum is (2A/r)q², attained by a gate of active probability 2A/r. For A>r/2 the maximum is v² where v is the unique positive solution of v=(s-cv)/(1-scv); a direct bit attains it. At delta=0 the maximum is zero. As A grows without bound the supremum tends to tanh²(delta/4). These are modeled stationary results, not total implementation-energy limits.

## 4. New quadratic small-modulation bound for every history task

For any passive device under the same modulation cap, even without activity limits, the learning-rate inequality gives b>=E[|m|atanh|m|]>=v atanh(v). Combining with b<=delta v/4 yields

    v<=tanh(delta/4),   b<=(delta/4)tanh(delta/4)<=delta²/16.

The case v=0 follows from the work identity. P2 now gives I(window;Z)<=(1+rh)(delta/4)tanh(delta/4), quadratic in delta rather than linear. D6 gives I(F;Z)<=rh(delta/4)tanh(delta/4) for flip statistics independent of X_t. Information is in nats. For temporal parity the normalized MMSE capacity satisfies, by Pinsker,

    D_h <= 2rh(delta/4)tanh(delta/4)/(1-exp(-2rh)).

At rh=1/2 and delta<=0.009 this is <=delta²/[16(1-e^-1)]<8.4375e-6, since 1-e^-1>0.6. The existing interval-certified flat-energy driven witness P3 has D_h>9.0675e-6 at b=(5/93)log 2 and A=66/31 (r=theta=1). Thus the same witness rigorously separates passive from driven for delta<=0.009 under budgets admitting that witness, instead of the previous sufficient range delta<1e-7. This is a conservative bound, not the exact history frontier. The witness certificate is inherited, not rerun here.

## 5. Related audit findings and evidence

- T1, K2–K7: reconstructed the work, traffic and gate arguments; no new error found. The existing gate is passive, so binary current-target joint work/activity passive sufficiency already follows. Irreducibility and finite-time costs remain separate.
- P1: applies to one resolved reciprocal channel per edge, or a multigraph with zero affinities including parallel-channel cycles. Aggregated tree rates can hide dissipative cycles. Energy reassignment must be admissible.
- P2: the chain-rule and conditional-history path-KL argument reconstruct for the stationary reversible telegraph with autonomous input; not a universal device-only entropy bound for nonreversible inputs. Bo et al. (2015) remains the prior-art credit.
- K8: general posterior transport, compatibility, coarsening/compression and finite-action program independently reconstructed; rate-cap flow and symmetric reduction reviewed. Not every asymmetric special case, asymptotic or numeric claim was re-audited.
- R1–R7, M1–M3, D1–D6: full proof audits and rerunning existing certificates are outside this session. Retention A/B/C remain open; P5 supplies lower bounds, not class optimality. No upgrade merely from a numerical check.

**Numerical verification:** node 04_Experiments/track_i_frontier_audit.js, no dependencies. Independently constructed joint generators: 120 positive ensembles with generally nonreversible 2–5-state inputs, 160 prepared gates with explicit modulation, 1 rate-cap regression. 281/281 passed; maximum scaled absolute residual 7.68e-15. Gates checked against prescribed stationary mixtures, not a unique stationary solver. Floating-point checks, not proofs or certificates.

**Prior art:** Dechant (2022), [Minimum entropy production, detailed balance and Wasserstein distance for continuous-time Markov processes](https://doi.org/10.1088/1751-8121/ac4ac0), [arXiv:2110.01141](https://arxiv.org/abs/2110.01141), and [author presentation slide 10](https://www.gakushuin.ac.jp/~881791/spm/2022/files/Dechant.pdf): fixed-activity entropy minimum for prescribed probability evolution is 2 A_min atanh(A_min/A), with conservative attainment. This is directly the device-current term of K8 for complete transport, A_min=V/2. The posterior-ensemble problem adds the signal-induced learning term and task constraints; do not claim the traffic bound or conservative construction itself as new. Abstract and presentation checked; full-text comparison still needed. [Hasegawa 2026](https://arxiv.org/abs/2610.26617) is related decision-theoretic work; abstract checked, not equivalent by inspection. [Bo et al. 2015](https://arxiv.org/abs/1408.5128) supplies conditional-history bound. No novelty claim.

## 6. Next proof obligations

Separate referee for new results in §§1,3,4, including the activity/modulation formula and passive rate-only refinement. Read Dechant in full; check exact overlap of posterior/coupling frontiers. Extend physical coupling constraints to general finite-state input energy families; investigate sharp history-task dependence. Preserve complete source, control, preparation, readout and reuse costs as separate open resources. The unrestricted nonlinear retention conjecture is not a prerequisite to these advances.

**Subsequent proof closure:** [Posterior frontier proof closure](Posterior%20frontier%20proof%20closure.md) supplies the boundary proofs, reproduces the inherited I3 witness using independent exact-rational uniformization, and maps K8 to Dechant's primary text §§IV–V. It also derives the fixed-graph specialization. This is author proof closure, not an independent audit upgrade.
