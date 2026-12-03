# Referee report, cluster E: dynamical interfaces, composition and abstraction order ("Paper 2")

Independent referee, 2 Dec 2026. Read-only review of the snapshot. Paths below are relative to the research snapshot (branch `research/interface-continuation-20261130` at a7ce0db, which contains main up to 6c4780d). My own check scripts are in `checks/E/` (in this review folder) (s16check.py, s24check.py, s27check.py, misc.py, loaded.py).

## 1. Plain summary

The cluster asks which summary of an upstream stochastic device is enough to predict task performance and mean resource cost (work, activity) in a stated class of downstream contexts. The contexts are compensated thermal "refresh" readers that copy a noisy symbol at Poisson times, arranged in series, in parallel or as feedforward DAGs.

I found **no mathematical errors** in anything I checked. I re-derived S16, S17, the S18 transfer rule and TV bounds, the S19 traces, S20, S24 (including its effect size), S27, T1, and the arithmetic of both T2 constructions. I rebuilt the 48/96-state S24 chains and the S16 hidden-memory cascade from scratch. S16, S24 and S27 also passed independent numerical tests.

Almost all the mathematics is elementary or classical:
- exponential-age sampling, i.e. resolvents;
- KL contraction of the pair law;
- rational and Loewner realization theory;
- weighted-automaton equivalence;
- k-wise-independent parity constructions;
- the standard Parseval/Cauchy–Schwarz bound for "bounded independence plus noise".

The repository's own later audits mostly admit this. The real contribution is a coherent resource-accounting layer on top of these tools, plus a few clean scoped lemmas (T1 age damping, the T2 autonomous lower family, the S17 work-probe identifiability). It is a modest, honest step toward the central question for one narrow, hand-designed context class. It is not yet a theory of substitution.

## 2. Results table

