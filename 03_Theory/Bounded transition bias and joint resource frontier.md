# Bounded transition bias and the joint memory–power crossover

2 December 2026. Baseline 5a7ab01. Author proof, exact finite checks; independent referee and novelty clearance pending. Advances the joint resource problem agreed in the latest review. This is an order-sharp, uniform-in-memory-size small-power frontier, NOT exact optimal coefficients or an exact finite-power optimizer. The positive bounds on transition asymmetry and kinetics are fixed physical parameters. This note reconstructs the proof prepared in the interrupted preceding integration attempt.

## 1. Setting and main result

Use the reciprocal pulse model of [Access-constrained computational equivalence](Access-constrained%20computational%20equivalence.md) and [Exact memory order and kinetic frontiers](Exact%20memory%20order%20and%20kinetic%20frontiers.md). Fair binary autonomous telegraph X, decay r>0; fixed finite informative observation channel O at independent Poisson attempts f; arbitrary reciprocal observation-conditioned stochastic update kernels K_o and source-independent reciprocal background W. Memory-only readout, stationary law, bath energy θ=k_BT. Fixed acquisition cost E_s>0 per attempt, all resolved memory medium heat charged, source maintenance and preparation/fabrication/decoder/mark handling excluded. Same attempt rate in all memory components.

Impose at most K≥2 memory states, and on every used resolved state-changing edge (background or pulse) impose |ln(forward rate/reverse rate)|≤A for fixed A>0. Both directions may be absent. A bounds the local medium entropy increment, not the cycle affinity, flux force, global energy span, external apparatus, or individual work increments under a prescribed non-flat energy landscape. Impose a fixed total memory exit ceiling Γ>0 (background plus pulses at each source/memory state); the converse does not need this ceiling, but the construction satisfies it. Allow freely designed driven-allowed reciprocal channels as before.

Normalize time by r and work by rθ: x=f/r, s=E_s/θ, γ=Γ/r, b=P_budget/(rθ), L=ln(1/b), D_K=A(K−1), q=exp(−A). All equations below use r=θ=1 after normalization. C=E[E(X|M)^2]. G_τ=I(X_(t+τ);M_t) is comparable to C: exp(−2rτ) C/2≤G_τ≤Φ(exp(−rτ))C for fixed finite τ. Thus the order results transfer to G_τ.

**Theorem (joint crossover).** With A,γ,s and O fixed as above, there exist positive constants c,C0,b0 depending only on these fixed parameters such that for every 0<b<b0 and integer K≥2:

(i) For the supremum over irreducible joint source/memory chains,
    C_irr*(b,K) ≍ min{ b/L, b² exp(D_K)/(1+D_K)² }.

(ii) If arbitrary stationary prepared mixtures of disconnected memory components are admitted, count ALL their states in K, keep the same f, and do not charge preparation or mode selection, then
    C_mix*(b,K) ≍ min{ b/L, b² exp(D_K)/(1+D_K) }.

Here ≍ means bounded above and below by fixed positive constant multiples, uniformly over K and b in the indicated domain. Constants may differ between (i) and (ii), and need not be uniform as A,γ,s or informativeness tend to zero. Lower constructions satisfy the total exit ceiling γ. For K=1 or uninformative O, capacity is zero. For A=0 every resolved generator is symmetric on its memory coordinate, and the joint chain on each component has product fair/uniform stationary law; capacity is zero.

Consequences: fixed K,A gives Θ(b²). For D_K=cL+O(1), 0<c<1, (i) is Θ(b^(2−c)/L²), (ii) Θ(b^(2−c)/L). The crossover to order b/L is at D_K=L+ln L+O(1) for (i), versus D_K=L+O(1) for (ii), meaning that order b/L is possible iff the respective D_K is at least that threshold minus a bounded constant along a small-budget sequence. Free prepared modes change an entire logarithmic factor. The necessary and sufficient order of the minimum state allowance is Θ(L) at fixed A,γ,s. This differs from the earlier K=Θ(1/ε) law for approaching an unrestricted-affinity coefficient. The unrestricted-affinity second-order conjecture FM1(ii) is not resolved here.

## 2. Exact stationary constraints

Let p_i=Pr(M=i), w_i=E[X 1{M=i}], and u,v be the postpulse unsigned/signed rows. Then pW=x(p−u), (1+x)w=wW+xv, |v|≤u. The frozen-background resolvent gives ||w||_1≤x/(1+x). Write P_m for dimensionless memory medium power and H=D_KL(u||p). Resolved pulse-flow log-sum and stationary entropy balance imply xH≤P_m≤b−sx, hence x≤b/s. These also hold on each normalized closed component with its own conditional P_m.

