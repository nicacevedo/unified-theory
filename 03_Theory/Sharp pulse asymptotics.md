# Sharp rare-pulse information–power coefficient and anonymous sampling converse

30 November 2026 UTC. Baseline 1efa889. Author proof; independent referee pending. This sharpens the reciprocal-channel pulse model in [Autonomous refresh and pulse access](Autonomous%20refresh%20and%20pulse%20access.md) §3, without changing its accounting assumptions. Also gives a restricted converse for the autonomous lower family's anonymous-sampling mechanism. These are not claims for the held-sensor model or universal computing hardware.

## 1. Sharp optimum over finite reciprocal pulse memories

Use the same fair autonomous telegraph Y (decay r>0), Y-independent finite background generator W, independent Poisson pulse rate f, separately resolved reciprocal pulse kernels K_y, bath energy θ, and total power P_actual=fE_s+P_m, E_s>0. No uniform cap on finite rates or memory size. Fix finite τ≥0 and q=e^(−rτ). Let G*_τ(P) be the supremum of I(Y_(t+τ);M_t), in nats, over this class with P_actual≤P. For any fixed P_ref>0 define

    I_τ = integral_0^∞ Φ(q exp(−rt)) dt
        = (1/r) Σ_{j≥1} q^(2j)/(4j²(2j−1)).

Then

    lim_{P↓0} G*_τ(P) ln(P_ref/P)/P = I_τ/θ.

In particular I_0=(ln 2−π²/24)/r. The ideal (unpriced) age-information response constant is prior art: Gorle and Weissman, arXiv:2610.27737v2, §12.3.1, Eqs. (214)–(219), as documented in the [originality audit](../05_Research_Journal/Scientific%20originality%20audit%202026-12-02.md). The candidate contribution is its equality to the optimized charged-memory coefficient after division by θ, not discovery of the number. The reciprocal constructions require large ln(r/f) relative to affinity, stage-count and acquisition-cost terms. Prior finite-power numerical examples show slow convergence, around L^(-1/2) in the tested family, with very rare f/r (roughly 10^(-9) or smaller in relevant examples); this is not a universal proven onset or rate. No practical finite-budget performance guarantee follows from the limiting equality. This is a supremum asymptotic: for each prescribed coefficient tolerance a fixed finite architecture suffices for all sufficiently small budgets, with rates/affinities permitted to depend on f as specified below. We do not show attainment by one fixed-size architecture of the exact limiting coefficient, or a uniform bound on its size as tolerance tends to zero.

### Upper bound: age-resolved entropy contraction

Use the earlier notation p,b,u,v: stationary unsigned and signed memory laws, postpulse unsigned and signed memory laws. Then |v|≤u, u is a probability, and the resolved pulse-flow log-sum argument yields

    D(u||p) ≤ P_m/(θ f),  P_m≥0.

The exact stationary resolvent identities can be written

    p = integral_0^∞ f exp(−ft) u exp(tW) dt,
    b = integral_0^∞ f exp(−(f+r)t) v exp(tW) dt.

These follow either from last-pulse ages or from p(fI−W)=fu, b((r+f)I−W)=fv. They are valid for arbitrary state-dependent pulse kernels; the Poisson event is independent of the past. In particular ||b||_1≤f/(r+f)≤x=f/r. Write u_t=u exp(tW), p_t=p exp(tW), v_t=v exp(tW). Positivity gives |v_t|≤u_t. Stationarity of p and variation of constants give

    p = exp(−ft) p_t + integral_0^t f exp(−fs) u_s ds,

so p_t≤exp(ft)p entrywise. Also D(u_t||p_t)≤D(u||p).

Put L=ln(1/x)≥32, A={i: |b_i|/p_i>L^(−2)}. Delete zero-mass states. Then p(A)≤x L². For 0≤t≤L/r, p_t(A)≤2x L² because xL≤ln 2. Let h_t=u_t(A), a_t=p_t(A). If A is empty, the high-bias term below vanishes. Otherwise a_t>0 (finite-generator semigroup has positive diagonal), and a_t<1 by the displayed bound. Binary KL contraction and h_2(h)≤h ln(e/h) imply

    D(u_t||p_t) ≥ h_t ln(1/a_t)−h_2(h_t)
                 ≥ h_t ln(h_t/(e a_t)).

For h_t≥L^(−2), the last expression is ≥h_t D_L, where D_L=L−4 ln L−ln 2−1>0. For h_t below that cutoff use the cutoff itself. Therefore uniformly on this interval,

    h_t ≤ L^(−2) + P_m/(θ f D_L).

