# Referee report F: rare-observation prediction and reciprocal pulse memories

Snapshot: `$ROOT` = the research snapshot (branch `research/interface-continuation-20261130` at a7ce0db, which contains main up to 6c4780d). Read-only; nothing in the repo was modified. Paths below are relative to `$ROOT`.

## 1. Summary

- **Citations.** The prior-art premise is real. arXiv:2611.20248 exists, and its Supplement S11 poses exactly the two open questions that RO1 and RO2 claim to answer. I confirmed this in the PDF text myself. The Petkov (Hexagon) and Gorle–Weissman preprints also exist.
- **Correctness.** I re-derived every core inequality I was asked to check and found no mathematical error:
  - RO1, the cap-free two-state bound;
  - RO2, the clipped-entropy bound at η=1;
  - the pulse logarithmic bound;
  - the sharp coefficient and the zero-horizon constant ln2−π²/24;
  - FM1, the posterior-cut / lower-Riemann-sum argument, and (1−1/K) for the squared score;
  - the mechanism of the bounded-bias upper bound and lower construction.
  The proofs are short and fairly elegant. Numerical spot checks agree with them.
- **Significance.** The results are modest, not field-changing:
  - RO1 and RO2 close two narrow gaps that the preprint itself flagged. RO2 only matters in the edge case η=1. Each proof is about half a page.
  - The pulse results form a coherent asymptotic package: a sharp constant, a 1/K state law, a kinetic ceiling, and local-versus-global affinity crossovers. But the logarithmic mechanism belongs to Dobrynin–Stroujkova (D–S). The constant is "ideal age-information integral ÷ θ ln(1/f) per record", and its numerical value can be extracted from Gorle–Weissman. The regime is extreme: the asymptotics need f/r ≪ 10⁻⁹, and the repo's own numerics show the constant is approached only like L^{-1/2}, where L = ln(1/f).
  - The link to a "unified theory of physical computation" is weak.

## 2. Citation-existence verification

| Source | Result |
|---|---|
| arXiv:2611.20248 | **Exists.** "Logarithmic thermodynamic cost of prediction from rare observations", Andrey V. Dobrynin and Anastasia Stroujkova. v1 only, submitted 15 Nov 2026, cond-mat.stat-mech. I downloaded the PDF (24 pp.) and extracted its text. **S11 "Limitations" reads verbatim:** "For η<1, the universal power bound can be proved without an exit cap by the modification noted in Section S5. The two-state quadratic theorem uses the cap at every η. At perfect accuracy η=1, the cap is needed for the uniform theorem. Whether it can be removed in that case, and whether the two-state quadratic bound survives without it, remain open questions." The repo describes the premise accurately. It also correctly concedes three points: the η<1 removal is already in the paper (S5), the joint-readout log bound is the paper's own (S7.2), and the paper itself anticipates RO4 ("only the stronger quadratic restriction for n=2 relies on readout from M alone"). |
| Petkov, hexagonmath.org/2611.00656v1 | **Exists.** "State complexity of rare-switching tracking: universal bounds and sharp counter tradeoffs", Samuil Petkov, Hexagon v1, 19 Nov 2026. Abstract matches the repo's description (state count is the resource; no thermodynamic claim). I read only the abstract and title page. |
| Gorle–Weissman, arXiv:2610.27737 | **Exists.** "Information, Estimation, and Prediction for Discrete Memoryless Channels via Poissonization", v1 20 Oct 2026, v2 21 Oct 2026. Its abstract covers finite-state processes sampled at Poisson times. I did not read its Sec. 12.3.1 or Eq. (214)–(219). However, the closed form the repo attributes to it, c(f)=r/[2(f+r)]·[ψ(1+f/2r)+γ_E+2ln2], agrees with ∫f e^{−ft}Φ(e^{−rt})dt to 15 digits in my own mpmath check. It is therefore at least mathematically correct, and its slope at f=0 gives ln2−π²/24. |

No fabricated citation was found in this cluster.

## 3. Results table

