# Review of 5e3e44e: hybrid certificate, manuscript and physical models

**29 November 2026; reviewed commit 5e3e44e.** Reviewer: a separate session, using the repository and the author's summary (with screenshots). This is a review by a second agent, not an independent human referee. Scripts: [certify_hybrid.py](../04_Experiments/certify_hybrid.py) (rerun), [review_hybrid_tight.py](../04_Experiments/review_hybrid_tight.py) (new, exact), [readout_tradeoff_explore.py](../04_Experiments/readout_tradeoff_explore.py) (new, floating point, exploratory).

## 1. What was checked and holds

| Claim | Check | Verdict |
| --- | --- | --- |
| S4 moments h_12, h_13, h_23, R and capacity formula C_i | Re-derived from the S4 recursion and, separately, from exponential last-refresh ages; compared with the full 32-state generator at 300 random parameter points (max error 1.3e-14) | Correct |
| Reduction of S≥C to a polynomial in e=η_i², f=η_j²η_k² | Expanded by hand; matches the script term by term; degree-2 Bernstein transform correct | Correct |
| S6 work bound w ≥ F(u1)+F(u2)+2F(u3) | atanh(t)/t increasing, η_i ≥ √u_i | Correct |
| S6 work-only converse (η=√u, g→∞) | Moments tend to the static channel; work tends to Σ k_i F(u_i) | Correct (infimum, not attained) |
| S7 polynomial and dyadic Bernstein certificate | Script rerun: 18 polynomials / 48,000 coefficients, 8 leaves; F ≥ P_8 from the atanh series; transform and de Casteljau scaling checked | Correct |
| S7 consequence 0.86 and finite mixture w<0.922, α<20 | Rerun; branch capacities, activity (including inactive bits) and work formulas re-derived | Correct |
| S9a chemical network: masses 5/32, 1/32; net flux r/2; activity 20; LDB | Re-derived gross fluxes 5/8 and 1/8; rate ratio 41/(39/5)=e^g | Correct |
| S9b refresh register a_i, c, α, w and domination by static local atoms | Re-derived; c² ≤ η1η2a1a2 because L/(L+2) ≤ L/(L+1) | Correct |
| S10 readout capacity [sβL/(L+k_i)]², readout work Lg_Rβ(1−H), example values | Re-derived (shift symmetry makes the posterior linear in χ_i(R); input autonomy gives the L/(L+k) factor) | Correct |
| S8a compression d_input+K+1, K+2 orbit types, 5 types / 20 states | LP extreme-point count | Correct |
| S8b D_J formula, local-graph cost (a+b)/2 via Hamming potential, α→∞ asymptotic | Re-derived the potential pairing (c drops out) and the concentration argument | Correct |

Reproducibility defect fixed: `certify_hybrid.py` used `int.bit_count()` (Python ≥3.10) and failed under Python 3.9; replaced by `bin(.).count('1')`. All assertions pass.

## 2. Corrections and sharper results (new in this review)

**R1. The H lower bound is nearly exact, and equals the portfolio value.** The S7 bound 0.86 is loose. Taking multipliers from the exact optimum of the portfolio program P,

    λ1=λ2=67589/100000, λ3=221873/100000, m=−409/25000, atanh series to N=20,

the same exact Bernstein method (36 leaves, depth 19) proves

    w_H ≥ 350507/400000 = 0.8762675   at d=(1/4,1/4,1/4), all visible H/P mixtures, unlimited activity.

A negative control with the bound raised to 0.8766275 is refuted at an explicit box corner. A rational static P atom pair (local confidences 0.8055, parity confidence 0.378, weight 0.38531) gives work-only value 0.8763727. The exact two-atom P optimum is 0.8762885432 (high-precision, not interval-certified). Hence

    0.8762675 ≤ inf w_H(work-only) = inf w_P(work-only) ≤ 0.8763727,

and numerically they are equal. The dual function is zero only at the P atoms (u,u,0), u≈0.64888, and (0,0,v), v≈0.14280. **At this benchmark, concurrent observation of three history-correlated direct bits gives no work-only benefit over a portfolio of non-concurrent specialists.** In grid LPs at 9 chosen and 40 random demand vectors (feasible cases), the static H optimum never used an atom with all three channels active. When d1≠d2 it does use pair atoms (u_i,0,u3), which beat P by up to 0.02. *Conjecture (numerical evidence only):* optimal static H atoms have at most two active channels.

**R2. The H finite-activity bracket was too wide.** A rational P mixture realized by S4 direct bits has C1=C2≈0.250133, C12≈0.250485, α≈19.99814 (including idle-bit noise) and w<0.907 (value 0.906520). This beats the author's 0.921042 hybrid mixture with a simpler, non-concurrent construction. The certified bracket at α≤20 is therefore

    0.8762675 ≤ inf w_H(α≤20) < 0.907     (author: [0.86, 0.922)).

