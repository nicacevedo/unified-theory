# Review of the bounded-bias joint resource frontier (2 December 2026)

Reviewer: Claude, with an independent Codex referee pass (read-only, stdin closed) and a separate bibliographic check. Scope: commit 67a1d3a, [Bounded transition bias and joint resource frontier](../03_Theory/Bounded%20transition%20bias%20and%20joint%20resource%20frontier.md), together with the dependencies it uses: the cap-free pulse bound in Autonomous refresh §3 and the perfect-observation cut in Exact memory order. The branch was fetched; 67a1d3a is the only new commit and `main` is unchanged at 6c4780d. The remote head was confirmed with `git ls-remote`.

## Verdict

The theorem is correct as stated. All steps were re-derived by hand and checked by Codex; neither found an error.

- The irreducible and prepared-mode order laws hold uniformly in K, including the log factors (1+D)² and (1+D) and the crossovers L+ln L+O(1) and L+O(1).
- There are two minor exposition gaps, fixed by labelled additions to the note:
  - the single-state component case in the cut lemma;
  - the finite-x derivation of the kinetic certificate.
- One citation was mischaracterized (Maes–Netočný Prop. III.1).
- Two close antecedents were missing (Owen–Horowitz 2023; Leighton–Rivest).

## 1. Checks

| Item | Check | Result |
| --- | --- | --- |
| Mass cut lemma (1): flux argument, R, T, iteration, crude joint bound | By hand and Codex. 3000 random memories (2–7 states, A from 0.3 to 3, rates spanning 10^±2, state-dependent reciprocal or swap kernels, noisy channels, x from 1e-6 to 2), four envelopes each, plus a direct test that every sorted cut has a crossing pair | 0 violations |
| Weighted resolvent (2) and split (3) | Same tests | 0 violations; worst ratios 0.85 and 0.16 |
| Per-state age envelope from §3 (exact at every x) | Same tests | 0 violations; worst ratio 0.45 |
| Arrival entropy x·D(u‖p) ≤ resolved pulse EP ≤ P_m | Same tests | 0 violations. Pulse *medium* heat alone is not an upper bound; total pulse-channel EP is, as the source note says |
| §6 certificates: (x/2)(1−1/K) (perfect observation), kinetic Jensen bound, cap-free log bound | Same tests (924 perfect-observation cases; 734 cases with ln(1/x) ≥ 10). Codex derived the kinetic sum explicitly | 0 violations |
| §3 irreducible upper bound and threshold reduction | By hand and Codex: K=O(L) in the subcritical region, R^K/e^{AK}→1, choice of M0, and that the cap-free bound's hypothesis ln(1/x) ≥ 10 holds | Correct |
| §4 ladder: stationary identities, exact power x(s+AmJ), J and J_s > 0, monotone coupling, (4) | By hand. 405 independent full-joint-generator cases (m up to 10, three q and three d values, perfect and two noisy channels), with entropy production computed directly | 0 failures |
| §5 prepared modes: component averaging and the λ construction | By hand, Codex, and an exact identity check | Correct |
| Author script | Rerun | Passes. NumPy prints spurious matmul overflow warnings (macOS Accelerate); the assertions are unaffected |

Scripts: [check_bounded_bias_independent.py](../04_Experiments/check_bounded_bias_independent.py) (independent tests) and [bounded_bias_finite_gap.py](../04_Experiments/bounded_bias_finite_gap.py) (finite-budget sandwich, §2).

## 2. New finite-budget evidence

The note's §6 certificates are rigorous at every finite x and b. Taking the supremum over x gives a rigorous outer bound for the irreducible class. Optimizing the ladder over m, d and the exact-budget x gives a feasible inner bound. The setting is perfect observation with total exit ceiling γ = 1.

| s, A | b | K = 2 | K = 5 | K = 9 | K = 17 | K = 33 | outer / inner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1, 1 | 1e-8 | 1.1e-17 | 1.2e-16 | 2.8e-15 | 2.6e-12 | 6.9e-11 | 6–41 |
| 20, 1 | 1e-8 | 4.2e-20 | 1.4e-18 | 6.8e-17 | 1.6e-13 | 2.1e-11 | 7–28 |
| 1, 3 | 1e-8 | 5.2e-17 | 5.6e-14 | 9.4e-11 | 1.0e-10 | 1.0e-10 | 8–29 |

Each cell is the optimized ladder score C (inner bound). The last column gives the range of outer/inner ratios. Full output is printed by the script for b = 1e-4, 1e-8 and 1e-12.

1. **The rigorous sandwich is within a factor of 4 to 41 at every tested budget.** That is much tighter than "unknown constants" suggests. It is still not an exact finite-power optimum.
2. **Under bounded bias, extra states provably help at realistic budgets.** At s = A = 1 and b = 1e-8, the 9-state ladder (2.8e-15) beats the certificate for *every* 2-state memory (4.7e-16). The 17-state ladder (2.6e-12) beats the certificate for every memory with at most 9 states (3.2e-14). Gains continue until D ≈ L, then saturate. This differs from the unrestricted-affinity setting of FM1, where the leading-coefficient gains from K are small.
3. **There is no finite-budget sign of the prepared-mode advantage.** At every tested budget the best prepared construction (active ladder plus frozen state, λ chosen within the family) scored below the irreducible ladder with the same K. The prepared class contains the irreducible class, so this reflects the construction, not the frontier. Still, the log-factor gain is an asymptotic statement whose constants are not seen at b ≥ 1e-12.
4. **The constants hidden by ≍ depend strongly on s.** The ladder uses x = b/(s+Am), so in the subcritical regime C scales like b²e^D/(s+D)². The theorem holds s fixed. The author's illustrations show C/scale from 1.4e-4 to 0.08. A uniform-in-s statement would be the physically relevant refinement, because E_s ≈ 20θ is realistic. It is open: the upper bound's KL term does not carry the 1/s² factor.