| Result | Statement (short) | My verification | Significance | Novelty |
|---|---|---|---|---|
| RO1 (`03_Theory/Rare observations without rate caps.md` §2) | Held-sensor model, 2-state memory, any finite rates: \|E[Y\|M=i]\| ≤ ηx(1+x), x=f/r. Hence C_M ≤ η²x²(1+x)² and Θ(P²) without a cap. | **Correct**, re-derived by hand. (a) Mass balance at (z,i) gives u_z ≤ 2(k_z+f)p_i; the key trick is that the entrance rate is bounded by the *total* rate k_z, so a fast exit also pulls occupancy down. (b) Barrier: (m−g)' ≤ k_z(2p_i−m) ≤ −k_z(m−g), so Grönwall makes the comparison rigorous even at the touching point. (c) Resolvent integral gives p_iηx(1+x). Random search over 20k models with η=1 and rates 10⁻⁴…10⁵: max ratio 0.99977, tight as x→0. The sharpness claim η²x² is confirmed. | Answers open question 2 of S11. Shows the 2→3 state threshold is not an artifact of the rate cap. | New as far as I can tell, but elementary: a short modification of the preprint's S8.3–S8.4. |
| RO2 (same note, §3) | Logarithmic bound G ≤ (Φ(q)η/r)·max(7/E_s, 4/θ)·P/ln(rE_s/P), uniform in memory size and rates, valid at η=1 and for joint readout. | **Correct**, all steps checked by hand. The clipped remainder is ≥ −2min(a,b)\|l\| ≥ −2max(a,b)/e, using \|ηc_i\| ≤ a+b. Then come the tail-set bound h₊+h₋ ≤ J_T/[T(1−e^{−T})], positivity of K_z, and the constants (2L(L+1)(e^{−L}+e^{−L/2}) = 1.49 < 4 at L=10). | Closes open question 1, but only at the edge case η=1 (the preprint already handles η<1 without a cap). Gives η-uniform constants. | Narrow technical improvement (truncating the KL) of the preprint's S5–S7. |
| RO4 (§5) | With joint (Z,M) readout, 2 states reach the log order. | Not re-derived. The script passes, and the S9 reproduction matches K₃=4.0953×10⁻⁴ and 3/4. | Clarifies that the threshold depends on readout. | Anticipated by D–S S7.2; only the explicit construction is new. |
| Pulse log bound (`Autonomous refresh and pulse access.md` §3) | Poisson pulses with Y-conditioned reciprocal kernel: C_M ≤ (5f+2P_m/θ)/(r ln(r/f)). | **Correct.** Checked the identities pW=f(p−u) and b(rI−W)=f(v−b), σ_p=fD(F‖F^T) ≥ fD(u‖p), the KL coarse-graining, and the constant 3+2ln2 < 5. My exact check of the two-state attaining family matched s, t and C_M/f → η²/[4h₀(r+d)²]. | Same mechanism as D–S in a different access model. | Adaptation of D–S S7 combined with Strasberg et al. 2017's arrival-KL. |
| Sharp coefficient (`Sharp pulse asymptotics.md` §1) | lim G*ln(P_ref/P)/P = θ⁻¹∫₀^∞Φ(qe^{−rt})dt. At τ=0 this is (ln2−π²/24)/(rθ) ≈ 0.28191/(rθ). | **Correct.** The constant comes from s=e^{−rt}, ∫₀¹Φ(s)/s ds = Σ1/(4j²(2j−1)) and partial fractions; numerically 0.2819136638 both ways. Upper bound: checked p_t ≤ e^{ft}p, the binary-KL step h ln(h/(e·a)), D_L, and Jensen on the (p,b) perspective over the exact age mixture; all remainders are uniform in the architecture. Lower bound: checked z/a=(d/(d+r))^j, the Riemann sum, and the legitimacy of the limit order. | Clean, sharp. Physical reading: information per record (the known age-MI integral) divided by θ ln(1/f) per record. Approach is extremely slow: the repo's own numerics give about 0.38 of the limit at L=20 and 0.62 at L=100. | The number itself is not new (it is the Gorle–Weissman / AoI ideal benchmark). The new part is the matching thermodynamic converse within the declared model. |
| FM1 (`Exact memory order and kinetic frontiers.md` §§1–3, 5) | K-state coefficient = best (K−1)-node lower Riemann sum of (1/r)∫F(z)dz, F=g(z)/z; squared score gives (a²/2rθ)(1−1/K). | **Correct.** Cut inequality: rows outside S carry m<t and W_ji ≥ 0; rows inside have row-sum into S ≤ 0. Abel summation reproduces Σ(z_{j−1}−z_j)F(z_j). At least one state lies below the cutoff, so there are at most K−1 nodes. Uniform partition and Cauchy–Schwarz give 1−1/K; brute-force K=3 gives 0.33333. Log-score K=2 optimum: 0.131161, i.e. 46.525% of I₀, reproduced. | The most interesting new mathematics in the cluster: a topology-uniform finite-memory optimum. It is still a coefficient-limit statement only. | Cut/ordering is Hellman–Cover 1970 in spirit; the 1/K law parallels Leighton–Rivest. The thermodynamic cut together with the arrival-KL budget appears to be new. |
| Kinetic ceiling Γ (same note) | Exact region with I_Γ; squared score gives C_Γ=(a²/2rθ)·2Γ/(2Γ+r). | Geometric-series formula checked. The general count-mixture/uniformization upper bound was only skimmed. | Moderate. | Uniformization is classical. |
| Bounded bias (`Bounded transition bias and joint resource frontier.md`) | With per-edge \|ln ratio\| ≤ A and D=A(K−1): C ≍ min(b/L, b²e^D/(1+D)²) uniformly in K; prepared modes give (1+D) instead. | **Upper-bound mechanism checked:** (i) sorted-cut lemma, which works for any crossing pair because of the sorting; (ii) refined envelope \|w_i\| ≲ b/L for p_i ≤ √b, via the age integral and binary KL; (iii) p_min ≳ e^{−D}; (iv) weighted resolvent C ≤ x²Σu²/p, split at a=d^{−1/2}, which yields the (1+D)² factor from KL; (v) above threshold, the cap-free log bound. **Lower bound:** checked the ladder current identities and the monotone-coupling argument (by reading, not line by line). | Correct order law, but driven by a modeling choice (see §4). | Mass bound ≈ Maes–Netočný Cor. II.2 / Hellman–Cover; related in spirit to Owen–Horowitz. The new part is how the pieces are glued, including the log factors. |
| Global cycle affinity B | C ≍ min(b/(s+L), b²e^B/[s(s+B)]) for K ≥ 3. | Only the converse was skimmed: J ≤ e^B U, then the weighted resolvent bound. Looks right. The construction was not checked. | Nice contrast between local and global driving. | Force lemma is Schnakenberg / Liang et al. |

