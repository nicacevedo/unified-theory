# Quantitative controlled-memory frontier: two strengthened converses

22 December 2026. This follow-through consolidates the earlier restricted Markov toggle results and develops two necessary conditions. All statements are for finite reversible roots, deterministic prescribed common commands, fixed logical partition, equilibrium-conditional preparations, and the declared reversible rate-control convention. No controller cost or hardware feasibility is implied.

## 1. Optimized common-reference path relative entropy

Assume three states, A singleton, B two states, two positive independently gated cross conductances, common prescribed visible field, and any common multiplier of the internal B edge. The common-cross-gate reference lies in the established three-state no-go class: under fair input its wrong-endpoint probability is at least 1/2. The actual worst-case error is <=epsilon<1/2. Include the initial logical input label in both path laws (same fair prior and same conditional state law), so the wrong-endpoint event is a single measurable event.

Let Q(t) be actual, Q0(t) reference; all channels retain their common support, finite integrable rates and bounded gate ratios. If a base edge is absent, omit it. Define phi(s)=1-s+s ln s. The path log-likelihood ratio, obtained by summing jump log rate ratios and integrating escape-rate differences, gives

    KL(P0 || P) = E0 integral sum_{j != X_t} q_{X_t j} phi(q0_{X_t j}/q_{X_t j}) dt.

This formula is standard (Kaiser, Jack and Zimmer, J Stat Phys 170, 1019–1050 (2018), Appendix A, DOI 10.1007/s10955-018-1986-0). It is a statistical discrimination cost, not thermodynamic entropy production.

Let R>=1 bound the ratio of the two independent gate multipliers (both directions). For R>1 choose

    b=exp(1-ln R/(R-1)),     g0=b min(g1,g2).

Then 1<=b<=R and every actual-to-reference comparison q0/q on cross edges lies in [b/R,b]. Other rates are identical. Phi is convex and phi(b)=phi(b/R): equality follows by solving ln b=1-ln R/(R-1). Therefore this b minimizes the maximum endpoint phi among common multiplicative gate choices in that interval. It is not claimed optimal among all possible reference processes or a globally sharp toggle lower bound. If R=1 take b=1 and use the original no-go.

Let K(t) be maximum actual escape rate and K its supremum. Then KL(P0||P)<=phi(b) integral K(t)dt<=KT phi(b). Applying data processing to the wrong-endpoint event gives KL(P0||P)>=d(e0||e), where d is binary KL, e0>=1/2 and e<=epsilon. Since d(p||q) increases in p and decreases in q for p>q, this is >=d(1/2||epsilon)=.5 ln[1/(4 epsilon(1-epsilon))]. Hence

    KT phi(exp(1-ln R/(R-1))) >= .5 ln[1/(4 epsilon(1-epsilon))].    (G-KL)

A more informative schedule-specific form uses R(t) and integrates K(t) phi(b(R(t))) with the time-local common reference. At R=1 set b=1. The reference remains admissible because its common multiplier can vary with time. For finite piecewise-constant schedules all likelihood formulas are elementary; measurable bounded/integrable extensions require the usual nonexplosion and common-support assumptions.

At epsilon=.005 and KT=20, G-KL requires R between 2.4923 and 2.4924 or greater (root bracket); original path-domination bound requires R>=1.29913745. The new bound is not pointwise stronger for every parameter choice; use their maximum. As R=1+delta tends to 1, b=1+delta/2+O(delta^2) and phi(b)=delta^2/8+O(delta^3). For fixed target epsilon and growing KT, any feasible sequence with R->1 therefore needs R-1 at least of order (KT)^(-1/2). The existing path-domination obstruction gives only an inverse-KT order. No sufficient construction attaining this scaling is known.

Rechecked by exact rational log/exp interval arithmetic, certified root bracket, and 12 separately generated rational schedules testing the per-row relative entropy envelope and data-processed endpoint Bernoulli KL. This is a separate analytical derivation plus finite checks, not human peer review or exhaustive originality clearance.

## 2. New concentration-sensitive kinetic bound for singleton block

For any finite reversible base root with A={a}, B all remaining states, and fixed symmetric reactivities (no independent gates), define

    k_a=sum_{i in B} q_ai,
    k_i=q_ia, k_max=max_{i in B} k_i,
    r=pi_A/pi_B,
    chi=k_max/(r k_a)>=1.