For t≥0 let u_t=u exp(tW), p_t=p exp(tW), v_t=v exp(tW). Exact age mixture:
    w=∫_0^∞ x exp(−(1+x)t) v_t dt,
    p=∫_0^∞ x exp(−xt) u_t dt,
    p_t≤exp(xt)p entrywise,
    D_KL(u_t||p_t)≤H.

**Stationary mass cut lemma.** In a connected memory component with k states, sort its normalized p_1≤…≤p_k. Suppose |w_i|≤e p_i+t_0 with 0≤e<1,t_0≥0. Set
    R=e^A(1+e)/(1−e), T=(1+e^A)t_0/(1−e).
Then
    p_(i+1)≤R p_i+T,   p_1≥(R−1)/(R^k−1)−T/(R−1).              (1)
Proof: if every crossing pair of a nonempty proper sorted cut had p_high−|w_high|>e^A(p_low+|w_low|), then at each source sign every used crossing resolved channel would have strictly positive net flux from the high side to the low side. At least one is used by connectedness. Source jumps do not cross the cut. This contradicts stationary mass balance. Thus a crossing pair has the reverse inequality, giving the first bound with sorted p and the envelope. Iterate p_i≤R^(i−1)(p_1+T/(R−1)), sum and use normalization. Connectivity follows from irreducibility on the full joint support. No rate bound needed. The choice e=0,t_0=x/(1+x) improves the earlier joint-tree exponent from approximately 2KA to KA in the subcritical regime. A crude positive bound for all x follows by the same sorted cut directly on the 2k joint states: adjacent probability ratios ≤e^A since source flips are symmetric, so p_i≥2(e^A−1)/(e^(2kA)−1). This is a normalized component bound, not an absolute prepared weight.

**Weighted resolvent lemma.** For positive p, write ||z||_(p^-1)^2=Σ_i z_i²/p_i. Cauchy–Schwarz for a stochastic kernel B gives ||zB||_((pB)^-1)≤||z||_(p^-1). With B=exp(tW) and p_t≤e^(xt)p, Minkowski on the age integral yields
    C ≤ [x/(1+x/2)]² Σ_i u_i²/p_i.                               (2)
Indeed ||v||_(p^-1)≤||u||_(p^-1). If p_min≥d>0, choose a>1 and split u_i/p_i at a. The high set has u mass h≤min(1,(H+1)/ln a), since its KL contribution is ≥h ln a and complementary terms sum to at least −1 (pointwise t ln t≥−1/e with p weights). The low part of Σu²/p≤a; the high part is ≤h²/d. Hence
    C ≤ [x/(1+x/2)]² [a+min(1,(H+1)/ln a)²/d].                 (3)
For component averaging one can replace the square by the first power. These are all-f inequalities, not fits.

## 3. Irreducible upper bound

Use b small and x>0 (x=0 has no information), L=ln(1/b). We need a refined mass cut error of b/L rather than b. For a state with p_i≤√b, set L_i=ln(1/p_i)≥L/2. For 0≤t≤L_i/(2x), p_t(i)≤exp(−L_i/2). Binary relative entropy gives u_t(i)≤2(H+ln2)/L_i. For the remainder of the age integral use u_t(i)≤1. Thus
    |w_i|≤ [x/(1+x)] [2(H+ln2)/L_i+exp(−(1+x)L_i/(2x))]
          ≤ M b/L.
Here x(H+ln2)≤b(1+ln2/s), and the tail is at most (b/s)b^(1/4)=O(b/L). For p_i>√b, the uniform L1 bound gives |w_i|≤x≤(√b/s)p_i. Hence a global envelope with e=√b/s,t_0=M b/L for fixed M depending only on s, uniformly over finite generators.

Put D=D_K. If exp(−D)≥M0 b/L for sufficiently large fixed M0, then K=O(L) at fixed A, and R^K/e^(AK)≤2 for small b by K√b→0. From (1), for k≤K,
    p_min≥(1−q)exp(−D)/2−T/(R−1)≥c0 exp(−D)
with c0=(1−q)/4 after choosing M0 sufficiently large. Here T/(R−1)=O(b/L) uniformly since A>0 fixed. Take d=c0 exp(−D) in (3), a=d^(-1/2). Since x(H+1)≤b(1+1/s),
    C≤const b² [d^(-1/2)+1/(d ln²(1/d))]
     ≤const b² exp(D)/(1+D)².
The last inequality uses d≤c0<1 and boundedness of sqrt(d)(1+ln(1/d))² on (0,c0]. No K or rate factors are hidden.

