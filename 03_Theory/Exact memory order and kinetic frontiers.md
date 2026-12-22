# Exact memory-order and kinetic frontiers for physical information access

2 December 2026 UTC. Baseline 98243f4. Author proofs and locally executed checks; independent referee and full novelty comparison pending. This note advances the resource-constrained realization question in [Access-constrained computational equivalence](Access-constrained%20computational%20equivalence.md), rather than adding another unrelated mechanism. It closes FM1(i) for binary predictive information in the reciprocal-pulse model, gives matching state/kinetic complexity orders, and characterizes the access simulation order for a fixed-rate update-only class. It does not solve finite-power second-order asymptotics or general temporal abstraction order.

## 1. Model and statements

Use the reciprocal rare-pulse model in Access-constrained equivalence §§1,3–4. A finite irreducible autonomous source X has generator Q and prior π; a fixed finite observation channel O produces o at independent Poisson attempts of rate f, with occurrence probability ρ_o and posterior ν_o. Unused zero-probability observations are deleted. The finite memory M is updated by arbitrary state-dependent reciprocal K_o, and has arbitrary source-independent reciprocal background generator W. Charge all resolved channel medium entropy flows at θ=k_B T and fixed acquisition cost fE_s, E_s>0; intrinsic source maintenance, fabrication, preparation, unmodeled timer/mark handling and physical decoder costs excluded. The power is P_actual=fE_s+P_m, P_m≥0 by the earlier stationary information/entropy balance. One stationary law suffices; zero-mass memory states may be discarded. All logarithms of dimensionful quantities use fixed positive references.

Let h be a nonconstant real source eigenfunction Qh=−rh, r>0. Necessarily πh=0. Put H=max|h|>0, Δ=max h−min h, and a_+=max_o ν_o h, a_−=−min_o ν_o h, both nonnegative. If one is zero then both are zero since Σ ρ_o ν_o h=0. A two-state irreducible source always has this scalar mode (possibly biased); more general nonreversible sources can also have such modes.

For a fixed finite family of tasks, let g_l be continuous nonnegative convex functions on [min h,max h], g_l(0)=0, with g_l(z)≤C_l |z|^(1+α) near zero, common α>0. Define G_l=Σ_i p_i g_l(m_i), m_i=E[h(X)|M=i], p_i=Pr(M=i). These are scalar posterior-mode benefits; no restriction to symmetric scores. For a binary source this covers arbitrary convex locally flat scores on its posterior simplex, including predictive mutual information and squared posterior estimation. Prior-tied zero-one classification is not covered (the linear-power case in Access-constrained equivalence §6).

For σ in {+1,−1}, define F_l^σ(z)=g_l(σ z)/z on (0,a_σ], with F_l^σ(0)=0. By convexity and flatness these are continuous, bounded, nondecreasing. A partition a_σ=z_0≥z_1≥...≥z_m≥0 defines response vector

    c_l^σ(z) = (1/r) Σ_(j=1)^m (z_(j−1)−z_j) F_l^σ(z_j).

For m=0 it is zero. The appended zero endpoint represents the unrecorded remainder. If a_σ=0 take the zero response only.

**Finite-order theorem.** For fixed K≥1, let R_K(B) be the nonnegative downward closure of vectors ln(P_ref/B) G/B achievable with P_actual≤B, at most K memory states, and no uniform rate or affinity cap. Then as B↓0 the closures of R_K(B) converge in Hausdorff distance to the compact set

    R_K* = down { (w_+ c^+(z^+) + w_− c^−(z^−))/θ :
                   m_+ + m_− ≤ K−1, w_±≥0, w_++w_−≤1 }.

All finite partitions of the indicated orders are allowed. This set is not asserted convex at fixed K: mixing separately implemented memories can consume extra states. In particular, for any fixed nonnegative task weights λ_l, the support value equals

    (1/θ) max_(σ,z of order K−1) Σ_l λ_l c_l^σ(z).