## 3. Corrections to the cycle summary

1. **Total driving is not reduced.** The ladder's cycle affinity is Am ≈ L+ln L, the same order as one unrestricted edge with affinity about ln(1/b). The result is that a per-step cap A forces the required driving to be spread over about L/A steps, at almost no additional loss. The note says this, but the summary's "many moderate biases" message should not be read as a cheaper mechanism.
2. **The interactive numbers are order expressions, not predictions.** The widget values check out: at b = 1e-7, A = 0.75, K = 17, the crossovers are 27 and 23 states and the scales are 10^-11.02 and 10^-9.90. But the O(1) terms make the crossover state counts uncertain by about 1/A states. The 10^1.1 gap between the two scales compares formulas with different unknown constants, and §2 found no finite-budget prepared advantage.
3. **"Bounds on stationary probability ratios are not new" is understated.** With path heat at most A per edge, Maes–Netočný Cor. II.2 directly gives p_max/p_min ≤ e^{A·(path length)}. That is the e = 0 mass bound up to the joint-state doubling. The candidate contribution is narrower:
   - the refined posterior envelope;
   - its coupling to the arrival-entropy budget;
   - the matching uniform-in-K log factors;
   - the irreducible versus prepared distinction.
4. **Literature corrections** (bibliographic agent; abstract or record level unless noted):
   - **Maes–Netočný.** Prop. III.1 is the *blowtorch indeterminacy* result: for states that are not heat-ordered, kinetics alone can reverse the occupation ordering. It is not an occupation bound.
   - **Hellman–Cover, "Comments on Automata in Random Media"** (Probl. Peredachi Inf. 6(2), 1970). This exists and explicitly leaves Markov *switching* hypotheses unsolved. It is the direct precedent for the problem, not a solution.
   - **Hellman–Cover 1970, structural claims.** The specific claims (likelihood-ordered, neighbouring transitions) were not verified from text, because the author PDF is a scan.
   - **Missing antecedent: Owen–Horowitz**, "Size limits the sensitivity of kinetic schemes," Nat. Commun. 14, 1280 (2023), arXiv:2112.07777. It establishes state-count limits on steady-state response, which is the closest "more states needed" thermodynamic result.
   - **Missing antecedent: Leighton–Rivest**, "Estimating a probability using finite memory" (1983/86). It gives an O(1/n) MSE law for n-state estimators, a classical parallel to the 1/K law of FM1(i).
   - **Recent related work: Berg–Ordentlich–Shayevitz**, arXiv:2312.15225, a survey of limited-memory inference.
   - **Dobrynin–Stroujkova**, arXiv:2611.20248v1 (exists). Per its abstract, with bounded rates, 2-state memories scale as P² while 3 states suffice for log scaling. That is a different constraint (rate, not per-edge bias) and should be compared explicitly with the fixed-K Θ(b²) law here.
   - **arXiv:2407.11498** is now Phys. Rev. X 16, 041026 (2026).
5. **Correction of my own previous review.** The author's rebuttal in Research priorities is right. The optimal score is nondecreasing in K (nested classes), and the cited f = 1e-8 examples were at equal f, not equal power. "The ranking reverses" applied only to those unoptimized designs. The earlier review note now carries a labelled revision.

## 4. Status and next decisions

- **Established** (author proof, hand re-derivation, Codex pass, about 3400 adversarial numerical cases): the bounded-bias joint order theorem (i)–(ii) at fixed A, γ, s and O. Not externally refereed; novelty not cleared.
- **Most valuable next steps:**
  1. A uniform-in-s (and ideally uniform-in-A) version. The candidate form is b²e^D/(s+D)².
  2. Tightening the factor 4–41 finite-budget sandwich into a certified finite-power frontier (FM1(ii) analogue). §2 shows this is within reach.
  3. A global-affinity or energy-span constraint, which would directly test whether the ladder's growing cycle affinity is essential.
  4. A theorem-level comparison against Owen–Horowitz, Maes–Netočný, Dobrynin–Stroujkova and the finite-memory estimation literature.

## Certification clarification (2 December 2026)

Accepted review, with one methodological correction from the subsequent assessment: the analytical pointwise certificates in §6 are valid, but `outer_cert` samples only 400 values of x in [10^-6 b/s,b/s]. The maximum on this grid is not an upper bound on the continuous-domain supremum. Thus the reported factor 4–41 gap and separation ratios based on that sampled maximum are numerical estimates, not certified global bounds. The inner scores are candidate feasible ladder values from a restricted rate grid and numerical budget solve, not global ladder optima or interval-certified values. Rigorous numerical certification requires a continuous-domain enclosure (including the omitted interval near zero) and verified arithmetic. This does not change the analytical bounded-bias theorem or the independent adversarial tests. The review's physical and prior-art qualifications remain accepted.