Independently the cap-free reciprocal pulse converse (Autonomous refresh and pulse access §3) implies C≤(5x+2P_m)/ln(1/x)≤const b/L at small b, uniformly in K. If exp(−D)<M0 b/L, then D≥L+ln L−ln M0. The function exp(D)/(1+D)² is increasing for D≥1; at this threshold b² exp(D)/(1+D)²≥const b/L. Hence the universal logarithmic bound suffices in the remaining region. This proves the upper bound in (i) uniformly over K, including arbitrarily rapidly growing K.

## 4. Construction: bounded-bias reciprocal ladder

For integer m≥1 choose memory 0,...,m. Background rates i→i−1 at d>0 and i−1→i at qd for 1≤i≤m. Fix d≤γ/[2(1+q)], independent of b,m. On a selected observation o, swap labels 0 and m and fix all others; otherwise identity. Both kernels symmetric, so pulse medium heat is zero and pulse transitions reciprocal. Let a_±=O(±1,o), choose a_+>a_- (possible for informative O), put ρ=(a_++a_-)/2>0, κ=(a_+−a_-)/2>0. Perfect observation is a_+=1,a_-=0. Total exit cap holds for x≤γ/2. For m=1 pulse and background may be parallel resolved channels.

Write J=a_+[Pr(X=+1,M=0)−Pr(X=+1,M=m)]+a_−[Pr(X=−1,M=0)−Pr(X=−1,M=m)] and J_s with the minus sign before the second term. Then
    J=ρ(p_0−p_m)+κ(w_0−w_m),
    J_s=κ(p_0−p_m)+ρ(w_0−w_m).
Let Δ=e_m−e_0 (row unit vectors). Exact stationary identities:
    pW=−xJ Δ,    w=xJ_s Δ(I−W)^(-1),
    d p_i−qd p_(i−1)=xJ,   i=1,…,m,
    p_i=q^i p_0+(xJ/d)(1−q^i)/(1−q),
    P_actual=x(s+A m J).
The last equality is exact dimensionless power: every background edge carries net current xJ down the ladder, dissipating A per net jump; pulse swaps have zero medium heat. The complete background cycle cost is charged. Flat energies plus auxiliary work Aθ per downhill edge are admissible; a sloped energy landscape plus compensated writes is another realization. A cap on local medium heat is not a cap on write work in the latter realization, or on cycle affinity.

Since |J|,|J_s|≤ρ≤1, normalization gives p_0≥(1−q)(1−xm/[d(1−q)]). Uniformly when xm→0, p_0−p_m≥(1−q)p_0−x/[d(1−q)]≥positive constant for small x. Also |w_0−w_m|≤x/(1+x). Therefore J,J_s are bounded below by positive fixed constants for all m≥1 in this regime. In particular p_m≤q^m+x/[d(1−q)].

The difference (Δ(I−W)^(-1))_m is uniformly positive in m. Couple two ladder copies started at m and 0 by common up/down Poisson clocks and reflecting endpoints. Order is preserved, so P_m(M_t=m)−P_0(M_t=m)≥0 for every t (here P_i denotes a law started at state i, not power). For 0≤t≤1/(4d) the former is ≥exp(−dt) and the latter ≤qdt (at least one upward attempt required); difference exceeds 1/2. Integrate against exp(−t) to obtain lower bound (1−exp(−1/(4d)))/2. Consequently w_m≥c1 x and
    C≥w_m²/p_m≥c2 x²/(q^m+x).                                    (4)
Constants depend only on A,d,O. The joint generator is irreducible and reciprocal. Uniformity does not require an approximation to a deterministic age clock.

For fixed attempt rate rather than fixed mean power, (4) and (1) with e=0,t_0=x/(1+x), together with C≤||w||_1, give C*(x,K)≍x²/(exp(−D_K)+x) at small x: use m=min(K−1,ceil(ln(1/x)/A)). This auxiliary comparison does not price work.

For the actual budget choose
    m=min{K−1, ceil((L+ln L)/A)},    x=b/(s+A m).
Then P_actual≤b (J≤1), xm→0 uniformly and x≤γ/2 for small b. If m=K−1, x≍b/(1+D), q^m=exp(−D), and (4) gives a constant times min{b/(1+D), b² exp(D)/(1+D)²}. Since D≤L+ln L+A, its first term is at least a constant times b/L. If m is clipped, q^m≤b/L and x≍b/L, so C≥const b/L. This proves (i) lower bound with a single physical family.

## 5. Prepared-mode frontier

A stationary joint chain may be a mixture over connected memory components. Each has a fair conditional input prior because the source is autonomous and irreducible and the component cannot change. Normalize within components, weights λ_c; their state counts sum to at most K. Attempt rate common. Total C and P_m average, D_KL(u||p)=Σ λ_c H_c (component weights unchanged).