A numerical grid LP gives P(α=20) ≈ 0.9048. The guaranteed J advantage over all of H rises from 0.0302758 (3.52%) to **0.0465433 (5.31% of the H bound)**. Numerically, the work-only gap is ½ln5≈0.804719 (J, from a grid LP; not separately proved here) versus 0.876289 (H=P).

**R3. The cause of the separation is the posterior representation, not concurrency or topology.** R1 shows that S7 is effectively the old J-versus-P separation (S3) with an essentially exact constant. The S3 witness uses only single-coordinate memory flips, as checked from its generator, so the S8b topology effect plays no part in S7. The summary's topology figure invites the opposite reading. What H/P cannot reproduce at matched work is the joint posterior a=b=c=½. That posterior has parity confidence above the product of the individual confidences. It requires the four-body energy term x1x2z1z2 in E=−g·1{x=z}, that is, a coupling between input parity and memory parity.

**R4. The "integration–communication equivalence" is a re-description, not a second mechanism.** Because S3 uses only single-coordinate flips, any such generator can be written as local updates whose rates depend on the remote state. The mismatch-flag form is exactly S3, with the same states, rates, energy and work. It does not show that a distributed system can recover an advantage that J has over a distinct class. It shows that the classes L/P/H are defined by *forbidding* that coupling. The meaningful open question is still the cost of physically implementing the parity–parity coupling (or a finite-rate, noisy flag channel). The note's caveats are correct. The summary's sentence "the integrated advantage can disappear through an appropriate interconnection" should read "the interconnected system is the integrated system".

**R5. The readout example is about 5× above the model's own optimum, and readout changes the optimal design.** In the S10 model the readout work satisfies λ(1−H)→A_Z, so continuous tracking charges about g_Rβ per memory jump. Memory activity therefore stops being free. The following are exploratory numerical optima with local optimizers, not certified:

| Design (no activity cap; demands 1/4) | Total w | Structure |
| --- | --- | --- |
| Author example s=0.6, α=20, β=0.95, L=20 | 22.877 | fast memory, continuous copy |
| J symmetric orbit + 4-state readout, optimized | ≈4.475 | s≈0.625, α≈0.86, β≈0.82, L≈81 |
| J orbit + visible idle branch + 4-state readout | ≈3.369 | weight≈0.35, s≈0.91, α≈1.14, β≈0.93 |
| P (local pair) + idle + one binary readout per bit | ≈3.552 | weight≈0.32, η≈0.997, β≈0.97; parity branch unused |

Under this readout the optimum shifts to duty-cycled, high-confidence branches mixed with idle. That shift is available only because the prepared label is visible and the benchmark averages capacity over branches. In these runs the J ranking persists by about 5%, but the readout technologies differ (one symmetric 4-state register versus binary registers). The ideal gap (0.047) is about 1% of the readout-inclusive totals. The summary's statement that observation "changes the computational capability itself" follows from data processing; the new content is the activity pricing and the design shift.

## 3. Wording and claim corrections for the summary

- "Certified hybrid optimum bracket [0.86, 0.922)" → [0.8762675, 0.907) certified; ≈[0.8763, 0.905] numerically.
- "Proven minimum work advantage 3.52%" → at least 5.31% (0.046543) against the entire declared H/P/refresh class.
- "The newly constructed mixture improves substantially" → a plain portfolio realization improves further. Concurrency does not help at symmetric demands.
- "Exact work-only variational characterization of the hybrid family" is correct, but as an infimum, approached only as rates diverge.
- "Integration and communication need not be fundamentally different" is true only because the communicating form is the same generator (R4).
- The S8b "topology" result is correct, but it depends on counting a two-coordinate jump as one unit of activity. It is unrelated to S7.
- "Successfully committed and verified on GitHub main" matches the local `origin/main` ref at 5e3e44e. This review could not contact the remote (SSH key unavailable in this session).

## 4. Assessment and next decision

S6, S7, S8a/b, S9a/b and S10 are mathematically correct as stated within their declared models. The most valuable new fact is R1: the hybrid class collapses to the portfolio at this benchmark. That makes the explanatory claim sharper. The integrated advantage here comes entirely from representing a non-product joint posterior, which needs a parity–parity coupling. It does not come from concurrent observation, transition topology or communication per se.

Recommended next question: **what is the minimum physical cost of the parity–parity coupling (or of an equivalent finite-rate, noisy flag channel) that lets a composite of local bits represent the a=b=c=½ posterior?** That cost should be compared with the 0.0465 ideal margin. The readout result (R5) shows that the comparison must use one shared readout model, chosen before optimizing either design, with the visible-label/idle convention stated explicitly. Further refinement of the H constant is not useful: it is pinned to within 1.1e-4.