The scalar optimum is approached by a one-sided record chain with one blank state and K−1 record stages, selecting an extremal observation. For simultaneous tasks, two sign chains may be required, with a shared state and work budget. This is a global supremum over the entire finite-size class, not just over chain-shaped devices.

**Kinetic theorem.** For arbitrary finite source Q and the eligible convex posterior benefits g_l(ν) of Access-constrained equivalence §4 (global Hölder β>1/2 and local flatness on the accessible hull), impose a fixed total background exit ceiling −W_ii≤Γ>0 at every state. Allow all finite memory sizes. Set H_Γ=Γ(ΓI−Q)^(-1) and

    I_(l,Γ)(o) = (1/Γ) Σ_(j≥1) g_l(ν_o H_Γ^j).

The exact limiting normalized achievable region is down conv({0} ∪ {I_Γ(o)/θ}_o). The same limit holds if the ceiling is instead imposed on the total state-changing memory exit rate at each (x,i), because the upper bound still applies and the attaining construction can leave strict background slack before taking f→0. Γ is a physical rate constraint, not a charged extra uniformization clock.

## 2. Finite-order converse: posterior cuts and entropy

Write U for stationary joint mass (source rows, memory columns); p=1^T U, b=h^T U, J for the postpulse joint mass, u=1^T J, v=h^T J. As before,

    pW=f(p−u),  (r+f)b=bW+fv,
    ||b||_1≤H f/(r+f).

The last bound follows by the stochastic frozen-background resolvent. It is independent of the memory size or rate. Define J0 by applying the same pulse update to π^T p (the independent pre-pulse law). From Access-constrained equivalence §3, ||J−J0||_1≤||U−π^T p||_1=O(f), uniformly in all memory parameters, since finite-source mixing is fixed. For any subset S and sign σ, put v^σ=σv and b^σ=σb. Under J0, every arrival posterior mean lies in [−a_−,a_+], being a mixture of ν_o h. Therefore

    v^σ(S)≤a_σ u(S)+e_f,  e_f=Δ ||J−J0||_1=O(f).

Indeed subtract a_σ times the corresponding marginal and use |σh−a_σ|≤Δ. This error is zero for a perfect observation of the eigenfunction, i.e. when the observation can reveal its global extrema (more generally if a_σ=max_x σh(x)). We use the uniform O(f) version for noisy access.

**Posterior cut inequality.** For t>0, let S_t^σ={i:σm_i≥t}. In (b^σ W)(S_t^σ) each incoming background transition is weighted by an outside value σm_j<t, and each outgoing transition by an inside value σm_i≥t. Internal transitions cancel. Thus

    (b^σ W)(S_t^σ) ≤ t(pW)(S_t^σ).

Use stationarity and b^σ(S)≥t p(S) to obtain

    r b^σ(S) ≤ f[v^σ(S)−t u(S)]−f[b^σ(S)−t p(S)]
             ≤ f[(a_σ−t)u(S)+e_f].                         (1)

This is an exact cut bound (the last relaxation uses e_f); it requires W source-independent, not a forest, a rate cap, detailed balance, unique stationary law, or a directed clock assumption. Parallel background channels may be summed. A set of all states whose signed posterior exceeds a_σ has total signed mass ≤ f e_f/r, by applying (1) at its minimum value. Thus scores from these beyond-access states are O(f²), since continuity/convexity bounds g_l(z)/|z| on the full finite range.

Put L=ln(r/f), choose s>1/α, t0=H L^(−s), and A_σ={i:σm_i≥t0}, A=A_+∪A_−. For large L, p(A)≤e^(−L)L^s<1; at least one state is outside A. Low-bias states contribute at most O(f L^(−sα))=o(f/L) to each score. Let h_σ=u(A_σ). By resolved pulse-flow log-sum as in the earlier sharp pulse proof,

    D(u||p)≤P_m/(θ f).

