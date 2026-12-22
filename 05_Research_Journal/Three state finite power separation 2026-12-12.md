# Three-state finite-power separation for two predictive scores — 12 December 2026 (continuation)

Baseline 164347d6003bcc6c21a9fe557fd17631033a9f21; four branch heads checked. This is a targeted continuation of the [previous finite-power sweep](Finite%20power%20sweep%20and%20certified%20memory%20separation%202026-12-12.md), not a new model or independent referee report. Read its proof and exact certificate, the prior sweep script, and the existing pulse-model entropy accounting. The previous certificate is preserved. New exact script: [check_three_state_finite_power.py](../04_Experiments/check_three_state_finite_power.py), blob f0f516d462c55baa9301fdc0f1e1487e6c30cacc, byte-matched to the executed local script. All assertions rational, log bounds by positive atanh series and geometric remainder. No new numbered theorem.

## 1. Sharper two-state converse

Same fair binary telegraph source, memory-only reader, independent Poisson observations, source-independent reciprocal background and mark-resolved reciprocal kernels. Normalize r=theta=1; f>0, B=P/(r theta), s=Es/theta. Two-state marginal rare mass p<=1/2, signed rare mass b=pz>=0 after relabeling the source; z<1 when p>0 and rates finite. Zero p,z or f gives zero benefit. Define c=z/[f(1-z)], t=2c/(1+z). Retain previous stationary necessary inequalities cp<=1/2 and pz<=f/[2(1+f)]. Recall u and v are rare postpulse unsigned and signed masses. From entrance nonnegativity u>=cp and v>=cp. Conditional on Y=+, prepulse rare mass q+=p(1+z), postpulse rare mass u+v>=2cp. The conditional net per-attempt flux j+ into the rare label is at least q+(t-1).

For t>1, forward/reverse conditional probabilities F,R obey F-R=j+ and R<=q+ (a stochastic row has probability at most one). Pulse EP per unit time in the positive layer is (f/2) j+ ln(F/R) >= (f/2) q+(t-1) ln t. If R=0 with j+>0, EP is infinite, hence excluded by finite budget. Other pulse/background partial EP terms are nonnegative. No restriction on reset rows or rate ceilings; if noisy marks, aggregate conditional pulse flow first and use log-sum. At stationarity the sum of all resolved joint edge EP equals total modeled medium heat Pm since joint Shannon entropy is stationary and source flip rates are equal. The source-flip contribution equals

    b/2 [ln((p+b)/(p-b)) + ln((1-p+b)/(1-p-b))]
    >= p z atanh z.

Thus a sharper finite-budget necessary bound is

    Pm/f >= p [ z atanh(z)/f + (1+z)/2 * (t-1) ln(t) * 1{t>1} ].     (A)

This is a different relaxation of the same accounting, not an additional resource charge on top of Pm. Entropy-production decomposition and net-flow inequalities are standard. The usefulness here is combining them with the prior exact two-state entrance constraint. The inequality is uniform over all admissible two-state architectures, not a numerical fit. It need not be tight. It also retains the loss of correlation from source flips, which cannot be omitted at finite f.

## 2. Exact cell proof for squared score and mutual information

For a rectangle f in [fl,fh], z in [zl,zh], put cl=zl/[fh(1-zl)], tl=2cl/(1+zl), D=B/fl-s. Both c,t increase with z and decrease with f. The bracket in (A) is bounded below by

    h = zl atanh(zl)/fh + (1+zl)/2 * (tl-1) ln(tl) * 1{tl>1}