If exp(−D_K)≥M1 b, apply simpler envelope |w_i|≤x/(1+x)≤b/s within each component. Equation (1) with R=e^A gives p_min,c≥(1−q)exp(−D_K)−const b≥d=c0 exp(−D_K) for sufficiently large fixed M1. In (3) use h²≤h, a=d^(-1/2), and average:
    C≤x² [d^(-1/2)+2(Σ λ_c H_c+1)/(d ln(1/d))]
     ≤const b² exp(D_K)/(1+D_K).
The cap-free log upper applies to mixtures as well. For exp(−D_K)<M1 b the second term is ≥const b/L since exp(D)/(1+D) is nondecreasing for D≥0. This proves (ii) upper bound.

For K≥3 choose an active connected ladder with m=min(K−2,ceil(L/A)) steps and one frozen inactive state. Count all labels. Prepare active with probability λ=min(1,s/(A m)), independently of the source. Use common x=b/(2s). Acquisition consumes b/2 everywhere; weighted memory heat λ x A m J≤b/2. Inactive state zero score; active satisfies (4) since xm→0. Thus
    C≥const min{b/(1+A m), b² exp(A m)/(1+A m)}.
Clipping at L/A suffices for b/L; if unclipped, A m=D_K−A costs only a fixed factor. For K=2 the irreducible ladder already supplies the same order because D_K=A fixed. This proves (ii) lower bound. The logarithmic improvement is not a claim about a free ergodic gate. Preparation probability tends to zero with growing depth; actual initialization/switching costs and pathwise constraints can alter the answer. The inactive label counts in K; mode selection is independent of the input.

## 6. Finite-budget certificates and limits

For a proposed b and x∈(0,b/s], put H_bound=(b−s x)/x. For any cutoff p_i≤h∈(0,1), the age proof bounds
    |w_i|≤x/(1+x)[2(H_bound+ln2)/ln(1/h)+exp(−(1+x)ln(1/h)/(2x))].
Above h use |w_i|≤[x/((1+x)h)]p_i. Insert these e,t_0 into (1) when e<1, or use e=0,t_0=x/(1+x). Take the maximum positive lower mass certificate including the crude joint cut bound. Apply (3) for any a>1. Take also C≤1, C≤x/(1+x); the earlier rate-capped count-mixture Jensen bound gives, for background ceiling γ,
    C≤x(γ+x)/[(γ+x)(x+2)+1].
For perfect observation the exact posterior-cut/Abel inequality of the finite-memory note gives C≤(x/2)(1−1/K): each positive or negative sign list has at most K−1 states since Σw=0, and their u masses sum to at most one. Apply the cap-free entropy bound when ln(1/x)≥10. Each certificate is valid at the specified x and b; supremum of the minimum over x gives a valid irreducible outer bound. Optimizing cutoffs can tighten it. The ladder's finite stationary identities give exact feasible lower scores at any x satisfying actual power and rate budgets; solve the two current equations as a 2×2 system after the background resolvent. No numerical global finite-b optimum is certified. Constants can be loose at relevant powers.

The unrestricted-affinity second-order rate remains open. Neither exact simultaneous K,Γ coefficient, uniform A→0/∞, vector-mode converses, physical feedback/timing nor actual chemical/electronic implementation are solved. Fixed per-edge ratios permit growing cycle affinity A m and, in one realization, growing global energy span. An independent global bound may exclude the ladder. Do not equate local asymmetry, dissipated power, energy span and chemical free energy.

## 7. Prior-art leads and targeted comparison from the preceding research cycle