Binary KL on A gives D≥h_A ln(h_A/(e p(A))) with h_A=h_++h_−. If h_A≥L^(−2), this is ≥h_A D_L, D_L=L−(s+2)ln L−1. Otherwise use the cutoff. Uniformly for large L,

    h_++h_− ≤ P_m/(θ f D_L)+L^(−2).                       (2)

Discard the beyond-access states from each A_σ, and order the remaining m_σ posterior magnitudes z_1≥...≥z_(m_σ) in (0,a_σ]; their number sums to at most K−1. Write B_j for the cumulative signed mass Σ_(i≤j) p_i z_i over that ordered list. The cut at z_j contains the first j, and possibly extra ties or beyond-access states, all with positive signed mass. Since z_j≥t0 and z_j≤a_σ, (1) implies

    r B_j ≤ f[(a_σ−z_j) h_σ+e_f].

Abel summation with the nonincreasing nonnegative weights F_l^σ(z_j) yields, setting F_l^σ(z_(m_σ+1))=0,

    Σ_j p_j g_l(σ z_j)
      = Σ_j B_j [F_l^σ(z_j)−F_l^σ(z_(j+1))]
      ≤ f h_σ c_l^σ(z)+ (f e_f/r) F_l^σ(z_1).

Empty lists give zero. The same partition and h_σ work for all task coordinates; the telescoping error is independent of state count. Hence for every memory

    G_l ≤ f Σ_σ h_σ c_l^σ(z^σ) + O(f L^(−sα)+f²).        (3)

Together (2)–(3) are a finite-f necessary estimate as well as an asymptotic converse. All implicit constants depend only on the fixed source/access/tasks (and r,θ), not on memory size, rates or graph. If a_+=a_−=0, the postpulse signed row v has L1 norm O(f) by J0, so the frozen-background resolvent gives ||b||_1=O(f²); all these benefits are O(f²). This does not imply complete source/memory independence for a general multistate source.

With P_actual≤B, f≤B/E_s, P_m≤B and L≥ln(rE_s/B). Multiply (3) by ln(P_ref/B)/B and set w_σ=θ f h_σ ln(P_ref/B)/B. Their sum is at most 1+o(1) uniformly by (2); the scaled error tends uniformly to zero. Normalize weights if needed. This proves the upper inclusion in R_K*, without exchanging a fixed-generator limit and a supremum. Compactness follows from finitely many integer allocations and compact partition simplices (including degenerate endpoints). For scalar support, spend all weight on a best sign; enlarging the partition by additional points never decreases a lower sum. Thus using all K−1 available record states is sufficient for the scalar optimum. No claim of unique optimal topology.

## 3. Finite-order attainment

For each used sign choose an observation o_σ attaining its extremum with ρ_o>0. If the access has nonzero mode response, these observations are distinct. For weights summing to one choose acceptance probabilities a(o_σ) so that ρ_o a(o_σ)=c w_σ for a sufficiently small fixed c>0. Other observations are not accepted. Weights summing to less than one are covered by rescaling and downward closure. Degenerate partitions are limits of strictly decreasing positive ones; empty sign chains are omitted.

Construct one blank state and m_σ stages on each sign chain. For a strict partition use stage exit rates

    d_j=r z_j/(z_(j−1)−z_j)>0.

The forward transition goes to the next stage, or from the last stage to blank, at d_j. Give each internal reverse edge rate δ d_j, 0<δ<1; the reverse blank-to-last edge is fδ. At a pulse use identical reset rows: enter the first stage of the selected chain with probability (1−δ)a(o), otherwise blank, and add δ uniform noise on all memory states. Every admissible member has reciprocal background and strictly positive pulse rates. All d_j,δ and the partition are fixed as f→0.

The proof of Access-constrained equivalence §4 lower bound applies with these nonuniform stage rates: the rare transient block is independent of f and invertible (each chain can reach blank); its stationary joint columns are O(f), and the joint column coefficients solve the finite Sylvester equations. At fixed positive δ, letting f→0, all rare marginal limits are positive. The total net background flux from rare states to blank is f(α_δ−p(R)), where α_δ is the postpulse rare mass and tends to c as δ↓0. Exit log ratios are ln(d_last/(fδ)); their common leading log part gives P_actual/[θ f ln(r/f)]→α_δ. The internal/pulse medium contributions and acquisition are O(f) for fixed design parameters. The energy boundary is the same as before.