The low-bias contribution to G_τ=Σ p_i Φ(q b_i/p_i) is at most Φ(q)||b||_1/L²≤Φ(q)x/L², using Φ(q s)≤Φ(q)s². For each i in A apply Jensen to the exact age mixtures defining p_i and b_i; with zero-weight terms omitted,

    p_i Φ(q b_i/p_i)
       ≤ integral_0^∞ f exp(−ft) u_t(i) Φ(q exp(−rt) v_t(i)/u_t(i)) dt
       ≤ integral_0^∞ f exp(−ft) u_t(i) Φ(q exp(−rt)) dt.

Sum over A, use the bound on h_t for t≤L/r and h_t≤1 on the tail. Since Φ(q exp(−rt))≤Φ(q) exp(−2rt),

    G_τ ≤ I_τ P_m/(θ D_L)
           + f[Φ(q)/r+I_τ]/L²
           + f Φ(q) exp(−2L)/(2r).

For P_actual≤P, L≥ℓ=ln(rE_s/P); D_L is increasing for L>4, f≤P/E_s and P_m≤P. Divide by P and multiply by ln(P_ref/P), with ℓ→∞, to obtain limsup≤I_τ/θ. All remainders are uniform in the memory graph/order and W,K_y; no exchange of a fixed-architecture limit and supremum is required.

The positive series for Φ gives the series for I_τ by monotone integration. At q=1, use 1/[4j²(2j−1)]=1/(2j−1)−1/(2j)−1/(4j²), the alternating harmonic series and ζ(2)=π²/6.

### Lower bound: reciprocal age stages approximate ideal information

Use one blank memory state 0 and two sign-labelled chains of m rare states each. For fixed d>0 and 0<δ<1:
- within each sign chain, forward step rate d, reverse δd;
- the final state exits to blank at d, with reverse blank→final rate fδ;
- there are no other background edges.
At a pulse, reset from any memory state to a distribution k_y consisting of probability 1−δ at the first stage with sign y plus probability δ uniformly on all 2m+1 states. Thus K_y has identical strictly positive rows and all resolved pulse edges are reciprocal. Background edges also have finite positive reverse rates. Parameters d,m,δ are fixed while f→0; the f-dependent blank reverse rate is allowed. This is not a one-way finite-affinity clock.

Write R for the rare states, T=W_RR for their f-independent transient subgenerator, c=W_0R/f, u=(k_++k_−)/2, v=(k_+−k_−)/2, α=u(R)>0. Because both chains can exit, −T is invertible. The rare stationary rows satisfy

    p_R(fI−T)=f(u_R+p_0 c),
    b_R((r+f)I−T)=f(v_R+b_0 c).

The inverse matrices have finite limits; hence p_R,b_R=O(f), p_0→1, b_0→0, and

    p_R/f → a=(u_R+c)(−T)^(-1),
    b_R/f → z=v_R(rI−T)^(-1).

In particular G_τ/f→Σ_{i∈R} a_i Φ(q z_i/a_i), with the blank contribution O(f²). All rare a_i are positive. Stationarity of total rare mass gives exact net background flux from rare to blank J=f(α−p(R)). Every such edge has ratio d/(fδ); therefore its total medium power is θ J ln(d/(fδ)). All internal background contributions are O(f) at fixed parameters (finite log rate ratios and rare masses O(f)); all pulse contributions are O(f) since k_y is fixed and strictly positive. It follows that

    P_actual/[θ f ln(r/f)] → α,
    G_τ ln(P_ref/P_actual)/P_actual → Σ a_i Φ(q z_i/a_i)/(θ α).

The same coefficient is a budget lower bound for all sufficiently small P, not just a sequence: P_actual(f) is continuous and tends to zero, positive for f>0 by acquisition, so takes every sufficiently small positive budget on a fixed small interval. Any corresponding f tends to zero because P_actual≥fE_s.

Now let δ↓0 *after* taking the small-f coefficient. Matrix inverses and the displayed continuous expressions converge because the limiting directed chains still have transient subgenerator with diagonal −d; all limiting rare a_i are positive. In this auxiliary limit α→1, a_i=1/(2d), and z_i/a_i=±(d/(d+r))^j at stage j=1,...,m. The coefficient tends to

    (1/(θ d)) Σ_{j=1}^m Φ(q (d/(d+r))^j).

