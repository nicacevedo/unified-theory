# Technical supplement: exact predictive resource frontiers

Companion to [Exact thermodynamic memory and kinetic limits](Exact%20thermodynamic%20memory%20and%20kinetic%20limits.md). Author-side consolidation, 12 December 2026, baseline bd891b3. Manuscript-local labels A–G are organizational, not additional theorem-register entries. This supplement reconstructs the proof details from the existing access, FM1, kinetic and collision notes, and gives the new all-horizon corollary. Not an independent referee report.

## A. Model, entropy identities and common bound

Use row generators Q and W on finite source and memory labels, source stationary row π, joint mass U with source rows. All rates finite for each design. Q is irreducible, independent of memory, and has no simultaneous memory transitions. Attempts at rate f>0 are exogenous Poisson events; each mark o is freshly drawn with O(x,o) conditional on the current source, in a fixed finite observation alphabet (zero-probability marks omitted), and update row K_o(i,·) is then used. W is independent of x. Write p=1^T U, J the postattempt joint law, u=1^T J. Source marginal of both U,J is π. If p_i=0, stationarity implies no arrival flux to i from the support, so discard that label for the proof (all persistent labels still count for size budgets). For retained i, U[x,i]>0 for all x by irreducibility and finite rates: zero mass at one x would force zero mass along every reversed source path. Stationary equation Q^T U+UW+f(J−U)=0.

Define ell=−sum_(x,i) (Q^T U)_(x,i) ln(U[x,i]/(π_x p_i)). Since the source semigroup preserves π and acts on U at fixed p, contraction of relative entropy gives ell>=0. It is also the source contribution to joint Shannon entropy rate. For a resolved memory channel with flux A_ij at fixed x and mark, its partial entropy production is sum over ordered i≠j of A_ij ln(A_ij/A_ji) (equivalently sum over unordered pairs of (A_ij−A_ji)ln(A_ij/A_ji)); nonnegative. Split log flux ratio into probability ratio and rate ratio, with mark factors cancelling. The former is its joint Shannon entropy contribution. In class R, summing channels and using stationarity yields P_m/θ=ell+sigma_W+f D(F||F^rev), where F(x,o,i,j)=U[x,i]O(x,o)K_o(i,j) includes null outcomes and is a probability law; F^rev(x,o,i,j)=F(x,o,j,i). Marginalize onto x,j to obtain J and U, then j to obtain u and p. Data processing gives P_m/θ>=f D(J||U)>=f D(u||p). No source-maintenance heat is included, even for nonreversible Q.