Then take δ↓0 (only in the coefficient calculation). Directed triangular block equations give rare stage j on chain σ unsigned mass coefficient ρ_o a(o)/d_j and posterior coefficient

    ν_o Π_(k=1)^j [d_k(d_k I−Q)^(-1)].

Indeed the first column has source-resolvent input from the pulse and later columns receive d_(j−1) times the previous column. Its eigenmode mean is σ a_σ Π d_k/(d_k+r)=σ z_j. Thus the stage contributes ρ_o a(o) g_l(σ z_j)/d_j to G_l/f. Since 1/d_j=(z_(j−1)−z_j)/(r z_j), the normalized limiting vector tends to Σ w_σ c^σ/θ. The blank contribution is nonnegative (in fact o(f) for these scores). No irreversible physical generator is used at positive δ. For a tolerance, fix the partition, δ>0 sufficiently small, then f sufficiently small. Continuity of P_actual(f), its positive acquisition floor and limit zero ensure every sufficiently small positive budget is achieved on a fixed small interval. A finite tolerance net in the compact limiting set proves Hausdorff lower inclusion. K=1 is trivial. This completes the finite-order theorem.

## 4. Kinetic converse and attainment for general finite sources

Return to full posterior benefits g_l(ν) with the hypotheses of Access-constrained equivalence §4. Keep Γ>0 fixed. Let R=I+W/Γ be stochastic; this is classical uniformization, not a physical observation channel supplied to the decoder. For f>0 put a=f/(Γ+f), t=Γ/(Γ+f), H_f=(Γ+f)((Γ+f)I−Q)^(-1). From the exact stationary age mixture,

    U=Σ_(n≥0) a t^n (H_f^T)^(n+1) J R^n,
    p=Σ_(n≥0) a t^n u R^n.

Proof: expand exp(sW) into exp(−Γs) Σ (Γs)^n R^n/n!, integrate against f exp(−fs) exp(sQ^T), and use the gamma-resolvent identity. All matrices before expansion are nonnegative and the weights sum to one. Alternatively the stationary equation is U=a H_f^T J+t H_f^T U R, whose positive iteration gives the series. The source posterior conditional on count n, latest observation o in the comparator, is ν_o H_f^(n+1). The marginal identity implies

    p R^n ≤ t^(−n) p  entrywise.

Use exactly the matched-marginal postpulse comparator Jbar from Access-constrained equivalence §3: Jbar=Σ_o ρ_o ν_o^T h_o T, with memory marginal u and source marginal π. Substituting Jbar for J in the age or count mixture yields Ubar with the same p and ||U−Ubar||_1=O(f²) uniformly. Hölder β>1/2 bounds each score discrepancy by O(f^(2β))=o(f/L).

Let L=ln(r0/f) for fixed r0>0. As in that theorem choose s>1/α, define high-output A by posterior deviation from π in Ubar exceeding L^(−s); p(A)=O(f L^s). Outside A the score is o(f/L). Define high-arrival D={j:u_j/p_j>exp(L)/L^(s+3)}. Binary log-sum gives

    u(D)≤P_m/[θ f (L−(s+3)ln L−1)]

for large L. The remainder contribution to D(u||p) is ≥−u(D). The joint mass from low arrivals D^c that reaches A after n uniformized steps is ≤exp(L)L^(−s−3)(pR^n)(A)=O(L^(−3)t^(−n)).