- Hellman–Cover, Learning with Finite Memory (1970), DOI 10.1214/aoms/1177696958, author-hosted paper https://www-ee.stanford.edu/~hellman/publications/04.pdf: fixed two-hypothesis iid testing, long-run error and bounded likelihood-ratio range; likelihood-ordered neighboring transitions and exponential memory dependence are established. Their reducible automata with absorption under fixed hypotheses differ from closed preparation modes independent of a switching source. Their parameter is observation likelihood-ratio range, not local physical heat. Their Comments on Automata in Random Media (1970) is a related switching-hypothesis lead; subsequent tracking automata need a full survey.
- Maes–Netočný, Heat bounds and the blowtorch theorem (2012/2013), arXiv:1207.1122, §II Corollary II.2 and §III Proposition III.1: extremal path heats bound stationary occupations; kinetics select paths. Direct antecedent of crude joint probability bound. The present refined mass cut works on the memory marginal with a small posterior envelope and couples it to arrival entropy. Generic stationary concentration bounds are not claimed new.
- Liang–De Los Rios–Busiello, Thermodynamic Bounds on Symmetry Breaking in Linear and Catalytic Biochemical Systems (PRL 132, 228402, 2024; arXiv:2212.12074), main text and supplement I.2: path-based stationary concentration and coarse-grained selection bounds. Thermodynamic Space of Chemical Reaction Networks, arXiv:2407.11498, supplies related affinity/concentration feasibility principles and potential chemical realization leads.
- Dobrynin–Stroujkova, arXiv:2611.20248v1 (November 2026): held-sensor log prediction cost and memory hierarchy, distinct access mechanism. Earlier reciprocal-pulse cap-free upper bound is a dependency, not a new claim for their model.
- Horowitz–Esposito (2014), arXiv:1402.3276: partial entropy balance; Sun–Cyr (2018/2019), arXiv:1806.06243: age scores. Weighted L2 contraction, KL contraction, stationary cut balance and geometric birth–death laws are established tools.

The previous research cycle reported targeted source inspection, not exhaustive novelty clearance. These references are retained for referee follow-up; this retry is a repository integration, not a fresh full-text literature review. Candidate contribution is the combination yielding uniform-in-K matching power and logarithmic factors, and the distinct prepared-mode frontier. No claim of definitive priority.

## 8. Evidence and next gate

Run python 04_Experiments/check_bounded_bias_frontier.py. Rerun successfully during integration retry: 32 exact rational reciprocal stationary models, sorted cut/mass and weighted resolvent assertions plus floating entropy checks; 24 exact ladder generators with perfect/noisy observations and current/heat identities; matched-budget ladder illustrations at b=10^-4,10^-8,10^-16,10^-32 with acquisition included, conservative power allocation and no optimization. All assertions passed. The numerical illustrations are not evidence of practical optimality. The uniform theorem is analytical, not a fit.

Independent referee gate: check uniformity in K in the refined mass cut, normalized prepared components, exact ladder current and monotone coupling, and both log factors. Complete theorem-level novelty comparison and consolidate the pulse manuscript. Next meaningful extensions: price preparation/switching or bound global affinity/energy span; derive certified finite-power frontiers. No merge, publication or author contact.

## 9. Review additions (2 December 2026, labelled; proofs unchanged)

From the [independent review](../05_Research_Journal/Review%20of%20bounded-bias%20joint%20frontier%202026-12-02.md). No errors were found; these are clarifications.

- **Cut lemma, k=1.** There is no proper cut; (1) holds trivially since p_1=1.
- **Kinetic certificate of §6.** Uniformize W at the background ceiling γ and apply Jensen to the count mixture. Conditional on n background events since the last pulse, the squared source factor is ((γ+x)/(γ+x+1))^(2(n+1)), so
      C ≤ Σ_(n≥0) [x/(γ+x)] [γ/(γ+x)]^n [(γ+x)/(γ+x+1)]^(2(n+1)) = x(γ+x)/[(γ+x)(x+2)+1].
  A total exit ceiling implies the background ceiling.
- **Citation correction.** Maes–Netočný Prop. III.1 is the blowtorch indeterminacy statement (kinetics can reverse the occupation order of states that are not heat-ordered), not an occupation bound. Their Cor. II.2, path-heat bounds on ρ(x)/ρ(y), already implies the e=0 mass bound up to the joint-state doubling.
- **Additional antecedents.**
  - Owen–Horowitz, Size limits the sensitivity of kinetic schemes, Nat. Commun. 14, 1280 (2023), arXiv:2112.07777.
  - Leighton–Rivest, Estimating a probability using finite memory (O(1/n) law).
  - Berg–Ordentlich–Shayevitz, arXiv:2312.15225 (limited-memory inference survey).
  - Hellman–Cover, Comments on automata in random media, Probl. Peredachi Inf. 6(2) (1970). It leaves Markov switching hypotheses open.
  - arXiv:2407.11498 is now Phys. Rev. X 16, 041026 (2026).
  - Dobrynin–Stroujkova's abstract states that at bounded rates two states give P² and three suffice for log order; compare that rate constraint explicitly with the per-edge bias constraint here.
- **Finite budget.** The §6 outer certificate and an optimized ladder sandwich the irreducible optimum within a factor of 4–41 for b from 1e-4 to 1e-12, s∈{1,20}, A∈{1,3} (`04_Experiments/bounded_bias_finite_gap.py`). No prepared-mode advantage appears at those budgets for the tested constructions. The hidden constants scale roughly like 1/(s+D)² in s; a uniform-in-s statement is open.
