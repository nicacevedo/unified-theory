# Liu and Gu 2025 — dynamical activity bounds the precision of response

Kangqiao Liu and Jie Gu, *Dynamical activity universally bounds precision of response in Markovian nonequilibrium systems*, Communications Physics **8**, 62 (2025), published 11 February 2025, [doi:10.1038/s42005-025-01982-w](https://doi.org/10.1038/s42005-025-01982-w) (authors and journal data checked through Crossref). Preprint: [arXiv:2410.20800](https://arxiv.org/abs/2410.20800). Versions: v1 28 October 2024, v2 29 October 2024, v3 12 February 2025. v3 was read.

**Reading scope (29 November 2026).** The v3 PDF text was extracted and the statements of Eqs. 3 and 7–9 checked against it. The rest of the paper was read through a model-generated digest of the v3 HTML: the examples (Eqs. 11–14), the feedback, discrete-time and absorbing-state extensions (Eqs. 17–21) and the Methods. The proof (Cramér–Rao on path probabilities) was not audited line by line.

## Setting and results

**Setting.**
- *Dynamics.* A Markov jump process ṗ = Wp (Eq. 5) whose rates W_ij^ν(θ, t) depend on a static parameter θ. The rates may also depend explicitly on time through a protocol. The process may be in a steady state or transient.
- *Observable.* Any trajectory observable O over the window [0, τ]: a current, a counting variable or a state-based quantity.

**Main result (R-KUR, Eq. 7).**

    (∂_θ⟨O⟩)² / ⟨⟨O⟩⟩ ≤ a_max² 𝒜,

where a_max = max |∂_θ ln W_ij^ν(θ,t)| over transitions and times in the window (Eq. 8), and 𝒜 = ∫₀^τ Σ_{i≠j} W_ij p_j dt is the time-integrated dynamical activity (Eq. 9).
- Equality is attained in a two-state example (Eq. 13).
- **Comparison bound, R-TUR (Eq. 3).** (d_θJ)²/⟨⟨J⟩⟩ ≤ b_max²σ/2. It holds only for steady-state currents and for perturbations of the symmetric barrier part of the rates.
- **Examples where the R-TUR can fail.** The paper shows examples in which the R-TUR fails while the R-KUR holds: perturbations of the antisymmetric part (Eq. 14, which requires α > 2.399).

## Comparison grid

| Item | This paper |
| --- | --- |
| Input dynamics | No stochastic signal; a static parameter θ (rates may also follow a deterministic protocol) |
| Feedback onto signal | Not applicable; a measurement-feedback extension is given (Eq. 17) |
| Performance measure | Precision of response (∂_θ⟨O⟩)²/Var(O) of a trajectory observable — a Fisher-information-type sensitivity |
| Resource | Time-integrated dynamical activity (number of jumps); entropy production enters only through the earlier R-TUR |
| Device class | Arbitrary finite Markov jump processes |
| Operating conditions | Transient or steady state |
| Optimality type | Analytical inequality (Cramér–Rao), tight in examples |

**Specific questions.**
- (i) *A bound on information about a delayed input in terms of dissipation:* **no.**
- (ii) *A delay-dependent factor:* **no.**
- (iii) *Driving cannot help retention near equilibrium:* **no.** The paper shows the opposite type of statement for parameter response: entropy production does *not* universally bound response, while activity does.
- (iv) *Prediction identity:* **no.**

## Relationship to this project

- **Activity side.** The paper is relevant to the repository's activity-limited results ([activity-limited tracking](../03_Theory/Activity-limited%20tracking.md), [tracking and activity frontiers](../03_Theory/Tracking%20and%20activity%20frontiers.md)). It is a general activity bound on parameter sensitivity, proved via Cramér–Rao, as are the activity bounds in [Hasegawa 2026](Hasegawa%202026.md).
- **Why it does not transfer directly.** It concerns sensitivity to a fixed parameter, measured from a whole trajectory. Our tasks estimate a randomly switching signal from one device state. A two-point (θ = ±) version could bound discrimination from trajectories by activity, but we have not written that mapping.
- **Bearing on driving.** Its message that entropy production can fail to bound response for non-symmetric perturbations is a reminder that our weak-coupling claim that "driving does not help" depends on an equilibrium base and a work budget. It is not a general statement about response.

## Research implication

- No direct overlap with the retention results.
- Cite it alongside Hasegawa (2026) when discussing activity-limited bounds.