| Result | Statement (short) | My verification | Significance | Novelty / closest prior work |
|---|---|---|---|---|
| S16 refresh formulas | U_R=λ(λI−Q_Xᵀ)⁻¹UK. A_R=λ[1−ΣT_Z(λ)_ij⟨K_i,K_j⟩]. W_R/θ=λΣT_Z(λ)_ij KL(K_i‖K_j). Joint law of (current Z, current R) is T_Zᵀ K. | **Verified by hand**: the H(K_i)−H(K_j) terms cancel because both margins of T equal p_Z. **Verified numerically**: a full (x,h,r) chain with hidden memory and non-Markov Z (errors ≤1e-15). The compensation work equals the reader heat. | Correct and useful bookkeeping. | Resolvent / random-time sampling (Meyn–Tweedie). Thermal copying cost (Ouldridge et al. 2017). Bipartite entropy balance (Horowitz–Esposito 2014). The specific KL-of-pair-resolvent formula is a natural derivation, probably unpublished in this exact form, but small. |
| S16 transfer rule / closure | T_R(μ)=μ/(μ+λ)diag(p_R)+λ/(μ+λ)Kᵀ D_{μ,λ}(T_Z) K, with D a divided difference. (U,T,W,A) is closed under serial refresh cascades. | **Verified by hand** (convolution of two exponential ages; equal-rate branch T−λT′). Numerically verified at μ≠λ and μ=λ. | Correct. Closure is close to tautological: each stage reads one sample per refresh, so the output pair law depends only on the input pair law. | Composition is closed because back-action is removed by fiat (compensation); see §3. |
| S17 converse | Equal incremental work for all positive binary K at one rate λ implies equal T_Z(λ). Plus U-recovery and Laplace uniqueness. | **Verified by hand** (determinant argument: 49≠27). | A nice small identifiability observation: resource probes see oriented off-diagonal pair mass. | This is full abstraction / testing equivalence relative to a chosen test class (De Nicola–Hennessy; Larsen–Skou probabilistic testing). That framing is not cited in the note. |
| S18 | Rational degree ≤n, 2N+1 samples. TV-robust substitution with work slack θελlog(1/κ). | Degree argument and TV/oscillation bounds checked. The work bound is correct because ΔT has zero total sum. | Correct; the hypothesis sup_t TV(B,B′)≤ε is not checkable from data (acknowledged). | Standard rational realization (Ho–Kalman, Loewner). |
| S19 | Counterexamples: (i) U,W,A equal but T differs (29/55 vs 1/2); (ii) trace(T) equal but T differs; (iii) pair law equal but three-time law differs. | (i) traces checked by hand. (ii) and (iii) only via the repo script, which passes. | Correct and expected. | (iii) is the pairwise-independent (a,b,ab) parity trick: classical. |
| S20/S21 | Conditional transport polytope. 1−tr T ≥ TV(U,V). Rate-cap strengthening 1/12+1/(12(K_max+2)). | Example T=[[23,7],[7,23]]/60 reproduced. Rate-cap inequality algebra checked. Divergence/flow balance not re-derived. | Valid outer relaxations. Not shown to be tight. | Elementary coupling/log-sum; Dechant-type transport. |
| S22/S22′/S26 | Fixed-posterior co-design of a bit plus a reader. | Skimmed. The review revision (S22′) makes the asymmetry non-optimal under a budget. | The surviving lesson is "downstream observation prices upstream speed". | Not novel in spirit (Govern–ten Wolde resource allocation). |
| S23 | Parallel bank law via mixed laws M_n. Converse via multivariate Laplace transforms. Order bound N₁+N₂−1. | Argument checked; standard span-stabilization. | Correct. | Tzeng 1992; Ito–Amari–Kobayashi 1992; Heller 1965; aggregated CTMC (Fredkin–Rice, Rydén). OOM/PSR (Jaeger; Littman–Sutton–Singh) define exactly these test probabilities. |
| S24 parity hierarchy | Reciprocal flat-energy chains agree through order n−1 (incl. U, T, W, A) but differ at order n. The n=3 bank separates them. | **Independently rebuilt** the 48/96-state chains plus 3 readers (384/768 states). τ=1.45678e-4 (claimed 40031/274790448 ✓), c=0.0714298 ✓, P=0.285719 ✓. B gives τ≈1e-15. Capacity 2.1510e-8 ✓. Capacity formula re-derived. | Correct but tiny: capacity 2.15e-8, Bayes risk gap/TV = τ/2 = 7.3e-5. "No finite order suffices" follows directly from unbounded hidden state count plus the S23 bound; it is expected. | Temporal embedding of k-wise-independent parity (Matsui piling-up; k-wise independence). The new part is the thermodynamically admissible realization with matched W, A. |
| S27 | Order-k agreement ⇒ TV ≤ √e_{>k}(a) ≤ √Σ_{m>k}B^m/m! | **Re-derived** (SVD expansion, low-order terms cancel, Cauchy–Schwarz + Parseval, ‖φ‖∞ bound, e_m ≤ B^m/m!). Static tightness (n=k+1, β^{k+1}) checked. My own random test with non-binary alphabets and k-wise-matched perturbations: max TV/bound 0.28, no violation. | Correct. A one-paragraph lemma. | **Folklore.** The binary case TV(T_ρμ,T_ρν) ≤ √Σ_{\|S\|>k}ρ^{2\|S\|} is the standard L² Fourier-tail argument (O'Donnell ch. 2). It needs no Bonami–Beckner/hypercontractivity. It is the same mechanism as bounded-independence-plus-noise (Haramaty–Lee–Viola) and noisy-leakage masking (Prouff–Rivain; Duc–Dziembowski–Faust). The extension to general alphabets with side information X is routine (Efron–Stein/SVD). I did not confirm a verbatim prior statement of this exact form. |
| T1 | Fair binary X, autonomous telegraph input: \|R_A−R_B\| ≤ E[e^{−r s_*}]·√e_{>k}(a) = Λ/(Λ+r)·√… | **Verified by hand**. R=(1−‖F‖₁)/2 for a fair prior, so the V-marginal drops out. The conditional-mean factor applies at the newest age. | A clean, correct small lemma linking refresh rate to damping. | Elementary; likely new only in this setting. |
| T2 scheduled / autonomous | Scheduled: order-n moment gap ≥3/8; risk gap ≥585/4096. Autonomous: N=256n² exponential readers, risk gap ≥11/32 for all odd n. | **Arithmetic checked**: Doob bound <1/8; Chebyshev 1/32; bad-event sum 5/32; covariance β²(1−μ²)λ/(λ+g); parity of the masked tuple = X₀ for odd n. | The most substantive construction in the cluster: a constant gap with lower orders matched at all lags. It costs B=64n², phase rate ~n² log n and 2^N bank states. Necessary coupling is ~n by the S27 converse, so the gap between n and n² remains (acknowledged). | Parity/k-wise ideas are classical; the construction appears new. Not novelty-cleared. |
| T3 | Merging DAG behind independent noisy first-layer events. | Argument checked (data processing). | Correct, scoped. | Routine. |
| T4 | W_bank/θ ≥ Σβ_j²λ_j g/(λ_j+g), so B ≤ (1/g+1/λ_min)W/θ. Counterexample to a universal price. | Verified (1−P ≥ g/(λ+g); β·atanh β ≥ β²). | Trivial one-liner. It hinges on an imposed λ_min. | — |
| Loaded vs insulated (Classical realization §A) | Matched (a,b): the loaded design has strictly lower activity. The work ordering flips between λ=2 and λ=0.1. | **Independently rebuilt** the 8-state chains. All quoted a, b, W, A at both λ reproduced to 1e-15. | A useful caution: the compensated (insulated) composition theorem does not rank uninsulated optima. | Direct instance of retroactivity/insulation (Del Vecchio–Ninfa–Sontag 2008; Barton–Sontag 2013). Correctly attributed. |
| Θ(1/ε) state complexity (B2–B4) | Approximating the normalized readout work 1−P(λ) uniformly over all λ>0 within ε: ≤2⌈1/ε⌉ states suffice; some targets need >n≈1/(96ε). | Loewner factorization re-derived; rank ≤ rank Q. σ_min(L) > 1/(12n) confirmed numerically for n=2,3,4,6 (0.089, 0.053, 0.037, 0.023). Quantile argument checked. | Mathematically meaningful as sup over targets of min N, but physically near-vacuous: the lower family needs probe rates down to 256^{−1/(96ε)}. Essentially Kolmogorov-type approximation of a spectral measure by atoms. | Loewner/Mayo–Antoulas; Stieltjes-measure quantization. |
| Θ(log 1/ε) fixed band (C1–C2) | On band [3,6] with exit cap 5/4: O(log 1/ε) upper bound, Ω(log 1/ε) lower bound. | Taylor remainder q^{d+1} checked. Cauchy-inverse lower bound not re-derived (relies on the repo's script and its review). | Θ holds only in order. Constants differ ~67×. The lower bound bites only for ε ≤ e^{−82} (repo's own C revision). | Markov–Stieltjes/Gauss quadrature; Beckermann–Townsend singular values. Classical. |

Not checked by me:
- the S19 three-time t²/6 coefficient (I trusted the script);
- the S21 flow-balance algebra and the S22 optimizer;
- the C2 Cauchy-inverse constants;
- Constructive reduction §3–4 (path-KL bound; skimmed only; it is a standard CTMC likelihood-ratio argument);
- the rare-pulse sections of "Autonomous refresh" §3 (outside the core of this cluster).

## 3. Errors, gaps, overclaims (file:line)

No hard mathematical errors found. The issues are framing and scope.

1. **Composition holds by construction of the context class.** `03_Theory/Dynamical interfaces for physical composition.md:19`: "compensate changes of E_R on all upstream transitions… preserving their original marginal dynamics". This removes retroactivity by fiat, so closure under serial composition (`:57`) is what insulation buys, not a discovered property. The note should say this up front and cite Del Vecchio–Ninfa–Sontag there, not only in a different note. `Classical realization and physical loading.md:28–38` shows that loaded designs can beat compensated ones.
2. **"Minimal/necessary" (`Dynamical interfaces…:61–73`) is full abstraction relative to a chosen test family.** That family is all positive binary K, exact incremental work, known p_Z and Q_X. Name it as testing equivalence / full abstraction, and cite Larsen–Skou and De Nicola–Hennessy. The note already disclaims minimal dimension, which is good.
3. **S24 framing.** `Parallel physical interfaces.md:24,42`: "Arbitrarily high temporal order matters" is correct but expected once hidden state count is unbounded (the S23 N₁+N₂−1 bound). The effect is 2.15e-8 in capacity, a squared quantity; the risk/TV gap is 7.3e-5. Report the TV/risk gap, not only the capacity. `Review of S23-S26…:19` already says this; the manuscript outline should adopt it.
4. **S27 headline wording.** `Noise-limited abstraction order.md:5`:
   - "not on how many readers there are": true only at fixed *total* coupling B=Σa_j. At fixed per-reader quality, B grows linearly in n, so the order needed grows with n. Line 89 says this; line 5 should too.
   - "The bound is exactly tight in the binary case": only for static tuples with n=k+1 (line 53). Not for stationary processes, not for large n.
   - The coupling a_j uses ‖φ‖∞², so it can be as large as I_χ²/min π (line 23). The bound becomes vacuous for skewed marginals.
   - The lemma does not use any temporal structure: time enters only through the mixed laws. "Noise-limited abstraction order" is therefore a renamed static lemma.
5. **S27 novelty.** Lines 7, 98 and 108 are appropriately modest. But `00_Research_Vision/Project goal and targets.md:28` presents the S27 converse in bold as a pillar of "Paper 2". It is a contrapositive of a folklore inequality and should not be a headline result.
6. **Project completion test not met.** `Project goal and targets.md:38` requires matching upper/lower bounds on ε-sufficient order in ≥2 physical resources. The status is:
   - coupling: O(n²) achievable versus ~n necessary (`Autonomous refresh and pulse access.md:37`, acknowledged);
   - work pricing (T4, `:50–56`): needs an imposed λ_min and a mixing envelope, and the converse is a one-line rearrangement.
   So the goal is not achieved; `06_Manuscripts/Resource-constrained computational abstraction.md:17` describes it fairly.
7. **Θ(1/ε) quantifiers** (`Classical realization…:80`). The claim is meaningful: worst case over targets of unbounded size, with any stationary finite Markov competitor, uniformly over λ>0 in normalized per-refresh work. But:
   - it depends on probe rates spanning 256^{n}, i.e. exponentially slow measurements;
   - it uses a per-refresh normalization that weights slow probes equally;
   - it involves no informative task.

   The text admits most of this. "Paper II necessity result" (`:40`) oversells. The fixed-band Θ(log 1/ε) (`:104`) is Θ "in order only" with an e^{−82} threshold (`:110`). Present it as a qualitative separation. The upper bound (Markov–Stieltjes/Gauss quadrature) and the lower bound (Beckermann–Townsend) are classical.
8. **S22 preserved overclaim.** `Joint posterior-dynamical design.md:137` still reads "a positive result about joint physical co-design" for fixed-G asymmetry. The revision at `:142` and §4 shows that under a budget, asymmetry is dominated. The lesson reduces to "slow down the memory when it is read". Mark :137 as superseded.
9. **Realizability is the real open problem and is not addressed.** `Dynamical interfaces…:119` says the achievable (U,T,W,A) set is open. That is a positive/thermodynamically constrained stochastic realization problem: Anderson's positive-real lemma, Picci, Heller cone conditions, positive realization (Benvenuti–Farina). Only Heller appears, and only in the audit table. The cluster's theorems sit around this core question but do not attack it.
10. **Physical-evidence caveat.** Compensation work, "resolved" channels and refresh kernels are ideal constructs. No encoding/decoder/control cost is included, and the decoder in T2 (rounding an average of N=256n² signs) is unpriced. This is acknowledged repeatedly, but it means none of the resource statements are device claims.

## 4. Strongest and weakest

**Strongest:**
- S16 + S17 together: a correct, exactly verified formula expressing incremental readout work/activity as linear contractions of the oriented pair resolvent, plus the observation that work probes alone identify T(λ). This is clean and teachable.
- T1, the age-damped product risk bound: short, correct and genuinely uses the dynamics.
- The T2 autonomous family: a constant classification gap with all lower orders matched at all lags, with explicit resources.
- The loaded/insulated example: correct and conceptually important.

**Weakest:**
- S27 as a headline: a folklore lemma relabeled.
- S24's effect size as a "finding".
- The Θ(1/ε)/Θ(log 1/ε) results: classical approximation theory in a physically vacuous regime.
- The proliferation of S-numbers around one compensated-reader model.
- "Necessity" statements that hold relative to a test class the authors designed.

## 5. Assessment as a research program

The central question is: when can one component replace another in a class of contexts while preserving task performance and resources? The cluster gives a **correct, internally consistent answer for one class**: stationary CTMCs with autonomous input, compensated (insulated) thermal refresh readers, mean resources. In that class:
- serial contexts need (U,T,W,A);
- parallel/DAG contexts need mixed laws up to an order set by the graph;
- noisy banks need order k(ε,B).

This is the standard "coarsest congruence for a context class" programme from process algebra, here combined with stochastic thermodynamics. Compared with the relevant fields:
- **Stochastic realization (Anderson, Picci, Heller, Ho–Kalman):** S18 and S23 are textbook. The genuinely hard part, characterizing which descriptors admissible devices can realize and at what resource cost, is untouched.
- **PSR/OOM (Jaeger; Littman–Sutton–Singh):** M_k are exactly OOM test probabilities; the repo recognizes this.
- **Probabilistic and approximate bisimulation (Larsen–Skou, Desharnais et al., Kiefer):** the cluster's equivalences are coarser, testing-style equivalences relative to restricted contexts. It adds resource coordinates but no metric or algorithmic theory comparable to bisimulation metrics or HMM TV-distance computation (Kiefer).
- **Tzeng:** S23 is Tzeng/HMM equivalence; acknowledged.
- **Retroactivity:** the closure theorem presupposes insulation, which Del Vecchio–Ninfa–Sontag identified as the price of modularity. §A correctly reproduces that tension.

Verdict: a real but small step. As a paper, honestly framed, it would be a modest physics-of-information contribution. Suitable framing: "resource-aware testing equivalences for insulated stochastic readout networks, with exact work formulas, robust substitution bounds and a parity lower family". No new mathematics should be claimed. Rate it roughly a workshop paper or a short J. Phys. A / PRE note after consolidation, not a foundational advance. The agents' internal reviews were largely accurate on correctness and increasingly honest on novelty. The headline framings (project-goal table, S27 "answer", Θ claims) lag behind those reviews.

## 6. Recommendations

1. Recast S16–S17/S23 explicitly as full abstraction / testing equivalence for a stated context class, with insulation as an explicit hypothesis. Cite Larsen–Skou, De Nicola–Hennessy and Del Vecchio–Ninfa–Sontag in the main note.
2. Demote S27 to a cited lemma ("standard L² Fourier-tail / bounded-independence-plus-noise bound"). Fix the wording at `Noise-limited…:5` (fixed total B; static tightness only). Report TV/risk effect sizes everywhere.
3. Put the effort on the one open problem with real content: **thermodynamically admissible realization of (U,T)**, i.e. a positive-realization question with resource costs. Start from the positive-realization literature (Anderson; Benvenuti–Farina; Heller cone conditions) before writing more examples. Alternatively, close the O(n) vs O(n²) coupling gap for autonomous banks.
4. Replace or qualify the Θ(1/ε) "necessity result" language. Present Θ(log 1/ε) as a qualitative separation with classical antecedents cited at theorem level (Markov's theorem, Beckermann–Townsend).
5. Mark `Joint posterior-dynamical design.md:137` as superseded by S22′.
6. Get an external human referee before any manuscript. A theorem-by-theorem comparison against Kiefer's HMM/approximate trace-equivalence work and the PSR/OOM literature is still owed.
7. Price the decoder and the insulation hardware, or state prominently that all "resource" statements exclude them.

Supporting check scripts (independent of the repo's): `checks/E/{s16check,s24check,s27check,misc,loaded}.py`.