Write q_j for the source posterior at arrival j in Jbar; q_j is a mixture of ν_o. Fixed-source mixing gives a bound C ((Γ+f)/(Γ+f+g))^(n+1) on the norm of the centered propagated q_j, for suitable fixed g>0, because H_f^(n+1) averages the semigroup over a gamma time. Propagated posteriors lie in the accessible convex hull. Local flatness (extended to a global bound on this compact hull) then bounds the score by a fixed geometric sequence with ratio strictly below 1 uniformly at small f. Jensen on the exact count mixture, restricted to high-output states, bounds low-arrival contributions by O(f/L³): the factor t^(−n) cancels t^n, leaving a convergent geometric series. For high arrivals drop the probability of ending in A, and expand q_j by convexity as a mixture of ν_o. With a_o=ρ_o(h_o T)(D),

    G_l ≤ f Σ_o a_o I_(l,Γ,f)(o)+o(f/L),
    I_(l,Γ,f)(o)=(1/(Γ+f)) Σ_(n≥0) t^n g_l(ν_o H_f^(n+1)),
    Σ_o a_o=u(D).

The geometric bound gives I_(l,Γ,f)→I_(l,Γ) by dominated convergence. Apply the entropy weight bound and the same uniform budget normalization as in the earlier theorem. This proves the upper inclusion; no decoder is actually given an event count or age.

For the lower inclusion, use the earlier reciprocal age-chain construction, with a finite number of stages m at a common d<Γ, choosing δ>0 small enough that d(1+δ)<Γ. Blank reverse exit is O(f), and pulses add at most f to the exit rate, so a total ceiling Γ also holds for sufficiently small f. First f→0, then δ↓0, then d↑Γ (or choose the fixed parameters in reverse order for a tolerance). The attainable response is (1/(θ d)) Σ_(j=1)^m g_l(ν_o[d(dI−Q)^(-1)]^j), with shared selective recording weights. Let m→∞ in the coefficient using summable mixing. This gives the stated exact limiting region. No uniform memory-size bound is used for this theorem. The special case Γ=0 is not included.

## 5. Explicit resource laws and simultaneous bounds

For an eigenmode with g(m)=m², let a=max(a_+,a_−). The unrestricted response coefficient is a²/(2rθ). For a partition with K intervals including the tail to zero, F(z)=z; its lower-sum deficit from a²/2 is exactly (1/2) Σ interval_length². Cauchy–Schwarz and the uniform partition therefore give

    C_K = [a²/(2rθ)] (1−1/K),    K≥1.

For the finite rate ceiling and unrestricted order, H_Γ h=(Γ/(Γ+r))h; summing the geometric score gives

    C_Γ = [a²/(2rθ)] [2Γ/(2Γ+r)].

Here C_K and C_Γ denote limiting power-normalized score coefficients, not finite-power capacity. For a>0, to approach fraction 1−ε, necessarily K≥1/ε and Γ/r≥(1−ε)/(2ε). The uniform partition gives d_j=r(K−j), so K=ceil(1/ε) and Γ≥r(K−1) suffice in the coefficient supremum (approximate with strict slack and positive reverse rates). For fixed K and Γ≥r(K−1), the exact combined coefficient is C_K. For other simultaneously binding constraints the exact joint frontier is open. A constructive lower coefficient for any K,Γ is C_Γ [1−(Γ/(Γ+r))^(2(K−1))] by truncating a rate-Γ chain in the coefficient limit; the upper is min(C_K,C_Γ). The matching necessary/sufficient orders of both state count and kinetic speed are Θ(1/ε) for squared benefit. The result is not a fixed-f or fixed-physical-affinity statement; log exit ratios in the attaining families diverge as f→0.

For a fair binary source with observation alignment η>0 and fixed finite prediction horizon τ, let q=exp(−rτ). With h=X, a=η, log benefit is g(m)=Φ(q m). The unrestricted coefficient before dividing by θ is I=(1/r)∫_0^η Φ(qz)/z dz. The finite-order theorem proves the previous directed-chain optimum is the GLOBAL optimum in this model. Since F'(z)≥q²/2 by the even power series, and the uniform partition's upper-minus-lower sum is η F(η)/K, the deficit Δ_K before θ satisfies

    q²η²/(4rK) ≤ Δ_K ≤ Φ(qη)/(rK).

