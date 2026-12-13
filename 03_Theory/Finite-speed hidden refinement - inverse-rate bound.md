# Finite-speed hidden refinement: a matching inverse-rate estimate

12 December 2026. Author derivation during cross-branch audit, not independently reviewed. Extends D6 of [Stationary power coupling frontier and finite speed price](Stationary%20power%20coupling%20frontier%20and%20finite%20speed%20price.md) at foundations baseline c54d41c. The lower bound below is independent of the passive lifting construction; the matching upper bound depends on D4 and its existing hypotheses, including unlimited hidden dimension and stable-energy span. No claim of priority or a complete physical cost model.

## Statement

Use D1–D6 notation: binary autonomous input, stationary one-way flux J>0, irreducible finite visible target with positive stationary law U and reciprocal device support, target dimensionless EP w>0, visible conditional TV t0. Candidate passive device exit cap K is a rate, not a state count. Work is divided by theta; B bounds the oscillation of the input-dependent energy difference. Let A0 denote the target mean device activity in input layer x=0 (unconditional, weighted by U). At fixed Bmin<B<Bcrit, let t*=t*(B)>t0 be D3's least feasible refinement. Then

    W_B(K) - W_rel(B) >= 4 J^2 (t*-t0)^2 / (16 A0 + 2 K).

This uses the D3–D5 relaxed value W_rel(B)=w+D(t*); without attainment it is a lower bound relative to w+D(t*). For sufficiently large K, D4's strict-slack lifting and the D5 refinement give

    W_B(K) - W_rel(B) <= C(B,target)/K.

Thus, conditional on D4–D5, the gap is Theta(1/K) at fixed interior B. No claim at Bmin or Bcrit, or about exact coefficient or fixed finite hardware.

## Lower bound: Hellinger avoids a square-root loss

Take any fixed-cap approximating sequence and a subsequence with finite limiting work and convergent t, D_in, D_dev and individual nonnegative EP excesses on the finitely many positive coarse edges. If no finite limit exists the bound is automatic. By D2–D3, t>=t*, work >=w+D(t)+d where d=lim D_dev. Vanishing target edges have nonnegative coarse EP, so only lower semicontinuity is needed for this assertion. Stationary directed coarse fluxes converge by local path-TV convergence and uniform integrability of jump counts under a fixed cap.