using certified lower logarithms. Obtain p<=q by taking min(1/2,1/(2cl),fh/[2(1+fh)zl],D/h), omitting terms with zero denominator. Then C=pz²/(1-p)<=min(q zh²/(1-q),fh zh/[2(1+fh)(1-q)]). Start 10 octaves covering [B/(1024s), B/s], each divided into 16 rate intervals, and 100 bias intervals. Split any failing cell into four. Small-f tail C<=f/(1+f) <=B/(1024s). For G=I(Y;M) at horizon 0, posterior bias magnitudes are z and pz/(1-p), both <=zh. With Phi(w)=sum_(j>=1) w^(2j)/[2j(2j-1)], the positive series gives G<=C R(zh), where

    R(z)=1/2+z²/12+z⁴/30+z⁶ (0.694-1/2-1/12-1/30).

This uses ln 2<0.694, certified by series, and holds at z=1 by continuity. This is a score-specific bound rather than inferring MI separation from squared-score separation.

At B=1e-4,s=20, 16300 cells visited, max depth 2. Exact assertions prove C<=4.8e-7 and G<=2.53e-7. Displayed max cell bounds 4.788208631229613e-7 and 2.52718024681545e-7; these are not the two-state optima. All endpoints, logs and decisions in the certificate use rational arithmetic. Displayed float values are rounded for readability; safe outward roundings 4.78821e-7,2.52719e-7.

## 3. Two three-state constructions at the same finite budget

Both use blank 0 and rare stages 1,2. W_12=d1, W_21=rev*d1, W_20=d2, W_02=f*leak; remaining off-diagonal entries zero. All charged background edges reciprocal. Source remains autonomous. Pulse heat uses separately resolved reciprocal rate ratios as in the existing model. First witness uses full-support reset kernels, same family as earlier FM1 lower constructions. Second uses symmetric full-support near-swap kernels. No change to acquisition price.

| parameter | reset witness | symmetric-kernel witness |
|---|---:|---:|
| f | 3.026e-6 | 3.33e-6 |
| d1 | 1.86 | 1.858 |
| d2 | 1.047 | 1.053 |
| rev | .024 | .027 |
| leak | .024 | .0264 |
| noise | .0083 | .001 |

Reset rows k-=(1-noise)e0+noise uniform, k+=(1-noise)e1+noise uniform. Second K-=(1-eps)I+eps 11^T/3, K+=(1-eps)S+eps 11^T/3 where S swaps 0 and 1 and fixes 2. Both symmetric kernels have zero modeled pulse medium heat because the reciprocal probabilities are equal; partial pulse EP is not zero. For reset, exact resolvent and full stationarity checked. For symmetric kernels, solve full six-state stationary generator by rational linear algebra; verify positivity, normalization, stationarity. Compute C exactly; lower-bound G with six positive terms of Phi series for every state. Heat upper bound using sign-aware log intervals.

| witness | C displayed | G lower displayed | certified power upper displayed | total effective exit ceiling upper |
|---|---:|---:|---:|---:|
| reset | 4.813189992545167e-7 | 2.550679963037898e-7 | 9.996125287220671e-5 | 1.860003026 |
| symmetric | 5.352525952678006e-7 | 2.8371319283074114e-7 | 9.975783482428209e-5 | 1.85800333 |

Exact reset assertions C>4.8e-7,G>2.54e-7,P<B; symmetric C>5.35e-7,G>2.83e-7,P<B. Both max_i(-W_ii)+f<2. Hence minimal number of memory labels needed to exceed the entire at-most-two-state class is exactly three at this budget, for either score individually (indeed the same witness serves both). Relative to simple rigorous thresholds, symmetric witness achieves >11.45% square and >11.85% MI separation; exact optimum unknown. No claim about positive future horizon MI; squared score multiplies by exp(-2r tau) for any fixed horizon. No claim of strong absolute benefit or general minimum memory requirement across budgets.

Numerical exploration (not a global optimization): differential evolution with seed 12, 2212 evaluations on five logarithmic reset parameters (rev,leak,noise,d1,d2), brent root for f at B. Found C=4.815085459009021e-7, f=3.0271936638646046e-6; rounded parameters then proved above. Also explored deterministic swap/identity kernels for K2,3,4 with and without effective total cap 2 (six searches, 7756 objective calls); K3 best C~5.37627e-7, f~3.3382e-6. Exact symmetric noisy witness deliberately replaces deterministic kernels to ensure full support. The exploratory optimizers are not included in the exact script, which is sufficient to reproduce the proven separation. No new 6000-model sweep or rerun of the prior suite in this pass.

