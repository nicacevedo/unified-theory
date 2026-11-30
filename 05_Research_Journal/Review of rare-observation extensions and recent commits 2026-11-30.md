# Review of rare-observation extensions and recent commits (30 November 2026, second agent)

**Scope.** This reviews commits 0237898, a1016b1, 460f852, bf99f19 and 1b404cc (none had previously been reviewed independently), together with the external research summary that accompanied 1b404cc. Primary source: Dobrynin and Stroujkova, arXiv:2611.20248v1 (existence, authors and date confirmed on arXiv). Main text and Supplement S1–S12 were read from a text extraction of the PDF. Referees: Claude (by hand) and Codex (line-by-line adversarial check against the preprint text). A separate subagent reviewed the four earlier commits.

## 1. Commit 1b404cc — cap-free rare-observation bounds

| Claim | Verdict | Notes |
| --- | --- | --- |
| Model correspondence (r=λ=2γ, held sensor, no timestamps, work Eq. 2/S1.3) | Verified | Matches S1. |
| Exact bias budget ‖b‖₁ ≤ ηx with no cap | Verified | Resolvent of the auxiliary L₀; the preprint's S3.1 gives the same by a different route. |
| RO1: two-state \|E[Y\|M=i]\| ≤ ηx(1+x) for any finite rates | **Verified** | The key cancellation: m′ = u − km together with u ≤ 2p_i(k+f) removes k from the barrier. This is simpler than the preprint's S8 and needs no case split on p. |
| Θ(P²) for two states without a cap (memory-only readout) | Verified | Upper bound RO1, lower bound from S8 (fixed rates, so admissible). |
| RO2: clipped-entropy logarithmic bound uniform in states and rates, including η=1 | **Verified** | Every constant was rechecked: 4/e, Lx ≤ 1, 2L(L+1)(e^{−L}+e^{−L/2}) ≤ 1.5 < 4 at L=10, and 1−e^{−5} ≥ 1/2. |
| P_m ≥ 0 without a cap | Verified, exposition gap | "K8 identity" was an internal reference. The note now gives the mutual-information contraction argument in full. |
| Support/uniqueness wording | Clarified | The bounds hold for any stationary law, so uniqueness is not needed. Retained states have a_± > 0. |
| Script `check_rare_observation_extensions.js` | Passes (node 20) | 88 exact models. This is evidence only, not proof. Note that `node` is not on the default PATH on this node. |

**Verdict.** Both S11 open questions receive correct affirmative answers within the preprint's model class, subject only to the exposition fixes above. Status is upgraded to *Proved, audited (agent referees)*. This is not peer review.

## 2. Assessment of the external research summary

Accurate and well-scoped:
- The preprint exists as described, and the attribution of the 1/2/≥3 hierarchy and the S8/S9 constructions to its authors is correct.
- The summary of both proofs, the scope table (finite generators, diverging rates across a family, η=1, joint readout; no feedback, timestamps or direct access), and the limitations paragraph are all correct.
- The Braess–Hackbusch reference is real: *On the approximation of Stieltjes functions by exponential sums and rational functions with applications to partial differential equations*, Numer. Math. 158 (2025/26) 455–490, doi:10.1007/s00211-025-01523-1 (confirmed via Crossref). The theorem number ("Theorem 4.6") was **not** verified, because the paper is paywalled. The summary also omitted the authors and shortened the title.