For a positive target device edge c=(0,z) <-> b=(0,z'), denote actual aggregate stationary fluxes by F,G, conditional micro law in c by mu, rates into b by r_i and time-reversed rates into b by s_i. Put a=F/U_c, a'=G/U_c (use actual marginal U_c along the sequence), A_i=r_i/a, D_i=s_i/a'. Thus E_mu A=E_mu D=1. Let d_e=F KL(P_e||Q_e)+G KL(Q_e||P_e), where P_e and Q_e are the two normalized oriented microscopic edge-flux distributions, with reverse orientations transposed. Their c-endpoint marginals have densities A,D relative to mu. By contraction and KL >= squared Hellinger distance,

    H_e^2 := E_mu (sqrt(A)-sqrt(D))^2 <= d_e/(F+G).

The KL inequality follows from Jensen applied to minus log of the square-root likelihood ratio, followed by -log u>=1-u. Zero densities are handled by limits. This holds even without a cap.

The Markov-triple argument in D6 supplies E_mu(r_i s_i) -> a* a'^*, where stars denote target limits. Indeed the stationary observed event b,c,b at times 0,h,2h equals U_c E_mu[P_i^*(Y_h=b) P_i(Y_h=b)]. Both generators have total exits bounded by M=K+max_x q_x because the stationary reversed total exit equals the forward one. Uniformization gives tr_i+O(M^2 t^2), ts_i+O(M^2 t^2) uniformly in hidden size for small time t. Fix t, pass to path-law limit, then send t to zero. Consequently E_mu AD ->1. No rate limit is taken before the path approximation limit.

Now use the exact identity

    E_mu (sqrt(AD)-1)^2 = H_e^2 + E_mu AD - 1.

By Cauchy–Schwarz and E_mu A=1,

    E_mu |A-1|
    <= E_mu [sqrt(A)|sqrt(A)-sqrt(D)|] + E_mu |sqrt(AD)-1|
    <= H_e + sqrt(H_e^2+E_mu AD-1).

The same holds for D. In the limit each is at most 2 sqrt(d_e*/(F*+G*)). Multiplication by the conditional mean rates and block mass gives

    limsup U_c(E|r-a|+E|s-a'|) <= 2 sqrt((F*+G*) d_e*).

Unlike the old TV-to-variance estimate this has no K factor. At both endpoints of each positive edge the total bound is 4 sqrt((F*+G*)d_e*). Summing unordered device edges in layer x=0 and applying Cauchy–Schwarz gives <=4 sqrt(A0 d_cross), where d_cross is the limiting sum of the relevant cross-block excesses. Absent target edges contribute vanishing weighted rate deviations: each is bounded by twice its aggregate flux, which tends to zero.

For completeness, stationary microscopic balance at x=0, minus coarse balance times the conditional hidden law r_0z, leaves the incoming input mismatch J P'_1(z)(r_1z-r_0z). Its summed L1 norm is >=2J(t-t'_0) by the triangle inequality used in D2. Cross-block deviations are bounded as above. Within-block current divergence has L1 norm <=2 sum_edges |F_e-G_e| <=sqrt(2 K d_int) by (F-G)log(F/G)>=2(F-G)^2/(F+G), Cauchy–Schwarz and mean device activity <=K. These intra-block edges and cross-block edge excesses are disjoint, d_cross+d_int<=d. Thus

    2J(t-t0) <= 4 sqrt(A0 d_cross) + sqrt(2K d_int)
              <= sqrt((16 A0+2K)d).

Combining with t>=t*>t0 and monotonicity of D proves the claimed lower bound. Constants are not asserted to be sharp.

## Upper bound: uniform refinement with slack of order 1/K

Let h(t)=BJt-w-D(t). At the least feasible interior t*, h(t*)=0, and choose fixed t1>t* with h(t1)>0, t1<1 (exists since B>Bmin, by D3). Convexity of D gives h(t*+u)>=u h(t1)/(t1-t*) for 0<=u<=t1-t*. D is locally Lipschitz there.

At t_K=t*+c/K use the D3 two-point conditional refinement, dropping zero-weight classes. Its amplitudes a_z are bounded uniformly below 1 on a sufficiently small neighborhood of t*, and both visible conditional probabilities P_x(z) are fixed positive. For any retained fine label i the ratio r_1z(i)/r_0z(i) and its inverse are uniformly bounded, even when split weights tend to zero: the shared weight cancels, leaving the factors 1±m_i and P_x(z). This observation avoids assuming a uniform strictly positive minimum fine-state mass.

Use D5 augmented target, destination resampling on cross-block transitions and internal reset at gamma=K/2 with

    rho_xz(i)=r_xz(i) - q_(1-x),x U(1-x,z)
              [r_(1-x),z(i)-r_xz(i)]/(gamma U(x,z)).

This is normalized, positive for large gamma and satisfies rho/r=1+O(1/gamma) uniformly on retained support. Exact stationary balance and cross-block EP equality are as in D5. Internal forward/reverse fluxes are gamma U r_i rho_j and gamma U r_j rho_i. Their difference is O(U r_i r_j) and the absolute log ratio is O(1/gamma), uniformly. Summing yields reset EP <=M/gamma for a finite constant independent of K and of support changes. Augmented target device exits <=K0+gamma<K for large K. Choose c>2M(t1-t*)/h(t1) with strict slack. Then h(t_K)>M/gamma, so the augmented target work w+D(t_K)+EP_reset satisfies strict harvest slack at B. Apply D4 at the same fixed cap K, and project out the fine label and reservoir. Work converges to augmented target work. Lipschitz continuity of D gives the upper bound of order 1/K.

The limiting operations are: fix K and refinement, then approximate via D4 with increasing reservoir width and suitable small parameters; only subsequently vary K. This is not a finite-size bound and does not give uniform convergence of the lift. D4's boundary-concentration proof remains a priority for independent scrutiny.

## Evidence and status

Floating diagnostics on two targets (an input-independent three-state biased ring and an informative variant of the earlier three-state example) check the intermediate augmented target, not the full passive lift. They show stationary balances, strict slack, device cap, and bounded K times the cost excess as predicted. The Hellinger inequality also admits direct numerical checks. Neither constitutes proof of the asymptotic statement. See cross-branch audit for execution details. This result is separate from the pulse manuscript; do not add it to that paper without scope review.

The flux contraction is standard relative entropy/Hellinger analysis; the triple identity is inherited D6. The improvement is their combination with the conditional-refinement construction. A fresh literature search of hidden dissipation inference, finite activity and hidden pumps was selective, not a novelty clearance.