## 4. Critical physical interpretation and prior art

The larger advantage does not show a zero-cost physical switching apparatus. A Poisson jump kernel is a stochastic matrix, not necessarily an implementable finite-time Markov propagator. The symmetric K+ has eigenvalues 1,1-eps,-(1-eps), hence det K+=-(1-eps)^2<0. For an integrable bounded time-dependent generator L(t) on exactly these labels, propagator T(t) solves T'=TL and Jacobi/Liouville gives det T(t)=exp(integral tr L)>0. Even a limit of such propagators cannot have negative determinant. Thus this near-swap is not embeddable even with time-dependent finite-state CTMC control on exactly the same labels. Hidden states, additional resources, or a different physical substrate may be needed. Reset kernels are rank one; they too are not exact finite-time propagators, although a reset to a strictly positive distribution has a straightforward approximate implementation by relaxation, unlike a negative-determinant swap. Neither witness counts pulse implementation time, controller work, ancilla preparation, or peak physical intra-pulse rates. The effective total exit ceiling <2r refers to the autonomous joint jump process only. This limitation is essential for Conversation A's mechanism/interface definition.

Closest specific source comparisons in this pass:
- Horowitz and Esposito (2014), Thermodynamics with Continuous Information Flow, Phys Rev X 4,031015, https://doi.org/10.1103/PhysRevX.4.031015, bipartite entropy decomposition and information flow. Publisher text/references and accessible excerpts inspected, not whole proof audit. (A)'s basic entropy decomposition is established; the potential contribution is the model-specific finite-budget converse and certificate.
- Wolpert, Kolchinsky and Owen (2019), A space–time tradeoff for implementing a function with master equation dynamics, https://doi.org/10.1038/s41467-019-09542-x, publisher abstract and determinant-related indexed correction excerpt. Full publisher page fetch blocked. Hidden states and timesteps for implementing stochastic matrices are direct prior art; determinant obstruction is standard, not novel.
- Strasberg et al. (2017), Quantum and Information Thermodynamics: A Unifying Framework Based on Repeated Interactions, https://doi.org/10.1103/PhysRevX.7.021003, abstract on effective master equations and nonequilibrium free-energy resources, prior repository detailed §IV.B comparison. Separate collision accounting cannot automatically inherit the zero-medium-heat witness.
- Dobrynin–Stroujkova (2026), https://arxiv.org/abs/2611.20248, abstract reconfirmed; different held-observation mechanism and rate-cap questions. Do not conflate their three-state scaling hierarchy with this pulse finite-budget separation.
- Recent https://arxiv.org/abs/2610.00291, When Information Is Not Enough: Accuracy-Constrained Thermodynamic Costs of Binary Classification, abstract only. Controlled finite-time writing, classification vs MI under mobility/operation constraints, not our stationary autonomous prediction. Relevant to score-specific constraints; inspect full text if developing general task comparisons.

No exhaustive originality search or independent review. Do not claim the embedding obstruction, partial EP, or generic resource trade-offs as original. The actual contributions are the tighter finite-budget model-specific converse and two-score rational separation.

## 5. Next decision

FM1(ii) partial gap closes more strongly than before: minimum separating order at this finite budget and MI separation now established. Exact two-state optimum and general joint K/rate/affinity frontiers remain open. Highest value is now comparing the ideal pulse boundary to an independently justified physical finite-duration implementation, and tightening global finite-budget characterization only if it changes that conclusion. Do not devote another round merely to improving percent margins. The relaxed passive-lifting proof, full repository test suite and human originality review were not completed. No merges, changes to A, publication submission, or author contact.