Thus FM1(i) is closed for this full reciprocal pulse class, not for the held-sensor model, arbitrary vector modes or finite-power optimization. K=2 has exact variational coefficient max_(0<z<η) (η−z)Φ(qz)/(r z θ). At η=q=r=θ=1 numerical scalar optimization gives z≈0.526754, coefficient ≈0.131161335, fraction ≈0.465253558 of ln 2−π²/24. The formula is proved; the decimal optimizer is numerical, not interval certified.

Under Γ, the log score uses the geometric partition z_j=η(Γ/(Γ+r))^j with infinitely many intervals, and its lower Riemann sum equals I_Γ. Bounding its deficit by the derivative lower bound and maximum interval size gives

    q²η²/[4(2Γ+r)] ≤ I−I_Γ ≤ Φ(qη)/(Γ+r).

Hence the separate necessary state and rate orders, and the simultaneous sufficient uniform-partition construction, also give Θ(1/ε) for both resources at any fixed positive η,q and absolute coefficient tolerance (units fixed). No upper bound on finite-power second-order loss follows from these leading coefficients. Acquisition and finite-affinity regularization can dominate even for tiny f.

## 6. Exact access simulation order and quantitative deficiency

This resolves a converse to Access-constrained equivalence §2 for a specified class of contexts. Fix the same f>0, source, labeled memory state space in each comparison, and no background channel W in either implementation. No extra hidden memory, extra observations or source-dependent timing. At each attempt allow all row-stochastic reciprocal-support update kernels; observe labeled full source/memory paths, not only optimized one-time scores.

A channel O_A simulates every such B memory with exactly the same unmarked generator if and only if O_B=O_A D for a stochastic D. Sufficiency and no greater resolved mean heat are the previous substitution theorem; no greater acquisition cost additionally requires E_A≤E_B (or a common per-attempt cost) — review revision 2 Dec 2026, equal attempt rates alone do not imply it. For necessity, let B have q observation outcomes of positive occurrence. Use memory {0,1,...,q}; update on b by swapping 0 and b, fixing all other states. This is symmetric reciprocal, zero resolved medium heat. Its outgoing rates from blank to b at x are f O_B[x,b], and its total exit from blank is f. Its joint stationary support is full because source paths and each available swap connect all memory labels. Thus equality even of full stationary labeled path laws fixes these rates. If A matches them with kernels K'_a, put D[a,b]=K'_a(0,b). These rows are substochastic; equality of total exits implies Σ_a O_A[x,a] Σ_b D[a,b]=1 for every x. Every used a must have sum one (unused rows can be completed arbitrarily), giving the required garbling. No claim of necessity for stationary optimized risk, hidden simulators, unequal attempt rates or freely added background channels.

There is also an exact approximate version. Define the one-sided worst-input statistical deficiency

    δ(B|A)=inf_(D stochastic) max_x TV(O_B[x,·], (O_A D)[x,·]).

For a B memory, define its simulation error as the infimum over reciprocal A kernels on the same labeled space of the maximum over x and i of the TV difference between effective update rows, including null mass. The supremum of this error over all finite B memories is exactly δ(B|A). Upper: choose the garbling D and mix B's kernels as before; row-wise postprocessing contracts TV. Lower: use the same swap witness, whose blank update rows are (0,O_B[x,·]); for any A kernels map their possible blank null output to a fixed b. This maps each A observation's blank row to a stochastic D row; data processing bounds the resulting experiment discrepancy by the original row error. Infima and the supremum give equality. This is an operational physical realization of the classical statistical deficiency, not a new statistical ordering.

For any such pair with maximal row error δ', common initial joint law and autonomous source, couple pulse times and source paths and use a maximal coupling of memory updates while equal. Probability of any divergence by time T is at most 1−exp(−fδ'T) by conditioning on the Poisson count. Hence all bounded [0,1] finite-horizon unmarked path losses differ by at most this amount. This does not prove stationarity closeness without mixing, heat continuity near zero rates, or equivalence of marks. Exact heat dominance needs the exact garbling and the declared resolved-channel accounting. The exact and approximate simulation statements make the access order physically testable rather than just a decision-theoretic analogy.