No δ=0 generator is asserted admissible; it is only a continuity calculation for attainable coefficients. For any fixed horizon T_age>0, take m=ceil(d T_age) and let d→∞. Since d ln(1+r/d)→r, this Riemann sum converges to (1/θ) integral_0^(T_age) Φ(q exp(−rt)) dt. Let T_age increase to infinity. Given any tolerance, choose T_age, then finite d,m, then positive δ, then sufficiently small f in this order. Thus liminf≥I_τ/θ. Together with the uniform upper bound this proves the theorem.

Physical reading: the ideal latest perfect sample plus its exact age has G_τ/f→I_τ (no timing cost charged). The reciprocal memory can approach the same useful information per recorded pulse, but creating and removing rare accessible records costs θ ln(1/f) per pulse to leading order. Refining age resolution is not free at finite power: the subleading constants depend on stage count, d, and δ, and no fixed rate/affinity/capacity budget is imposed. The theorem is not a sharp coefficient for held observations, clocks supplied by external protocols, or a prescribed noisy observation accuracy.

## 2. Restricted quadratic coupling converse for anonymous iid samples

The autonomous T2 lower family uses a binary label drawn from a hidden parity tuple; its construction is not a matching general S27 lower bound. In the idealized anonymous iid version, however, quadratic coupling is necessary. This clarifies why merely optimizing that mean estimator is insufficient to close the general linear/quadratic gap.

Let A be uniform on even-parity n-sign tuples, D uniform on odd-parity tuples, B=(A+D)/2. Conditional on a tuple with mean μ, reader j observes an independent uniformly chosen index (index not revealed), passed through a binary symmetric channel with alignment β_j, |β_j|≤β_max<1. Its positive-output probability is p_j=(1+β_j μ)/2. Couple A and D by flipping one uniformly chosen coordinate of A. Every odd tuple has n even predecessors, so D's marginal is uniform. The coupled tuple means differ by exactly 2/n. Conditional on this pair the corresponding product output distributions have Bernoulli probabilities differing by |β_j|/n. The KL inequality D(Ber(p)||Ber(q))≤(p−q)²/[q(1−q)] and q(1−q)≥(1−β_max²)/4 yield

    D(U_A||U_D) ≤ 4 Σ β_j²/[n²(1−β_max²)],

by convexity (or log-sum after adjoining the coupled pair) and product KL additivity. Pinsker and U_B=(U_A+U_D)/2 then give

    TV(U_A,U_B) ≤ sqrt(B_c/[2n²(1−β_max²)]), B_c=Σ β_j².

For fixed β_max and fixed positive TV separation this requires B_c=Ω(n²). The earlier sample-mean rounding argument gives O(n²) with constant β and iid samples, so the order matches in this anonymous iid subclass. For odd n with independent fair X, observe the tuple masked by X; conditional on X the even/odd roles swap, whereas B is unchanged. The same inequality bounds TV of the labelled joint distributions and hence the risk gap for fair binary classification. This converse does not apply to temporally correlated phase paths (those correlations can provide additional information), visible sample indices, arbitrary hidden processes, or adaptive readers. In particular it does not prove a quadratic lower bound for general autonomous S27 banks.

## 3. Verification and novelty

Run python 04_Experiments/check_pulse_sharp.py (SymPy). Passed 24 exact full-generator/resolvent comparisons and rare-state/flux identities; 16 exact directed-block formula checks; three small positive-reverse-rate coefficient comparisons and numerical Riemann sums; exact opposite-parity tuple coupling checks for n=3–6. Logs and Riemann sums are floating point corroboration, not proof. The asymptotic theorem uses the uniform analytic estimate and explicit limit order above.

The earlier pulse-channel entropy contraction uses established stochastic thermodynamics (Horowitz–Esposito 2014; see prior note). Phase-type/Erlang age-stage approximation is classical: Hurtado and Kirosingh, 2019, DOI 10.1007/s00285-019-01412-w (abstract checked); Hurtado and Richards, 2021, DOI 10.1080/17513758.2021.1912418 (Erlang generator excerpt checked). Dobrynin–Stroujkova, arXiv:2611.20248v1, abstract checked, addresses the held-observation problem and ideal history scaling, not assumed to establish this separate reciprocal-channel coefficient. Closest novelty search is preliminary, no exhaustive full-text comparison. The candidate advance is the exact matching asymptotic thermodynamic coefficient within the declared reciprocal pulse model; no priority claim for the ingredient inequalities.

Next gates: independent adversarial review of the uniform upper estimate and resolved-channel accounting; determine quantitative finite-order/finite-rate loss from the sharp coefficient; seek a different temporal encoding for general autonomous linear-coupling lower bounds; consolidate the two-paper programme. The anonymous iid converse is a reason to avoid simply increasing the precision of the previous mean estimator.