Assume k_a>0, equal hold/toggle horizon T, K bounds all escape rates of both commands, base hold path failure <=epsilon_h, toggle worst-case logical error <=epsilon_t, equilibrium-conditional B preparation. Let ell_h=-ln(1-epsilon_h), ell_t=ln(1/epsilon_t), and m(t)=exp(v(t)/2). Under reflection, A-survival is exactly exp(-k_a integral m dt). The reflected B chain is stationary under its equilibrium-conditional preparation, with mean exit r k_a by detailed balance. Jensen gives B no-crossing probability >=exp(-r k_a integral 1/m dt). Logical success requires a crossing, so

    integral m dt >= ell_t/k_a,
    integral 1/m dt >= ell_t/(r k_a),
    k_a T <= ell_h       (singleton hold).

By the actual exit cap, m<=A0=K/k_a and 1/m<=B0=K/k_max. For any 1/B0<=m<=A0,

    m/A0 + 1/(m B0) <= 1+1/(A0 B0)

by convexity (maximum at endpoints). Integrating, combining the crossing constraints, and multiplying by K gives

    ell_t(1+chi) <= KT + T k_a k_max/K <= KT+ell_h,

since k_max<=K during base hold. Therefore

    KT >= ell_t (1+chi) - ell_h.       (CT-CONC)

With field amplitude M the stronger unsimplified inequality remains valid using A0=min(K/k_a, exp(M/2)), B0=min(K/k_max, exp(M/2)):

    ell_t/T [1/(k_a A0)+1/(r k_a B0)] <= 1+1/(A0 B0).

Interpretation: concentration of cross-return rates in a rare hidden state incurs a kinetic penalty, even if equilibrium-average return is small. This is a lower bound for fixed base root/partition (or a family with known lower bound on chi), not an architecture-universal lower bound forcing chi to diverge with accuracy; low-chi designs may evade this strengthened inequality. It holds for any singleton-block order, and does not apply to independent barrier control, within-block modulation, feedback, or helpful context loading. No claim of sharpness.

For the four-state rounded witness in the preceding audit, balanced A/B weights give k_a=8.85929768e-6, k_max=11.5642148613, chi=1,305,319.59519. At common tolerances .005, CT-CONC gives KT>=6,916,002.7734. This is over 650,000 times the elementary 10.5866 bound, but the witness still has KT=1.08967174023e14 (about 1.58e7 times this witness-specific lower bound). The new calculation isolates a source of extreme kinetics; it does NOT prove any four-state realization must have this concentration, or that the remaining gap is unavoidable. Exact rational parameters and interval logarithms verify the displayed lower bound.

## 3. Consolidate earlier field/hold constraints (not new)

Conversation A, Computational resource frontiers §2, already proves for fixed symmetric reactivities and matched horizons the Jensen bound L=ln(1/epsilon_t)/[-ln(1-epsilon_h)], when L>1:
    sup v>=2 ln L; inf v<=-2 ln L; M>=2 ln L; cyclic Var(v)>=8 ln L.
For singleton A and conditional equilibrium B, cosh(M/2)>=(1+pi_B/pi_A)L/2 (equal horizons). Balanced case gives M>=2 arcosh L. At .005 for both errors: M>=13.9264 generally, >=15.3127 for balanced singleton; variation>=55.7056. Variation is not work. Retain the December 22 joint bound KT(1-exp(-M/2))>=2 ln((1-epsilon_h)/epsilon_t) as compatible, and take the maximum of applicable constraints. No recollection of earlier results as new theorems.

## 4. Scope and next gate

The constructive four-state point and independently gated three-state witness are inherited and rational-certified; no new lower-kinetic toggle has been proved in this round. The new gate and concentration converses strengthen necessity and identify targeted hypotheses: can a reliable four-state fixed-reactivity architecture keep chi bounded or scale it more mildly as error decreases? Can a three-state gated mechanism approach the relative-entropy contrast scaling? A physical frontier should price state and controller complexity, field variation and slew, barrier work, rates, time, preparation, readout and reuse. None of these statistical lower bounds alone prices the control apparatus. Prior work on Markov hidden-state space/time (Wolpert, Kolchinsky, Owen, 2019) and restricted thermodynamic control must be compared theorem by theorem; no claim of external priority.