## 7. Review, literature and evidence

Targeted author re-check of 98243f4: the exact mark-splitting/log-sum substitution, matched marginals in the O(f²) comparator, high-arrival entropy cutoff and common weights in the sharp multi-task theorem, and visible prior-tie construction are consistent. Not an independent external audit. Clarify K8 recovery requires full direct access with no separate positive acquisition cost or binding attempt ceiling; one cannot simply send f→∞ while charging fixed E_s>0. Held-sensor access and pulse access remain distinct models.

Established antecedents: Blackwell, Equivalent comparisons of experiments (1953), DOI 10.1214/aoms/1177729032, garbling and decision order; Le Cam deficiency is classical; Hellman–Cover, Learning with finite memory (1970), DOI 10.1214/aoms/1177696958, finite-state hypothesis testing; Horowitz–Esposito, Thermodynamics with Continuous Information Flow (2014), DOI 10.1103/PhysRevX.4.031015, partial entropy balance; Aldous–Shepp, The least variable phase type distribution is Erlang (1987), DOI 10.1080/15326348708807067, least-variance absorption times; Sun–Cyr, Sampling for Data Freshness Optimization: Non-linear Age Functions, arXiv:1812.07241, age-dependent remote estimation; Jensen uniformization (1953), see Uniformization: Basics, extensions and applications (2018), ScienceDirect PII S0166531617301451. Bibliographic records/abstracts checked this cycle; uniformization and quadrature are established tools. The rare-observation preprint Dobrynin–Stroujkova, arXiv:2611.20248v1, abstract rechecked, concerns a held sensor and its logarithmic order, not assumed to prove these distinct pulse coefficients. Newer Recursive memory for prediction and generation, arXiv:2611.13760, abstract checked, studies recursive predictive representations without the present thermodynamic accounting. The candidate contribution is the global posterior-cut finite-order optimum, the uniformization-constrained thermodynamic region, and their matching state/rate necessity with explicit reciprocal attainment. A targeted search did not identify these statements, which is not evidence of definitive priority. Full-text theorem comparison, especially against finite-memory statistical decision and stochastic thermodynamics literature, remains required.

Run python 04_Experiments/check_finite_memory_frontier.py (SymPy). Executed locally: 48 exact stationary models (including nonreversible product sources, biased/noisy inputs), 168 exact posterior cuts and Abel inequalities, 20 exact optimal directed-square moment comparisons, 3 exact reciprocal access witnesses, 24 exact uniformization identities/remainders and 18 exact rate-capped stage comparisons. Nine finite-f positive-reverse examples include acquisition 20θ and the actual budget log; these are numerical scores at specific rates, not optimized finite-power results. Two-state log coefficient decimal independently optimized by SciPy. The proofs are analytical and do not rely on those checks.

Next gate: independently referee the cut/entropy and count-mixture upper bounds, including the fixed-size multi-task nonconvex region; novelty gate before a manuscript claim. Remaining major objectives: exact jointly binding K,Γ and finite-power/affinity tradeoffs; general vector posterior complexity for arbitrary source modes; matching temporal coupling/kinetic lower bounds and physical realization beyond the ideal finite Markov class. Do not add unrelated special cases or claim a universal physical computing optimum.

## Bounded-bias follow-through (2 December 2026)

[Joint resource crossover](Bounded%20transition%20bias%20and%20joint%20resource%20frontier.md) solves the uniform small-power **order** with fixed positive local medium-entropy and kinetic caps, including growing K. It distinguishes irreducible memories from freely prepared disconnected modes. The earlier unrestricted-affinity coefficient theorems are unchanged; the exact joint K,Γ coefficient and unrestricted-affinity second-order finite-power FM1(ii) remain open.
