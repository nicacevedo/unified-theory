# Review of autonomous access and sharp pulse results (1 December 2026)

Reviewer: third agent (Claude), with an independent Codex referee pass (read-only; "no concrete errors" on the sharp upper bound, entropy accounting, T2 constants and anonymous converse) and a whole-repository structural audit by a subagent. Scope: the three commits on `research/interface-continuation-20261130` (a7d2a22, 1efa889, 467bce9 = PR #1), checked against `main` 6c4780d and the [project targets](../00_Research_Vision/Project%20goal%20and%20targets.md). Author results remain unrefereed externally. This note records verification, corrections to how the results were summarized, one new quantitative finding and the next decisions.

## 1. Verification verdicts

All three check scripts were rerun on the branch (SymPy 1.14, fresh venv): `check_interface_continuation.py`, `check_autonomous_access.py`, `check_pulse_sharp.py` pass. Proof steps were re-derived by hand:

| Result | Verdict | Notes |
| --- | --- | --- |
| RO4 exact lag-memory moments (Quantitative continuation §1) | Correct | Three moment equations re-derived from the flip rates. |
| T1 product bound for fair-binary Bayes risk (§2) | Correct | Needs X autonomous from the full upstream state, as stated. |
| T2 autonomous family, gap ≥ 11/32 (Autonomous refresh §1) | Correct | Chebyshev 1/32, max age 1/16, flip/redraw 3/64, memory mismatch 1/64; total 5/32. R_B = 1/2 via sign symmetry and Fourier expansion. |
| T4 coupling ≤ (1/g + 1/λ_min) W/θ (§2) | Correct | Uses β atanh β ≥ β² and the autocorrelation envelope. |
| Pulse log bound C_M ≤ (5f + 2P_m/θ)/(r ln(r/f)) (§3) | Correct | Constant 3 + 2 ln 2 < 5; the max(5/E_s, 2/θ) step uses P = fE_s + P_m, which is valid. |
| Two-state pulse attainment (§3) | Correct | s, t and the background work were re-derived. |
| Sharp coefficient, upper bound (Sharp pulse §1) | Correct | p_t ≤ e^{ft} p by variation of constants; Jensen over the exact age mixture; remainders are uniform in memory size. |
| Sharp coefficient, lower bound | Correct | The limit order (T_age, then d and m, then δ, then f) is legitimate. Pulse medium heat is O(f) because the rows are identical. The ln(1/f) cost is carried by the exit edge. |
| Zero-horizon value ln 2 − π²/24 | Correct | Partial fractions, the alternating harmonic series and ζ(2). |
| Anonymous iid converse TV ≤ sqrt(B/(2n²(1−β_max²))) (Sharp pulse §2) | Correct | Coupling, the χ² bound on KL, Pinsker, and the halving from U_B = (U_A + U_D)/2. The cap β_max < 1 is probably removable for the n² order (noiseless anonymous sampling still needs Ω(n²) samples), but this is not checked. |

No mathematical error was found in the statements as written in the notes. The problems are in interpretation and in how the results were summarized (§2).

## 2. Corrections to the cycle summary (not to the notes)

1. **The convergence chart is mislabelled.** Rows "8, 32, 128, 512" in the summary are the stage rate d, not memory sizes. `check_pulse_sharp.py` uses m = 12d stages, so the memories have 2m+1 = 193, 769, 3073 and 12,289 states. The values are Riemann sums of uniform-rate chains in the δ→0 and f→0 limits.
2. **"Two memory states suffice for optimal scaling"** is true for the Θ(P/ln) *order* only. The best two-state coefficient is max_d Φ(d/(1+d))/d = 0.1312/(rθ), which is **46.5 %** of the sharp coefficient (§3).
3. **"Complete asymptotic optimization over an unrestricted finite-memory class"** overstates the scope. The class excludes Y-dependent background dynamics (held or continuous coupling), simultaneous jumps, feedback, multiple baths, time-dependent protocols and non-reciprocal pulse channels. The note itself is correctly scoped; the summary is not.
4. **The T2 resource table omits the upstream kinetics.** Besides N = 256n² readers, the hidden phase must refresh at g = Nλ = 8192 n² ⌈log₂(4096 n²)⌉ in units of the input rate, and the upstream memory M at γ = 64N. For n = 3 this means N = 2304, λ = 512, g ≈ 1.2×10⁶ and γ ≈ 1.5×10⁵. "Zero intrinsic dissipation" is true, but the construction relies on a timescale separation of about six orders of magnitude.
5. **What T2 exploits.** Because the phase is scrambled much faster than the tuple changes or readers refresh, the bank effectively takes many quasi-iid samples of a quasi-static latent tuple. That is S27's static-tuple separation made stationary, not exploitation of genuinely temporal high-order correlations. "Passive dynamics can expose high-order structure" should read "a fast-scrambled, slowly redrawn latent can be estimated by a large autonomous bank". The hidden state count is exponential (4n2ⁿ) against the linear S23 requirement; the state-complexity side of T2 is untouched.
6. **Physical regime of the sharp coefficient.** The limit needs ln(r/f) ≫ E_s/k_BT and ln(r/f) ≫ the O(1) per-record entropy of finite-affinity stages. For a sensing energy E_s ≈ 20 k_BT this means f/r ≪ 10⁻⁹: observations far rarer than the correlation time, and information that is tiny in absolute terms. The theorem is mathematically sharp but describes an extreme regime. In realistic regimes, acquisition and finite-stage costs dominate (§3).

## 3. New quantitative finding: finite memory and finite power

Script: `04_Experiments/check_pulse_finite_memory.py` (numerical, not a proof). Units r = θ = 1, q = 1. Sharp value I₀ = 0.281914.

**(a) Size ladder, achievable side.** These are directed stage chains with *optimized non-uniform* rates, taken in the δ→0, f→0 limit. The coefficient is c_m = max_d Σ_j Φ(Π_{l≤j} d_l/(d_l+1))/d_j.

| Memory states (one-sided) | 2 | 3 | 4 | 5 | 9 | 17 | 33 | 65 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| c_m / I₀ | 0.465 | 0.633 | 0.720 | 0.774 | 0.872 | 0.931 | 0.964 | 0.982 |

The product m(I₀ − c_m) increases slowly to about 0.33, so the deficit is ≈ 0.33/m, not O(1/m²), even with optimized rates. The optimal rates decrease along the chain, roughly d_j ≈ (m − j + 1) d_m. The likely cause is age blur: an m-stage exponential clock has age coefficient of variation at least 1/√m. Aldous and Shepp (Stochastic Models 3 (1987) 467–473) prove that Erlang is the least variable order-m phase-type distribution. The Jensen loss is roughly proportional to the conditional age variance.

**(b) One-sided records halve the state count at no leading-order loss.** Record only one sign; the blank state encodes the other sign together with "no record". Its bias is O(f), so it contributes O(f²) information. The leading coefficient is identical, with m+1 states instead of 2m+1 (checked with exact f→0 limit formulas). The two-state memory of the earlier note is the case m = 1. Consequence: the claimed "pulse 2 vs held-sensor 3" state threshold is a statement about the order; at the level of coefficients, a K-state pulse memory reaches c_{K−1}.

**(c) Finite power: slow approach.** At fixed δ > 0 each recorded pulse costs ln(r/f) + c₁, where c₁ collects the stage affinities, the exit affinity ln(d/δ) and the write heat. Adding E_s/θ to c₁ accounts for acquisition. The best regularized two-sided chain, at its optimal m and δ, reaches:

| L = ln(r/f) | 10 | 14 | 20 | 30 | 50 | 100 | 1000 | 10⁴ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| fraction of I₀ | 0.27 | 0.32 | 0.38 | 0.44 | 0.52 | 0.62 | 0.85 | 0.94 |
| optimal stages m | 3 | 3 | 3 | 4 | 4 | 6 | 16 | 32 |

The product (I₀ − coef)·√L grows slowly (0.65 → 1.64), so the approach is about L^{−1/2} up to logarithms. Heuristic explanation: resolving age with m stages costs Θ(m) entropy per record, by thermodynamic uncertainty relations for first-passage times, while the age-blur loss is Θ(1/m). Optimizing gives m ∝ √L.

These numbers come from one family (uniform-δ regularization), so they are achievable values, not optima. The upper-bound side of the second-order behaviour is open. The existing proof's remainder is O(ln L/L), which is smaller than the achievable deficit and therefore cannot be tight at second order.

**Conjecture (P1, new).** In the reciprocal pulse model:
- (i) any K-state memory has leading coefficient at most I_τ − c/K for some c > 0 (age-blur converse via Aldous–Shepp or O'Cinneide majorization);
- (ii) at finite budget, G*_τ(P) ln(P_ref/P)/P = I_τ/θ − Θ̃((ln 1/P)^{−1/2}).

Part (ii) would turn the sharp coefficient into the quantitative memory-size and distance-from-optimum relation that the cycle summary names as its next priority. Its natural tools are TUR first-passage bounds (Gingrich and Horowitz, PRL 119, 170601 (2017); Garrahan, PRE 95, 032134 (2017); to be checked) and clock-precision costs (Erker et al. 2017, already cited).

## 4. Literature gaps found in this review

- **Age-of-information mutual information.** Sun and Cyr, "Information aging through queues: a mutual information perspective" (arXiv:1806.06243), use I(current source; delivered samples) as a function of age for Markov sources. The "freely supplied timestamp" benchmark and the integrand Φ(e^{−r(t+τ)}) are exactly MI-versus-age for a binary Markov source. The AoI literature (also Kosta et al., "Age and value of information") must be cited and compared before novelty is claimed for the I_τ formula itself. The candidate contribution remains the *thermodynamic* matching bound. Abstract checked only.
- **Phase-type minimal variability.** Aldous–Shepp (1987) and O'Cinneide (Ann. Appl. Probab. 1991). These are relevant to conjecture P1(i). Abstracts and secondary sources only.
- No source found in a short search for a ln(1/f) thermodynamic cost of finite predictive memories under Poisson observations. This is not evidence of a gap.

## 5. Whole-theory structural audit (subagent; spot-checked)

- **No unified theory yet.** The benchmark and upper-image objects of [Unified computational theory](../03_Theory/Unified%20computational%20theory.md) §2–5 are used by no later result. The work falls into three local families:
  - (a) posterior-ensemble / K8 transport: S1–S8, S20–S26;
  - (b) mixed temporal laws with coupling budget B: S16–S27 and T1–T4;
  - (c) rare-observation information–power: RO1–RO5 and the pulse notes.

  Family (c) has no formal link to (a) or (b). Candidate bridge: the pulse converse and S16 both bound information retained per unit entropy through a resolved-channel KL. Making that common lemma explicit is the cheapest real unification step.
- **T5 not executed for any core result**, and **no external review** of any result. The goal document is still labelled a proposal awaiting the user's decision.
- **Drift.** About 89 register entries. Of the 9 substantive commits since the goal was set, about 7 are outside its target table, and RO labels sidestep the rule against new S-numbers.
- **Stale statements to fix** (branch line numbers):
  - Register row RO4 (line ~219) still says "leading order; upper half proved", although it is now proved exactly.
  - Register IDs T1–T4 (tracking theorems, lines 22–25) collide with targets T1–T5.
  - [Noise-limited abstraction order](../03_Theory/Noise-limited%20abstraction%20order.md) still lists the product risk bound and general DAGs as open; both are now scope-closed by T1 and T3.
  - The unified-theory note stops at §13 and quotes the superseded w ≥ 0.86.
  - The README does not link the goal document.
  - The opening sections of Research priorities date from 28 November and deprioritize what is now Paper 2.
- **Manuscripts.** Paper 1 is an accreted draft with appended corrections; its missing piece is a full-text comparison with Dechant 2022 §V, arXiv:2509.21985 and arXiv:2504.09981. Paper 2 has no draft; its missing piece is a matching temporally realized lower order plus an unconditional second-resource converse.

## 6. Recommended next directions (ranked)

1. **P1 (finite memory and second-order asymptotics).** It is directly on the stated priority, has a concrete conjecture with numerical support, and its tools are identified. Prove (i) first for directed or acyclic stage memories, then in general.
2. **Merge or close PR #1 (user decision).** The branch is internally consistent and verified. Leaving results off `main` while notes on `main` call them open creates drift.
3. **T5 novelty gate before any manuscript claim.** Add AoI (Sun–Cyr), noisy-leakage masking (already noted for S27) and phase-type clocks. Read Dobrynin–Stroujkova's supplement in full, which no pass has yet done.
4. **T2 state complexity.** Ask whether poly(n) hidden states can carry a constant-gap order-n separation under autonomous refresh. The current family is exponential, and S23 gives only a linear necessity.
5. **T2 coupling gap O(n) vs O(n²).** The anonymous iid converse shows that any improvement must use phase-correlated or index-revealing samples. Try a construction where slow phase motion makes consecutive samples reveal adjacent indices.
6. **T4 without λ_min.** Conjecture: with upstream gap g, TV ≤ F(Σ_j β_j² λ_j/(λ_j + g), N), because samples spread far apart relative to 1/g are nearly independent and lower-order matched. This would give a work-priced abstraction order with no minimum-rate assumption, at the price of state-count dependence.
7. **Stop adding scoped special cases.** Consolidate Paper II around S27 + T1 + T3 + T2 (with honest resource accounting) and Paper III (pulse thermodynamics) around RO1–RO4, the sharp coefficient and P1.