Corrections and overstatements:
1. **"An additional physical state changes the attainable scaling; speed cannot substitute" is true only for memory-only readout.** With joint sensor–memory readout, a two-state memory already attains Θ(P/ln(P_ref/P)), and a one-state memory (the sensor alone) gives Θ(P²), not zero. The note's new §5 and register entry RO4 establish this. The rows labelled "One state: zero / Two states: Θ(P²)" in the summary's §§1, 5 and 8 therefore need the qualifier *memory-only readout*. The requirement is a reader-accessible fresh/stale distinction, not a memory state count as such. This supports the summary's own "information access determines complexity" principle more strongly than its headline does, because the **readout interface** belongs to that access protocol.
2. **"Maximum ratio ≈ 1 suggests the coefficient cannot be reduced"** is now a theorem. Fast copy memories give C_M → η²x²/(1+x)² (RO1s).
3. **§6 "physical work converse"** is the cap-free counterpart of the preprint's S7.15 (work per sensor change), not a new form. Only the removal of the cap is new. It also requires ln(r/f) ≥ 10.
4. **Scope table "Noisy sensor: Covered"**: for η<1 the cap removal was already in the preprint (S5, S11). The new content is η=1, with uniform explicit constants.
5. **Lower constructions** were described as "not independently reconstructed". The S9 coefficients have now been reproduced exactly (RO5). The symbolic formula S9.6 has still not been re-derived.
6. **Maturity table.** "Necessary physical state complexity 4/5" and "Actual task–resource scaling 4/5" overstate the position. The results cover one binary telegraph/sample-and-hold model, and the threshold depends on the readout. 3/5 is more defensible. The other scores are reasonable.
7. **§8 comparison with direct tracking** is consistent with T1 and K3–K5 in the register: there, a two-state direct bit approaches the frontier as γ→∞. The two models also differ in what is charged (sampling cost E_s), so the comparison should not be read as a pure access-protocol effect.
8. **§11 "information-access frontier F_{P,I,τ}"** is a reasonable programme label but not yet a mathematical object. The concrete, checkable next steps are listed in §4 below.

## 3. Commits 0237898, a1016b1, 460f852, bf99f19

A subagent reviewed these commits read-only. I spot-checked its key numbers. All check scripts pass (node 20). It found **no mathematical errors**; the findings concern framing and attribution.

- **0237898 (constructive reduction).** Stationarity, output-law preservation, contraction of activity/exit cap/σ_Z, the Bayes-risk TV bound, KL ≤ H·E with Pinsker, and the δ formula are all verified. The steps "W̄ ≤ W" (via K8) and the work-discrepancy bound (via S16) inherit those earlier results and were not rechecked here. Lines 30–37 of `check_literature_bridges.js` hold delay/parity asserts that are unrelated to this note and trivially true. They are kept so outputs stay unchanged, but they are not evidence for the note.
- **a1016b1 (classical realization and loading).** A1–A2: formulas and all quoted rationals are reproduced, including a brute-force 8-state check. B2–B4 are verified. The Θ(1/ε) law is legitimate: same quantity, same quantifiers, lower class ⊇ upper class. The B1 normalization depends on S16.
- **460f852 (prior-art audit).** The citations are broadly right. The Geiger et al. title is corrected (Crossref). The row on "matching worst-case order" should read "order only, coarse constants".
- **bf99f19 (fixed-bandwidth Θ(log 1/ε)).** C1 and C2 are verified, but they match only in order: the constants differ by about 67×, and the lower bound is effective only for ε ≤ e^{−82}. "Closes" was an overstatement. A revision note and the closest antecedents (Markov/Padé convergence; Beckermann–Townsend Zolotarev bounds, arXiv:1609.09494, which I verified exists; Braess–Hackbusch) were added to the note.

## 4. Next decisions

- **Pulse or timestamp access.** Does making observation events visible to the memory remove the logarithm? Heuristically it does not: holding a fresh record at occupancy O(f) needs an irreversible timer whose reverse-to-forward ratio is O(f/r), which costs about k_BT ln(r/f) per record. This links to the thermodynamics of clocks (Barato–Seifert 2016 Brownian clocks; Erker et al. 2017 autonomous clocks). The question cannot be posed precisely until we choose how event-triggered jumps are charged: an external pulse source, a Landauer charge, or an explicit coupled chemical channel. **This accounting choice is the blocker and needs a decision.**
- **Paper I/II integration.** Add the readout-interface table (RO4) as the cleanest example of "necessary complexity depends on task, access and readout". Cite the preprint's hierarchy as prior art and RO1–RO2 as cap-removal extensions pending external review.
- **Contacting the preprint authors** about RO1–RO2 requires the user's decision. It has not been done.