All six check scripts ran and passed in the provided venv: check_pulse_sharp, check_rare_observation_interfaces, check_finite_memory_frontier, check_bounded_bias_frontier and check_global_cycle_frontier. I did not run check_pulse_finite_memory or the .js script. My own scripts are in `agentwork/F/`.

## 4. Errors, gaps, overclaims

I found no mathematical error. The problems are about scope, interpretation and physics.

1. **Stale overstatement in the same note.** `Rare observations without rate caps.md:72` says the held-value protocol "makes a third physical state necessary… even when arbitrary finite transition speeds are allowed." That only holds for memory-only readout. The note's own §5 (`:84–96`) contradicts it, but line 72 was never revised in place.
2. **"Audited" is self-audit.** `Rare observations…md:76` ("upgraded to *Proved, audited*"), `01_Literature/Dobrynin and Stroujkova 2026.md:13`, and every review in `05_Research_Journal` are AI-agent checks (Claude/Codex), not independent ones. Even so, my independent re-derivation agrees with them on correctness.
3. **The "2 vs 3 states" comparison misattributes the cause.** `Autonomous refresh…md:108` says the pulse model needs two states "as opposed to three in the held-sensor memory-only model". RO4 shows a held sensor with joint readout also needs only two. What changes the threshold is whether a fresh-versus-stale distinction is reader-accessible, not pulse access as such. The note half-acknowledges this. In addition, at the coefficient level two states reach only 46.5%.
4. **The physical regime of the sharp coefficient is extreme.** The attaining construction needs ln(1/f) ≫ m·ln(1/δ) + E_s/θ, i.e. f/r ≲ 10⁻⁹ to 10⁻²⁰. The finite-L numerics (Review 2026-12-01 `:47–56`) show convergence about like L^{−1/2}. The proved upper-bound remainder O(ln L/L) cannot be tight at second order. So the "sharp constant" does not predict anything at plausible budgets, and FM1(ii), the finite-power problem, is the decision-relevant question and remains open. `Sharp pulse asymptotics.md:14–16` states the theorem without this caveat. The caveat appears only in the journal.
5. **The constant's provenance.** `Sharp pulse asymptotics.md:16, 91, 111` present I₀ without saying that its value is the known ideal benchmark. The originality audit (`Scientific originality audit 2026-12-02.md:20–24`) later concedes this. The theorem note should be revised to match.
6. **The bounded-bias constraint depends on representation.** The cap A applies to abstract CTMC log-rate ratios. The attaining ladder's swap pulse (0↔m) is symmetric, so it has zero "medium heat", yet in an energy-landscape realization it costs θAm per swap. The collision note concedes this (`Conditioned collision…md:42`). The crossover law therefore holds for one declared realization (flat energies plus per-edge auxiliary driving), not as a physical law about bounded driving.
7. **Prepared modes are an accounting artifact.** `Bounded transition bias…md:18–23` ("free prepared modes change an entire logarithmic factor") depends on uncharged preparation of non-ergodic mixtures. Similarly, the irreducible attainment in the global-cycle note (`Global cycle affinity…md:31`) uses an arbitrarily slow bridge, so the chain is irreducible only nominally and has unbounded mixing time. Both are mathematically valid suprema but physically weak.
8. **Pulse thermodynamics is a convention.** In the pulse model, the Poisson trigger (a timer) is free except for E_s per attempt. Y-conditioned kernels are charged by LDB as if they were ordinary single-bath channels. That is consistent with bipartite stochastic thermodynamics (Horowitz–Esposito), since Y is autonomous and unaffected. The collision note (§§1–2) supplies a Strasberg-style realization with unit-preparation cost D(k‖μ) ≈ ln(1/f), which supports the leading term. Clock and trigger costs remain outside the boundary. This is disclosed but should be stated prominently.
9. **"Θ(1/ε) state and rate orders" hold only in the coefficient limit.** `Exact memory order…md:143`: at realistic budgets the unoptimized designs do not improve with K (review `:27–35`).
10. **Dependencies not checked by me:**
    - the O(f²) comparator in Access-constrained §3, on which FM1 relies for noisy access (FM1 for perfect observation of a binary source does not need it);
    - the kinetic count-mixture upper bound;
    - the RO4 exact lag moments;
    - the anonymous-iid converse;
    - Gorle–Weissman Sec. 12.3.1 text;
    - Petkov beyond the abstract;
    - Hellman–Cover and Leighton–Rivest full texts (judged from the repo's notes and my own knowledge).
11. **Scope drift.** The repo's own audit admits that this family has no formal link to the rest of the "unified theory" (Review 2026-12-01 `:72–77`).

Process note: before the coordinator's correction arrived, I installed pypdf into a scratch directory (not committed) to extract the preprint's text. Nothing was installed elsewhere.

## 5. Strongest and weakest

**Strongest**
- RO1: a short, correct, sharp-constant answer to an explicitly posed open question.
- FM1: the posterior-cut and Abel argument gives a topology-uniform exact K-state coefficient. It is the most original mathematics here.
- The sharp-coefficient converse: a careful uniform-remainder proof with honest limit ordering.

**Weakest**
- The physical meaning of the bounded-bias and prepared-mode results, because both depend on a chosen representation or accounting.
- The extreme regime of every "sharp" statement.
- RO2's marginal importance: η=1 is a measure-zero edge case once η<1 is already cap-free.
- No connection to a unified theory.
- The proliferation of near-duplicate notes and labels, which makes the material hard to referee.

## 6. Publishability and recommendations

- **RO1 + RO2 (+RO4 table).** Correct, but best handled by **contacting Dobrynin–Stroujkova**, with the user's approval as the repo rules require, for inclusion in their v2, or by posting a short arXiv note. A standalone journal paper is marginal: each answer is a half-page modification of their proofs. A formal "Comment" would require their paper to be published first.
- **Pulse package** (sharp coefficient + FM1 + kinetic ceiling + local/global affinity crossover). Could become a **solid PRE or J. Stat. Mech. paper** if:
  - (a) it is rewritten compactly with one notation and one model;
  - (b) it credits D–S for the mechanism, Gorle–Weissman and AoI (Sun–Cyr) for the benchmark integral, Strasberg et al. 2017 for the arrival-KL inequality, Hellman–Cover and Leighton–Rivest for cut/ordering and 1/K-type laws, Maes–Netočný, Owen–Horowitz and Liang et al. for occupation/force bounds, and Murugan–Huse–Leibler for proofreading-like discrimination of fresh versus stale;
  - (c) it states the f/r ≪ 10⁻⁹ regime and the L^{−1/2} approach up front;
  - (d) it is checked by a human expert.

  Ideally it would also include at least a partial FM1(ii) finite-power result, which would make it physically predictive. Still et al. 2012 (nostalgia bound) gives only O(f) work here and does not imply the ln(1/f) cost, so the cost mechanism is consistent with that literature and not subsumed by it.
- **IEEE-IT.** Only after reframing as finite-state tracking under a divergence-rate (arrival-KL) budget. That framing is plausible but not done.
- **Novelty verdict.** These are mostly incremental extensions of one preprint plus classical tools. They are correct and competently scoped in the theorem notes, but overstated in places in summaries and audits ("first manuscript core", "Proved, audited").