In class C the conditional outgoing marginal credit is an optimistic relaxation for the converse, not a claim that a controller without source access can recover this free energy. In class C, let w_xo=π_x O(x,o), q_x=U[x,·]/π_x, k_o fresh unit distribution, q'_xo=q_x K_o and a_xo outgoing unit marginal. At each attempt the conditional input q_x tensor k_o is transformed by a bijection of memory/unit labels, with source/mark fixed, so H(q')−H(q)+H(a)−H(k)=I(M':unit'|x,o). Instantaneous entropy derivative from attempts equals f sum w [H(q')−H(q)+D(q'||q)] by expanding −sum(q'−q) ln q. Source contributes ell; background contributes sigma_W−Qout_W/θ. Their sum vanishes at stationarity. With fixed source-independent memory energies, mean memory energy change is zero. Background work plus collision work minus outgoing-minus-incoming unit energy is Qout_W; the remaining unit resource cost is θ f sum w[H(a)−H(k)]. Thus for optimistic conditional marginal outgoing credit,

    P_m/θ=ell+sigma_W+f sum_xo w_xo [D(q'_xo||q_x)+I(M':unit'|x,o)].

All terms nonnegative. Convexity in first argument at fixed q_x gives f D(J||U) <= the conditional KL sum times f. Discarding units instead of receiving their free energy above the Gibbs state adds nonnegative f sum w θD(a_xo||μ_o) with μ_o the unit Gibbs law for its fixed spectrum; no correlation recovery. Thus the same lower bound holds. This identity does not apply when one recycles correlated units or grants hidden source/controller information outside the stated boundary. Both classes have f<=B/E_s.

## B. Uniform statistical approximation and unrestricted sharp limit

Fix mixing constants C0,g>0 such that ||v exp(tQ)||_1<=C0 exp(−gt)||v||_1 for zero-sum source rows v. Finite irreducibility suffices (choose g smaller than the spectral decay rate if necessary). The norm on joint arrays is entrywise L1; right multiplication by stochastic memory matrices contracts it. Stationary equation solves to

    U=∫_0^∞ f exp(−ft) exp(tQ^T) J exp(tW) dt.

Indeed the independent joint generator is Q^T acting from the left plus W from the right, with commuting actions, and its shifted resolvent is invertible for f>0. Subtract π^T p using the corresponding memory marginal integral to obtain ||U−π^T p||_1<=2C0 f/(f+g). Split the marginal integral at t to get p exp(tW)<=exp(ft)p entrywise.

Apply the same stochastic pulse map to π^T p to obtain J0=sum_o ρ_o ν_o^T h_o, h_o=p K_o. Let u0 be its memory marginal. Then δ0=||J−J0||_1<=2C0 f/(f+g). Choose a maximal coupling from u0 to u, viewed as a stochastic matrix T with u0 T=u and off-diagonal coupling mass ||u−u0||_1/2. Consequently Jbar=J0 T has both marginals of J and ||J−Jbar||_1<=2δ0. Define Ubar by the same age integral with Jbar. Each column of J−Jbar sums to zero, even after right memory evolution. Hence ||U−Ubar||_1<=4C0²[f/(f+g)]². Ubar has memory marginal p and is a garbling of (o,t) with weights ρ_o f exp(−ft), posterior ν_o exp(tQ), output row h_o T exp(tW). Neither T nor this age is supplied as a free physical implementation.

For the full-posterior theorem let g_l be a fixed finite family of nonnegative continuous convex scores with g_l(π)=0, global Hölder exponent β>1/2 on the entire source probability simplex (take common β<=1), and g_l(ν)<=C_l||ν−π||_1^(1+α) on the compact closed convex hull of π and all propagated ν_o exp(tQ), α>0. Local near π suffices by boundedness. The weighted Hölder inequality and Jensen for the concave function t↦t^β give |G_l(U)−G_l(Ubar)|<=H_l||U−Ubar||_1^β=o(f/L), where L=ln(r0/f), fixed r0>0. Every remainder below is uniform over memory size, rates, topology and kernels for fixed source/access/tasks.

Pick s>1/α. Let A be output labels whose Ubar posterior deviation exceeds L^(−s). Its mass is O(f L^s), since ||Ubar−π^T p||_1=O(f) by the age bound. Outside A the score is at most C_l L^(−sα)||Ubar−π^T p||_1=o(f/L). Put D={j:u_j/p_j>exp(L)/L^(s+3)}. For h=u(D), log-sum and (1−h)ln((1−h)/(1−p(D)))>=−h imply D(u||p)>=h[L−(s+3)ln L−1]. Thus h<=P_m/[θ f (L−(s+3)ln L−1)] for large L.

For times t<=L/g, low-arrival mass reaching A is bounded by exp(L)L^(−s−3)(p exp(tW))(A)=O(L^(−3)). Write q_j for Jbar source posterior given arrival j, arbitrary if u_j=0. It is a mixture of ν_o. Fixed-source mixing and flatness give g_l(q_j exp(tQ))<=C' exp(−(1+α)gt). Apply convexity to the age mixture separately for each output in A, then sum. Low arrivals at t<=L/g contribute O(f/L³); the tail at t>L/g is O(f exp(−(1+α)L)); high arrivals are bounded by dropping the probability of reaching A and exp(−ft)<=1. Expanding q_j as a mixture gives

    G_l <= f sum_o a_o I_l(o) + o(f/L),
    I_l(o)=∫_0^∞ g_l(ν_o exp(tQ)) dt,
    a_o=ρ_o(h_o T)(D), sum_o a_o=h.

The weights are shared across all tasks. At P<=B, f<=B/E_s, L>=ln(r0 E_s/B). Normalize by ln(P_ref/B)/B. The sum of weights θ f a_o ln(P_ref/B)/B is <=1+o(1) uniformly, and the scaled error vanishes. Rescale weights and include zero as necessary. This proves upper inclusion into down conv({0}∪{I(o)/θ}). All logarithms of rates or powers use fixed reference units.

## C. Attainment for both cost models and all three coefficient theorems

Choose target nonnegative weights w_o summing to one on outcomes with ρ_o>0. Select a positive constant c small enough that acceptance a(o)=c w_o/ρ_o<=1. One blank state and finite stage chain for each used o; at pulse reset to first stage with probability (1−δ)a(o), otherwise blank, and add uniform mass δ over all labels. Here 0<δ<1. More explicitly the row is (1−δ)[a(o)e_first+(1−a(o))e_0]+δ uniform. Forward stage rate d_j>0 toward next stage or blank; reverse internal edge δ d_j, reverse blank-to-last fδ. Each design has strictly positive pulse rows, finite reciprocal background; graph is a tree. Fixed design parameters as f↓0. Let R_s denote rare stages, T_s=W restricted to rare rows/columns, c_s=W_0,R_s/f, α_δ=u(R_s). Postattempt J independent of prepulse memory. Rare joint block satisfies

    Q^T U_R+U_R(T_s−fI)+f(U_0 c_s+J_R)=0.

T_s is transient, so its eigenvalues have strictly negative real parts; Q has nonpositive real parts. The Sylvester operator at f=0 is invertible, and U_R=O(f), U_0→π^T. Divide by f to get the unique limiting rare joint block. All rare marginal limits positive for δ>0. As δ↓0, the block remains invertible (forward chain exits to blank). Stage j on o then has joint coefficient (ρ_o a(o)/d_j)(ν_o Π_(k<=j)[d_k(d_k I−Q)^(-1)])^T. This follows from triangular balance, starting at stage 1. Rare scores alone give a lower bound by nonnegativity, sufficient for attainment.

R power: net rare-to-blank current is f(α_δ−p(R_s)), each exit log ratio ln(d_last/(fδ))=L+O(1), individual currents O(f). Internal heat and pulse heat are O(f) because positive regularizers, d_j and reset rows are fixed. Acquisition O(f). Thus P/(θ f L)→α_δ. C power: tree detailed balance gives Gibbs rare masses Θ(f) at fixed design (blank mass 1−O(f)), choose fixed-for-each-f memory energies E_i=−θ ln(μ_i/μ_0). Fresh unit with same spectrum and law equal to reset row, ideal full swap conserves energy. No background drive. Pay full preparation θD(k_o||μ) from equilibrium; discard outgoing units. D(k_o||μ)=k_o(R_s)L+O(1). Therefore same leading P/(θ f L)→α_δ. No claim about bounded microscopic preparation/interaction duration. As δ↓0, α_δ→c.

For unrestricted size/speed, use common d across stages, m=ceil(d H_age), with fixed H_age; as d→∞ the resolvent Euler product converges uniformly to exp((j/d)Q) for j/d<=H_age+1/d, and 1/d sums converge to time integrals. Then H_age→∞ by exponential tail. The order of parameter selection for a tolerance is finite H_age, finite sufficiently large d,m, fixed sufficiently small positive δ, finally sufficiently small f. For fixed kinetic cap use d<Γ and fixed δ with d(1+δ)<Γ; blank exit O(f), pulse adds <=f, so effective total cap holds for sufficiently small f. In coefficient calculations take f↓0, δ↓0, d↑Γ, m↑∞, or choose finite parameters in reverse order for tolerance. For fixed order use the sign chains/partitions in D. In every case continuity of P(f), P≥fE_s, and limit 0 ensure each sufficiently small budget is reached by intermediate value on a fixed small interval; no monotonicity assumption. Finite tolerance nets in the compact limiting sets give Hausdorff lower inclusion.

## D. Fixed-order converse and scalar attainment

A real nonconstant mode h has Qh=−rh with r>0, πh=0. Let H=max|h|, a_σ=max_o σν_o h, b=h^T U, v=h^T J, m_i=b_i/p_i. Here score functions are continuous nonnegative convex g_l on [min h,max h], g_l(0)=0, and locally O(|m|^(1+α)); no global Hölder requirement in this proof. F_l^σ(z)=g_l(σz)/z is nondecreasing and extends continuously at zero by flatness. Both extrema a_σ are nonnegative; if either vanishes, both do. Stationarity pW=f(p−u), (r+f)b=bW+fv gives ||b||_1<=H f/(r+f) from stochastic resolvent. The independent-arrival comparator J0 above gives σv(S)<=a_σ u(S)+e_f with e_f= (max h−min h)||J−J0||_1=O(f).

For S_t={i:σm_i>=t}, t>0, incoming background transitions have weight σm_j<t and outgoing have σm_i>=t; internal cancel. Hence (σ bW)(S_t)<=t(pW)(S_t). Substituting both stationary balances and discarding −f(σb(S_t)−t p(S_t))<=0 gives

    r σb(S_t)<=f[σv(S_t)−t u(S_t)]<=f[(a_σ−t)u(S_t)+e_f].

Beyond-extremum states have O(f²) total absolute signed mass (apply cut at their minimum magnitude, if nonempty), hence O(f²) score since g_l(m)/|m| bounded. If both a_σ=0, all scores O(f²); otherwise proceed. Let A_σ={i:σm_i>=H L^(−s)}, L=ln(r/f), s>1/α. p(A_+∪A_−)<=exp(−L)L^s<1 for large L. Thus at most K−1 labels in the two high sets; low score o(f/L). With h_σ=u(A_σ), binary KL gives h_A ln(h_A/(e p(A)))<=D(u||p), h_A=sum h_σ. If h_A>=L^(-2), divide by L−(s+2)ln L−1; otherwise bound by L^(-2). Thus h_A<=P_m/[θ f(L−(s+2)ln L−1)]+L^(-2).

Discard beyond-extremum labels, sort each remaining sign's z_j=σm_i from largest to smallest. For cumulative B_j=sum_(i<=j) p_i z_i the cut contains first j and any ties/beyond-extremum labels; a_σ−z_j>=0. So r B_j<=f[(a_σ−z_j)h_σ+e_f]. Abel summation with F(z_(m+1))=0 gives

    sum_j p_j g_l(σz_j)=sum_j B_j [F_l^σ(z_j)−F_l^σ(z_(j+1))]
    <= (f/r)h_σ sum_j (z_(j−1)−z_j) F_l^σ(z_j)+(f/r)e_f F_l^σ(z_1),

where z_0=a_σ; empty sums are zero. Uniformity follows from bounded telescoping weights. Shared h_σ, same partitions for all l; normalize as in B. The compact limit is the downward closure of the union over partitions with m_++m_−<=K−1 and weights w_±>=0,sum<=1 of sum_σ w_σ c^σ/θ, c_l^σ=(1/r)sum_j(z_(j−1)−z_j)F_l^σ(z_j). It need not be convex for fixed K. Attain each strict partition by the construction C with outcome maximizing σν_o h and d_j=r z_j/(z_(j−1)−z_j). Then propagated mode σz_j and stage mass coefficient ρ_o a(o)/d_j. Degenerate partitions follow by continuity, empty signs omitted. Scalar support value spends all weight on one sign and adding nodes never decreases a lower sum. For square g=m², append zero to partition; gap to a²/2 is half sum of K squared interval lengths. Cauchy–Schwarz and equal lengths give coefficient a²(1−1/K)/(2rθ), a=max a_σ. At K=1 score zero. This is not a finite-f equality. Here K counts all persistent labels, including any labels of disconnected prepared components; a mixture is not a free additional design variable.

## E. Kinetic converse

Under fixed −W_ii<=Γ>0, use stochastic R=I+W/Γ. With a_f=f/(Γ+f), t_f=Γ/(Γ+f), H_f=(Γ+f)((Γ+f)I−Q)^(-1), expand the age integral by uniformization and integrate gamma densities:

    U=sum_(n>=0) a_f t_f^n (H_f^T)^(n+1) J R^n,
    p=sum_(n>=0) a_f t_f^n u R^n,  p R^n<=t_f^(-n)p.

Last inequality follows by keeping the tail terms n and above. Replace J by Jbar; the same marginal and Hölder error bound B applies. Define A,D as in B using Ubar. Low-arrival mass into A after n steps <=O(L^(-3)t_f^(-n)). H_f^(n+1) is a gamma-time average of source semigroup, so posterior deviation <=C0[(Γ+f)/(Γ+f+g)]^(n+1) times fixed constant; all posteriors lie in the accessible closed hull. Flatness gives geometric score decay uniformly for small f. Jensen at each output in A cancels t_f^(-n) with the mixture weights for low arrivals; contribution O(f/L³). For high arrivals drop reaching-A probabilities and expand by observation:

    G_l<=f sum_o a_o I_(l,Γ,f)(o)+o(f/L),
    I_(l,Γ,f)(o)=1/(Γ+f) sum_(n>=0)t_f^n g_l(ν_o H_f^(n+1)).

Uniform summable domination yields I_(l,Γ,f)→I_(l,Γ)=(1/Γ)sum_(j>=1)g_l(ν_o H_Γ^j), H_Γ=Γ(ΓI−Q)^(-1). Same shared entropy weights as B yield upper inclusion in down conv({0}∪{I_Γ(o)/θ}); C supplies matching lower. For square mode the geometric sum gives a²/(2rθ)·2Γ/(2Γ+r). For joint K,Γ constraints the separate upper bounds imply min of coefficients, and finite truncated stage chain is lower bound. When Γ>=r(K−1), uniform partition attains fixed-order coefficient with strict slack approximated as needed. Otherwise no general exact joint optimum asserted. Uniformization is a proof operation, not decoder information.

## F. Finite-budget entropy bound and original regression certificate

The frequency grid below is the original certificate, retained as a separate regression test. Supplement G gives the stronger reduced converse used in the main text.

Use fair binary source, r=θ=1 after rescaling, s=E_s/θ=20, B=10^(-4). For any two-label memory let p<=1/2 be smaller supported mass and z=abs posterior there (sign chosen positive); p,z zero yield zero. Finite source flips imply z<1. Let background entrance a>=0, exit d>=0, k=a+d. Let u,v be arrival unsigned/signed masses on that label. Balance gives a=kp+f(p−u)>=0 and v=(1+(1+k)/f)pz >= (u+p/f)z. Since v<=u and v<=1−u, c=z/[f(1−z)] implies u>=cp and v>=cp, so cp<=1/2. Signed resolvent implies pz<=f/[2(1+f)]. Conditional positive-source rare probabilities before and after pulse satisfy q=p(1+z), q'>=2cp=t q, t=2c/(1+z). Source loss ell=(pz/2)ln[(p+pz)(1−p+pz)/((p−pz)(1−p−pz))]>=pz atanh(z).

In R, conditional forward F and reverse Rv probabilities across the cut obey F−Rv=q'−q and Rv<=q. For t>1, F/Rv>=t and flux entropy at least q(t−1)ln t; zero reverse with positive flow is excluded at finite cost. For noisy marks aggregate by log-sum. In C, conditional arrival KL averaged over marks at positive source >=D(Ber(q')||Ber(q))>=q H(t), H(t)=t ln t−t+1 for t>1, since complementary term >=q−q'. Thus cost bound in normalized units is

    P_m/f >= p[z atanh(z)/f+(1+z) L_I(t) 1{t>1}/2],

where L_R(t)=(t−1)ln t, L_C(t)=H(t); not interchangeable. Square score C_2=p z²/(1−p). Both posterior magnitudes <=z, so G_0<=C_2 R_0(z), R_0(z)=1/2+z²/12+z⁴/30+z⁶(0.694−1/2−1/12−1/30), from positive series and ln2<0.694.

For cell [f_l,f_h]×[z_l,z_h], c_l=z_l/[f_h(1−z_l)], t_l=2c_l/(1+z_l); c,t increase with z and decrease with f. The bracket lower bound h uses z_l,f_h,t_l and rigorous lower logs (and zero if t_l<=1). With budget D=B/f_l−s, use p<=p_u=min(1/2,1/(2c_l),f_h/[2(1+f_h)z_l],D/h), omit zero denominators. Then C_2<=min(p_u z_h²/(1−p_u),f_h z_h/[2(1+f_h)(1−p_u)]). Cover 10 octaves down from B/s with 16 intervals each and 100 equal z cells; split failures into four until both score bounds below the predeclared thresholds. Tail f<=(B/s)/1024 uses C_2<=f/(1+f), G_0<=ln2 C_2. Log intervals: range-reduce x>=1 to 2^k y, 1<=y<2; ln y=2 sum_(j>=0) w^(2j+1)/(2j+1), w=(y−1)/(y+1). Positive n-term sum lower; add 2 w^(2n+1)/[(2n+1)(1−w²)] for upper, sign-reverse for inverse ratios. All calculations use rational comparisons.

The [standalone all-horizon certificate](../04_Experiments/check_prediction_horizons.py) reproduces both covers, verifies detailed balance where needed, exact stationary laws and power budgets of the three reset witnesses, and checks the following uniform corollary. Let q_tau=exp(−rτ), y=q_tau². For fair binary source autonomous future, G_tau=sum_(j>=1) A_j q_tau^(2j), A_j=sum_i p_i m_i^(2j)/[2j(2j−1)]>=0. For every two-label design, writing universal upper bounds U_C,U_G for square and current-state information,

    G_tau/y <= A_1+y sum_(j>=2) A_j <= (1−y)U_C/2+y U_G.

For any fixed witness, G_tau/y>=A_1^w+y A_2^w. The difference between these affine lower/upper functions is bounded below by the smaller of the endpoint gaps e0=A_1^w−U_C/2 and e1=A_1^w+A_2^w−U_G. Both positive in the three reset witnesses; therefore strict separation for all 0<=τ<∞ by the same design (no horizon-dependent choice). No strict separation at τ=∞. Predicted absolute margin tends to zero exponentially. Neither bound implies a physical deadline guarantee.

Reproduction values (decimals for display only, assertions rational):
- R: 16,300 cells, U_C=4.788208631229613e−7, U_G=2.52718024681545e−7. Reset witness normalized power upper 9.996125287220671e−5; min endpoint gap 9.58593495925558e−11 nats.
- C: 16,000 cells, U_C=5.082121300549519e−7, U_G=2.6727035170763143e−7. Perfect-access reset/swap with full preparation and no credit: power upper 9.975073631666203e−5; min gap 1.4022261561059383e−8 nats. Noisy alignment .99 plus overhead .7θ per attempt: power upper 9.966883798093308e−5; min gap 1.9678002635271243e−9 nats. Total effective exit <2r in all three. The noisy witness is compared to a converse even allowing perfect access and zero extra overhead. All parameter values in the script and prior notes; no new design search.

This is the finite-horizon corollary to the finite-budget separation, without invoking the negative-determinant pulse kernel. The R reset remains an ideal jump model; C uses instantaneous reversible swap on memory+unit and ideal reversible preparation. No finite-duration physical control theorem is supplied.

## G. Reduced finite-budget converse and standard-library certificate

All of F's statistical and thermodynamic necessary inequalities remain valid. We can eliminate frequency analytically instead of covering (f,z) in two dimensions. Work in dimensionless units r=θ=1, budget b>0 and acquisition price s>0; x=f/r in physical units, x_max=b/s. Use w=pz for signed rare mass to avoid collision with b. From cp<=1/2, x>=2w/(1−z). From the prior cost bound, P_m/(rθ)>=w atanh(z)+x p(1+z) L_I(t)/2 for t>1, where here the unscaled functions from F are L_R(t)=(t−1)ln t and L_C(t)=t ln t−t+1, t=2z/[x(1−z²)]. At t<=1 retain only the source loss. Since x p(1+z)t/2=w/(1−z), define the rescaled functions

    ψ_R(t)=(1−1/t)ln t,
    ψ_C(t)=ln t−1+1/t

for t>=1, zero for t<=1. These are continuous, nonnegative and nondecreasing: derivatives on t>1 are (ln t+t−1)/t² and (t−1)/t². Then total normalized power including acquisition satisfies

    b>=s x+w atanh(z)+w ψ_I(t)/(1−z)
     >= w[2s+(1−z)atanh(z)+ψ_I(t_0(z))]/(1−z),

where t_0(z)=2z/[x_max(1−z²)] because x<=x_max. The constraints also give p<=p_*(z)=min(1/2,x_max(1−z)/(2z)) and w<=x_max/[2(1+x_max)]. Thus

    C_2=w z/(1−p)
      <= min(x_max z/[2(1+x_max)(1−p_*(z))],
             b z(1−z)/[(1−p_*(z))(2s+(1−z)atanh(z)+ψ_I(t_0(z)))]).

This is valid for all positive b,s and all finite rate two-state memories in the corresponding boundary. It can be loose; no global optimum or improved asymptotic law asserted. Endpoint p=0 or z=0 gives zero. z=1 excluded by source flips; f=0 gives zero by statistical independence under the autonomous source. No small-x tail needs separate treatment.

For each bias cell [l,h] with l<1, p_*(z)<=p_*(l) (p_*(0)=1/2), t_0 increasing, z(1−z) has its exact maximum at the endpoint closest to 1/2 or at 1/2 if contained, and (1−z)atanh(z)>=(1−h)atanh(l). The first term uses h. All denominators positive by s>0 and the nonnegative bounds; evaluate all logs on lower endpoints, so h=1 is harmless. For ψ_C use max(0,lower_log(t)−1+1/t), for ψ_R the prefactor is nonnegative. Log intervals from F with ten terms suffice. Bound G_0 by the cell square bound times R_0(h). Take the maxima over exactly 100 equal cells for each class. There is no adaptive subdivision or sampled frequency grid.

[check_reduced_certificate.py](../04_Experiments/check_reduced_certificate.py) uses Python standard library fractions.Fraction and a separately implemented exact Gauss-Jordan solve of the full six-state joint generator for the same three reset witnesses (not the previous SymPy resolvent solver). It verifies fair source marginal, positive normalized joint law, exact stationarity, thermal detailed balance in C, and full power upper bounds. Then apply the two positive-series endpoint tests from F. The output (approximate decimal display only) was:

| model | number of bias intervals | upper C_2 | upper G_0 |
|---|---:|---:|---:|
| R |100|4.7425056205587593e-7|2.4933537200640423e-7|
| C |100|4.834242826548937e-7|2.5414564805176337e-7|

| witness | C_2 | A_1+A_2 | power upper | uniform gap/y |
|---|---:|---:|---:|---:|
| R perfect |4.813189992545167e-7|2.528138840311375e-7|9.996125287220671e-5|3.4785120247332885e-9|
| C perfect |5.362566531770707e-7|2.817375771992702e-7|9.975073631666203e-5|2.6416185261088462e-8|
| C noisy, overhead |5.129584529351311e-7|2.6923815197115854e-7|9.966883798093308e-5|1.476708514011868e-8|

All assertions passed. Executed bytes matched remote blob e12453699ed7f0a32e70f40af2547d4b5bcf429d. The lower bound on the difference in predictive information is the last column (rounded down if quoted) times y=exp(−2rτ); strict for every finite horizon. All witnesses unchanged. The new cover tightens the earlier numerical upper bounds and reduces the primary certificate from 32,300 cells to 200 intervals. It is a simpler proof of the same finite-budget theorem, not a separate optimality result. The older script still requires SymPy. The rescaled functions ψ_I(t) in this section and main §5 are L_I(t)/t for t≥1 (L_I in F), and zero below 1. The earlier certificate is preserved as regression evidence. The term "separately implemented" refers to code and algebra, not an independent external referee.
