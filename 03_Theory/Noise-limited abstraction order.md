# Noise-limited abstraction order (S27)

**30 November 2026 UTC; baseline 713f071. Reviewer contribution (second agent), not author-reviewed or externally refereed.** This note answers, in a restricted but exact form, the fixed-tolerance question left open by S24 ([Parallel physical interfaces](Parallel%20physical%20interfaces.md), Priority 2 in [Research priorities](../05_Research_Journal/Research%20priorities.md)): how much temporal statistics must an abstraction of an upstream mechanism keep so that every downstream bank of noisy physical readers performs within ε?

**Answer (S27).** When the readers' total coupling B is bounded, an abstraction that keeps the joint statistics of the input and at most k samples is ε-sufficient for every bank of such readers. The required order k depends only on B and ε, not on how many readers there are, their rates or their sampling times. The bound is exactly tight in the binary case. Read as a converse: separating two order-k-matched mechanisms by ε requires B^{k+1}e^B/(k+1)! ≥ ε². Hence B ≥ min{1, ((k+1)! ε²/e)^{1/(k+1)}}, which is about (k+1)ε^{2/(k+1)}/e for large k (Stirling), provided this is below 1.

The proof is a standard noise-damping (low-degree Fourier / chi-square) argument. The mathematical ingredients are known (O'Donnell, *Analysis of Boolean Functions*, ch. 2–4; contraction coefficients). The candidate contribution is the formulation: physical abstraction order controlled by the readers' interaction strength. A novelty check is pending.

## Setting

Two upstream mechanisms A and B, each a stationary process (X_t, Z_t), with Z in a finite alphabet. There are n readers. Reader j samples Z at time −s_j and outputs V_j through a row-stochastic kernel K_j(z,v), using a fresh independent draw. The ages s=(s_1,…,s_n) have any joint law μ that is the same for A and B and independent of the upstream. This covers the S23 refresh bank (independent exponential ages) and deterministic or coincident sampling times. The final labeled law is

    U(x,v) = ∫ E[1{X_0=x} Π_j K_j(Z_{−s_j}, v_j)] dμ(s).

**Order-k agreement.** A and B agree to order k if, for every set S of at most k readers and all ages, the laws of (X_0, (Z_{−s_j})_{j∈S}) coincide. This is equality of the mixed laws M_m of S23 for m≤k. For k≥1 it fixes each sampled marginal π_j (π_Z under stationarity). For k≥2 it fixes the pair law T, hence every individual reader's S16 work and activity.

**Reader coupling.** With π_j>0 the common sampled marginal, take the singular value decomposition of K_j relative to π_j and q_j=π_jK_j:

    K_j(z,v)/q_j(v) = 1 + Σ_{i≥1} σ_{ji} φ_{ji}(z) ψ_{ji}(v),

with φ_{ji} orthonormal and mean zero in L²(π_j) and ψ_{ji} orthonormal in L²(q_j). Define the coupling

    a_j = Σ_{i≥1} σ_{ji}² ‖φ_{ji}‖_∞²  ≤  I_{χ²}(Z;V_j)/min π_j,

where I_{χ²}=Σσ² is the chi-square mutual information of reader j at its sampled marginal. For a binary symmetric reader of a uniform binary symbol, K(z,v)=(1+βzv)/2, this gives a_j=β_j² exactly.

## Theorem S27

If A and B agree to order k ≥ 1, then for every bank as above. (For k=0 assume, in addition, common sampled marginals π_j. Omit outputs with q_j(v)=0.)

    TV(U_A, U_B) ≤ sqrt( e_{>k}(a_1,…,a_n) ) ≤ sqrt( Σ_{m>k} B^m/m! ) ≤ sqrt( e^B B^{k+1}/(k+1)! ),   B = Σ_j a_j,

where e_{>k} = Σ_{m>k} e_m is the tail of the elementary symmetric polynomials. Consequently:
- every one-time decision loss with values in [0,1] has Bayes risks within this TV;
- for X=±1 the normalized MMSE capacities differ by at most 4·TV;
- individual reader work and activity are identical when k≥2.

**Proof.** Fix the ages and expand each kernel. The product Π_j K_j(z_j,v_j)/q_j(v_j) is a sum over index vectors (i_1,…,i_n), each with support S={j: i_j≥1}, of Π_{j∈S} σ_{ji_j} φ_{ji_j}(z_j) ψ_{ji_j}(v_j). After taking E[1{X_0=x}·], a term with |S|≤k depends only on the law of (X_0, Z_S), so it is the same for A and B. Hence

    ΔU_s(x,v) = Π_j q_j(v_j) Σ_{|S|>k} Σ_{i∈[≥1]^S} Δ_{S,i}(x) Π_{j∈S} σ_{ji_j} ψ_{ji_j}(v_j),

    Δ_{S,i}(x) = (E_A − E_B)[1{X_0=x} Π_{j∈S} φ_{ji_j}(Z_{−s_j})].

The functions Π_j ψ_{ji_j} are orthonormal in L²(Π_j q_j), a probability on v. By Cauchy–Schwarz and Parseval,

    Σ_v |ΔU_s(x,v)| ≤ ( Σ_v ΔU_s(x,v)²/Π_j q_j(v_j) )^{1/2} = ( Σ_{|S|>k,i} Δ_{S,i}(x)² Π_{j∈S} σ_{ji_j}² )^{1/2}.

Both expectations in Δ concern an integrand bounded by 1{X_0=x} Π‖φ‖_∞, and the X_0-marginal π_x is common, so |Δ_{S,i}(x)| ≤ 2π_x Π_{j∈S}‖φ_{ji_j}‖_∞. Summing over i factorizes into Π_{j∈S} a_j. Hence Σ_v|ΔU_s(x,·)| ≤ 2π_x e_{>k}(a)^{1/2}. Integrate over μ (triangle inequality), sum over x and halve.

Maclaurin's bound e_m(a) ≤ (Σa)^m/m! gives the B form. The tail bound uses Σ_{m>k} B^m/m! ≤ B^{k+1}e^B/(k+1)!. For any loss with values in [0,1] and any decoder, |E_A − E_B| ≤ TV, so the infima differ by at most TV. Squared loss with actions in [−1,1] lies in [0,4]. ∎

**Tightness.**
1. *Exponent and constant (static tuples):* take n=k+1 binary symmetric readers with common β. Let A have X_0·Π_j Z_j=+1 and B have it equal to −1, with all proper sub-tuples uniform; both agree to order k. Then TV = β^{k+1}, which equals the bound. This is checked exactly in the script. It shows sharpness over matched tuples. It does **not** show sharpness within stationary processes matched at all ages (target T2).
2. *Temporal realizations are far from extremal.* In the S24 n=3 witness (β=1/2), A and B agree to order 2. Their bank TV is exactly |τ|/2 = 40031/549580896 ≈ 7.28e-5, against the bound β³=1/8. Since Δ is linear in the mixed-moment difference, the realized gap is controlled by the temporal parity moment E_ages[X_0 Π Z] ≈ 1.17e-3, not by β alone.

**Corollary S27b (fan-out refresh trees).** Take an S25 network in which every non-root node has exactly one parent (a tree hanging from root Z, with no merging), and any finite set of queried nodes. Conditional on all clock histories, each queried node traces back to a unique first-level refresh event, which reads Z at one time. Draws at distinct events are independent. So the queried tuple is a product, over the distinct first-level events e, of channels C_e from one root sample to the outputs of the subtree under e.

Data processing for χ²-information gives I_{χ²}(Z; C_e output) ≤ I_{χ²}(Z; first-level output). For a binary root this means a_e ≤ a of the first-level kernel. Apply S27 conditionally on the clocks, then average.

Hence TV ≤ sqrt(e_{>k}(a)) with at most one term per queried node: B ≤ Σ_{queried nodes} a_{first-level kernel above it}. For a general root, a_e ≤ I_{χ²}(Z;first-level)/min π. Deeper noise only helps, but this bound does not exploit it. Networks with merging nodes (multi-parent kernels) are not products over root samples and are not covered.

**S27c (staleness; partial answer to target T1).** Assume each upstream is a stationary finite Markov chain with full state H, and X a function of H. Let s_min be the newest sampling age. By the Markov property, X_0 depends on the whole bank only through H_{−s_min}. Write ε_x(h,s) = P(X_0=x | H_{−s}=h) − π_x and m(s) = E_{h∼π} Σ_x |ε_x(h,s)|.

Split U(x,v) = π_x U_V(v) + D(x,v), where D is the X-dependent part.
- (i) Σ_{x,v} |D(x,v)| ≤ E_s[m(s_min)] for each mechanism.
- (ii) Expand the S27 coefficients with 1{X_0=x} = π_x + ε_x(H_{−s_min}). The X-dependent part of the difference obeys the product bound
  Σ_{x,v} |D_A − D_B| ≤ E_s[m_A(s_min) + m_B(s_min)] · sqrt(e_{>k}(a)).
- (iii) For a loss in [0,1], the value of information G = R_0 − R lies in [0, ½Σ|D|], where R_0 is the prior risk. Hence
  |R_A − R_B| ≤ min{ TV bound of S27, ½ max(E m_A, E m_B) }.

For a reversible chain with spectral gap g, Σ_x|ε_x(h,s)| ≤ sqrt((1−π_h)/π_h) e^{−gs}, so m(s) ≤ sqrt(N) e^{−gs}, with N the number of full states. When A and B differ, use g = min(g_A, g_B). For independent Exp(λ_j) refresh ages, E e^{−g s_min} = Λ/(Λ+g), with Λ = Σλ_j. Therefore

    |R_A − R_B| ≤ min{ sqrt(e_{>k}(a)),  ½ sqrt(max(N_A,N_B)) Λ/(Λ+g) }.

This links coupling, total refresh rate (hence S16 work and activity, which scale with λ), upstream mixing and hidden state count.

**Open.** Whether the risk itself obeys the product bound. The obstacle: a change of the V-marginal changes risk at a rate equal to the posterior deviation ||P(X_0|v) − π||, and the age reweighting given v prevents a uniform mixing bound on that deviation. A decoder told the ages (a genie) does obey the product form conditional on the ages. The real decoder is not told them.

## Physical reading

For a thermal binary reader with interaction energy −J_j z v and Boltzmann refresh, β_j = tanh(J_j/θ). Hence

    B ≤ Σ_j (J_j/k_BT)².

The binary symmetric channel capacity is C_j = Σ_{m≥1} β_j^{2m}/(2m(2m−1)) ≥ β_j²/2 nats, so also B ≤ 2Σ_j C_j. Consequences in the declared model:

- **ε-sufficient abstraction order.** k(ε,B) = min{k: Σ_{m>k} B^m/m! ≤ ε²}. For B≤1 this is O(log(1/ε)/log log(1/ε)). In general k+1 ≥ max{e²B, 2log(1/ε)/(1−e^{−2})} suffices, since then (eB/(k+1))^{k+1}e^B ≤ e^{−(k+1)(1−e^{−2})} ≤ ε²; so k = O(B + log(1/ε)). It does not depend on the number of readers, on their refresh rates or on the upstream state count.
- **Cost of exploiting high-order temporal structure.** A bank that separates two order-k-matched mechanisms by TV ≥ ε needs B^{k+1}e^B/(k+1)! ≥ ε², so B ≥ min{1, ((k+1)!ε²/e)^{1/(k+1)}}. Strong coupling is therefore needed for high-order structure. The resource is interaction strength or channel capacity, not dissipated work: S24 shows that work and activity rates can stay bounded when rates λ_j are small.
- **What S24 means.** Its exact arbitrary-order obstruction survives only because B grows with n (n readers at fixed β). At fixed total coupling, high-order discrepancies are damped super-exponentially in the order.

## Scope and limits

- The bound holds for any upstream (hidden or not, Markov or not) and any sampling-time law that is independent of the upstream and common to A and B. It does not cover adaptive, feedback or upstream-triggered sampling.
- Within a fan-out tree, queries that reuse an intermediate node's draw are absorbed into the channel C_e (S27b). Not covered: merging (multi-parent) nodes and readers whose draws are shared across different root samples. Extending to general DAGs is open.
- The B-form is not claimed tight for large n. Only the n=k+1 binary case is shown sharp.
- a_j depends on the sampled marginal. For general alphabets a_j ≤ (|Z|−1)ρ_j²/min π_j, with ρ_j the maximal correlation. This can be loose.
- Coupling energy is a design parameter, not a dissipated resource. Converting B into a work or free-energy cost of preparing the readers is not done here.
- Novelty: the inequality is a direct application of known Boolean-analysis and SDPI tools. What is offered is the use of reader coupling as the resource that controls the order an abstraction needs.

**Prior art (targeted search by a subagent, abstracts and selected texts; not exhaustive).** The mechanism is established; no verbatim statement of the n-free, inhomogeneous, all-tests form with side information X was found.
- k=n−1, binary: TV = Π|β_j| is Matsui's piling-up lemma (EUROCRYPT 1993).
- Bounded independence plus noise:
  - Haramaty–Lee–Viola (CCC 2017; ECCC TR16-169), and Lee–Viola (ECCC TR17-167);
  - Derksen–Ivanov–Lee–Viola, *Pseudorandomness, symmetry, smoothing I* (CCC 2024, arXiv:2405.13143), whose Lemma 8 gives closeness of noisy k-wise-uniform distributions in TV.
- Closest in substance, the noisy-leakage security of masking: t-wise matched share laws plus independent per-share noise give a distinguishing advantage that decays as a product of per-share noise. See Prouff–Rivain (EUROCRYPT 2013), Duc–Dziembowski–Faust (EUROCRYPT 2014), Dziembowski–Faust–Skórski (TCC 2016) and Masure–Standaert (CRYPTO 2023).
- General channels: Efron–Stein decomposition and maximal-correlation contraction (Mossel, GAFA 2010).

S27 should therefore be cited as "an elementary Fourier/L² lemma in the spirit of bounded independence plus noise and noisy-leakage masking." The project's claim is limited to the physical interpretation: the abstraction order is controlled by the interaction strength of downstream readers, and the S24 obstruction is damped as a result. The structural analogy is that a mechanism matched to order k is "k-probing secure" against its readers.

Verification: [check_noise_abstraction.py](../04_Experiments/check_noise_abstraction.py) (random general-kernel cases, exact binary tightness, and the S24 exact gap).

**Review revision (Codex adversarial check, 30 November 2026).** S27, S27b and S27c were confirmed. Corrections applied above:
- k≥1, or common sampled marginals;
- tightness shown only for static tuples;
- the large-B order bound and the converse wording;
- tree draw reuse;
- g=min(g_A,g_B).

## Status clarification (1 December 2026)

The earlier open questions are partially resolved in [Quantitative interface continuation](Quantitative%20interface%20continuation.md): the product risk bound holds for fair binary classification with autonomous telegraph input, and merging DAGs are covered behind an independent noisy-access boundary when budgeting distinct root refresh events rather than final outputs. Arbitrary losses, direct root access, correlated draws and feedback remain outside those extensions. [Autonomous refresh and pulse access](Autonomous%20refresh%20and%20pulse%20access.md) prices coupling in work units under an autocorrelation envelope and positive minimum reader rate; the unrestricted case is open. [Access-constrained equivalence](Access-constrained%20computational%20equivalence.md) places the reader model in a shared physical realization framework.
