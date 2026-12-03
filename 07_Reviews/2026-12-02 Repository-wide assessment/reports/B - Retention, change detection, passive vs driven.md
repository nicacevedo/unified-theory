# Referee report, cluster B: retention, multi-horizon, change detection, passive vs driven

Independent checks are in `checks/B/` in this review folder  (core.py, wc.py, wc3.py, mpstats.py, d6.py, p3m3.py, k2.py). File paths below are relative to the research snapshot.

## 1. Plain summary

The model is an autonomous symmetric telegraph signal X (rate r) read by a finite bipartite Markov device Z with local detailed balance. The resource is b, the total entropy production per correlation time. Within that model the cluster establishes:

- A correct weak-coupling theory of delayed-target estimation: a mode decomposition with a retention factor G(rh) ≤ 1, single-mode optimality and a convex-hull structure for several horizons.
- A correct near-equilibrium argument that driving does not help at leading order.
- Several elementary or known information-thermodynamic bounds: I(change statistic; Z_t) ≤ hσ, which the cluster now correctly attributes to Bo–Del Giudice–Celani 2015; I(window; Z_t) ≤ (1+rh)b; and passive b ≤ δ/4.
- A forest/Kolmogorov lemma, a symmetry lemma and an O(ε⁴) blindness result for the change target.
- Proofs of special cases of an open all-coupling conjecture A (J_h/4 ≤ G(rh)·b), notably all two-state devices with equal relaxation rates.
- A large body of optimizer-based numerical frontiers.

The headline numerical claim, that fuel substitutes for state count, was retracted the same day. That retraction is itself the most instructive part of the cluster (§6).

Nothing here is wrong in a way that breaks a stated theorem, as far as I checked. Most proved results are modest applications of standard tools. The genuinely open and interesting object, conjecture A, remains open.

## 2. Results table

| ID | Plain statement | My verification | Significance | Novelty / closest prior work |
|---|---|---|---|---|
| R1 | Passive device at weak coupling: C_h/b → mode-weighted average of f_h²/q, which is ≤ G(rh) < 1. A single mode is optimal. | By hand (all 7 steps). Numerically: a random 3-state device at ε=1e-3 matches the predicted b/ε² and C/ε² to 7 digits. G(0.3,1,2,3) = 0.8668, 0.6214, 0.4031, 0.2808 reproduced; 2/(eu) asymptotics reproduced; the Mancini γ≥r value 0.609 reproduced. | modest | The single bit is Mancini–Marsili–Walczak 2015/16. The multi-mode step is standard spectral linear response of a reversible chain plus "an average ≤ its max". Compare the Lahiri–Ganguli 2013 envelope. |
| R2 | Driven device with an equilibrium base, weak coupling: the same bound with total work. Extra cost = cycle norm + baseline current. | By hand: edge EP ≈ j²/J⁰, the signal-edge term r d²/p₀, and the Thomson-principle orthogonal split. Looks correct given smoothness. | modest | Near-equilibrium minimum-dissipation (Thomson/Onsager) argument; I know of no direct prior statement for this task. |
| R3 | Strong conjecture C_h ≤ G·F⁻¹(b) refuted. | By hand: f/q ≥ 3/e > 1 for γ ≤ 1, so clipping beats the affine estimator. The array-limit existence step was read, not re-derived. | modest (negative result) | — |
| R4/B | C_h ≤ F⁻¹(b). | Single-bit proof checked by hand. RC proof partly read (coupling inequality plausible). | modest | Open in general. |
| R5/A | J_h/4 ≤ G(rh)b. Proved cases: h=0, b=0, weak coupling, the two-state equal-rate case 4′, Regions I and II of case 4″. | 4′ by hand: P(Z=+|hist) = p + eλ∫e^{-λs}X; b = qK(e) and J/4 = K(ef) re-derived; K(t)/t² monotone. 4″ Region I read, not re-derived. Random driven devices (3000, n ≤ 6): max ratio 0.9996. | substantive if proved; currently a conjecture with modest partial results | No equivalent bound known to me. Path-reversal bounds (Bo 2015; Still 2012) lose the delay factor, as the note correctly says. |
| R7 | m_h′(0⁺) = r·m₀, so C_h′(0⁺) = 2rC₀. | By hand (generator calculation). | modest | The phenomenon (delayed information peaks at τ>0) is in Mancini et al. The clean device-level identity is a nice small result. |
| M1 | Weak-coupling capability operator is a convex combination of rank-one single-mode operators. | By hand (direct from R1). | trivial–modest | Standard. |
| M2 | Linear objectives: one mode suffices. Simultaneous demands: up to n modes, work saving ≈1.515 for (0,3). | LP and supporting-face argument checked. 1.515 not checked. | modest | Multi-timescale memory is familiar (Lahiri–Ganguli, Benna–Fusi 2016). |
| M3 | Fast+slow two-bit device reaches (C₀ ≥ 0.8, C₃ ≥ 0.05), which no single direct bit reaches at any work. | By hand (γ > 8.47 ⇒ f₃² < 0.0033). Numerically: two-bit C₀ = 0.8943, C₃ = 0.0583, b = 2.222 reproduced. | trivial (a 4-state device beats a 2-state device) | — |
| D1 | Sign-flip-symmetric devices have D_h = 0. | By hand. | trivial | Standard symmetry. |
| D2 | Weak coupling gives D_h = O(ε⁴). | By hand (odd moments vanish). | standard | Volterra / second-order response (Basu et al. 2015). |
| D3 | Two-bit comparator, exact formula. | By hand: binary-decoder variance formula and c₁₂. Optimality of the s₁s₂ decoder follows from D1. H₁₂ not checked. | modest | — |
| D4 | Sparse-excursion slope; κ₂ = 0.0904, 0.1053, 0.0729, 0.0159. | Formula not checked. κ₂ checked numerically by my own 2-state search (b ≥ 1e-4): 0.0903, 0.1052, 0.0728, 0.0159. | modest | Renewal-reward. |
| D6 | I(Y;Z_t) ≤ hσ; D_h ≤ 2h b/(1−e^{−2h}); extends to all flip statistics. | By hand: the path-KL identity, the decorrelation step, the reflected-Poisson argument and Pinsker are all correct. Numerically: 3000 random devices, max I/(hσ) = 0.137. I did not check the Bo et al. paper text. | standard-known | Corollary of Bo, Del Giudice, Celani 2015 Eq. 6 (now acknowledged). Same family as Still et al. 2012 and Hartich–Barato–Seifert transfer-entropy bounds. |
| P1 | Forest lemma: no fixed-x cycle means the device is passive-realizable. | By hand. | trivial | Kolmogorov criterion. |
| P2 | I(window; Z_t) ≤ (1+rh)b. | By hand, including the reversed-law projection P(path)P(Z_t|X_t). Numerically I(X_{t−h},X_t;Z_t) ≤ (1+h)b held on 3000 devices (max 0.45). | standard-known | Learning-rate bound (Barato–Hartich–Seifert 2014) plus Bo et al. |
| P3 | Prescribed energies give passive b ≤ δ/4. A flat-energy fuelled 3-state witness has D_{1/2} ≈ 9.07e-6. | By hand (the coefficient-sum argument). Witness reproduced: b = (5/93)ln 2, A = 66/31, D = 9.0675e-6. | trivial–modest | δ=0 is Bo et al. / Mehta–Schwab 2012 ("equilibrium devices cannot remember"). |
| P4 | Tracking: passive suffices at fixed work. | By hand (corollary of T1). | trivial | — |
| P5 | Numerical: cap-free passive devices match driven devices. Earlier gaps were artefacts. | Not re-run. Logic checked (see §3, §6). | modest (a useful negative) | — |
| Sensor/copy notes | Ideal copy W = kT[ln2 − H_b(e_c)]; finite-time copy W = Δ(½−p_c); 8-state sensor–memory example. | Copy formulas checked by hand. Sensor example not re-run. | trivial / illustrative | Ouldridge–Govern–ten Wolde 2017; Mulder et al. 2025; Hartich et al. 2016 (as noted). |

## 3. Errors, gaps and overclaims

1. **The R1 proof does not cover all weak-coupling passive devices, yet R5 lists "weak coupling" as a proved case.** In Weak-coupling retention.md:15–16 the kinetic prefactors are κ(εx), so input dependence of the kinetics vanishes with ε. A natural passive weak-coupling family has O(1) input-dependent barriers with O(ε) energy coupling. It still has b = O(ε²) and an equilibrium joint chain at ε=0, but its first-order response is no longer an exponential-filter mixture, so the proof does not apply.
   - My adversarial search over this family (n = 2–4, ε = 1e-2, top results re-evaluated at 50 digits) gave a maximum ratio of 0.99998 and found no counterexample.
   - The two-state case is covered by Region II of 4″.
   - So this is a proof-scope gap, not a falsehood. Nonlinear retention conjecture.md:112 and register R5 should say "weak coupling with O(ε) kinetic modulation".

2. **"No numerical evidence remains"** (Passive versus driven separation.md:129) is slightly too strong.
   - The same section reports residual driven leads of 0.25–2.4% (lines 116–119), for example 0.507494 vs 0.5049 at n=12, h=1.
   - More fundamentally, P ⊂ D under the now-matched per-rate caps. Every cell where certified passive beats driven (e.g. 0.4604 vs 0.4394, about 5%) is a driven-optimizer failure of that size. So the numerical frontiers are only reliable to a few percent, in both directions.

3. **Uncorrected residues of the withdrawn claim.**
   - Retention falsification search.md:88–92 still says the 7–8% gaps are "numerically robust" with no inline withdrawal; the correction appears only at line 64. Line 65 keeps the "fuel substitutes for state count" framing.
   - Change detection search.md:50 ("8-state driven ring beats …") is not tagged.
   - Theoretical synthesis.md:41 still says that under activity caps "driven ones edge out passive ones", outside the withdrawn block. Phase B of the recheck contradicts this at A=1 and A=10.

4. **P2 is advertised as "a single bound for every target in the project" (§3 remarks), but for retention it is weak.**
   - At weak coupling the true ratio is C_h/b → G(rh) ≈ 2/(e·rh), while P2 gives 2(1+rh).
   - The bound is therefore loose by a factor of about e(rh)², growing quadratically with horizon, and it exceeds the trivial C_h ≤ 1 once b > 1/(2(1+rh)).

5. **D6 was originally claimed as not found in the literature** and was corrected after external review. The correction is well done; the prior error came from a 60%-read source (Nonlinear retention conjecture.md:178). The continuous-time limit of Bo's discrete inequality is "not separately audited" (Temporal change detection.md:184), but the independent path-reversal proof makes this moot.

6. **P3 is billed as "level 3 of the hierarchy"** (Passive versus driven separation.md:66), but the separation is degenerate. It holds only for δ < 1e-7, with D ≈ 1e-5, later extended to δ ≤ 0.009. Its content is "if the input cannot do work, something else must". The note does call it a small separation, so this is a mild overclaim in framing only.

7. **Weak-coupling retention.md:45** ("cost of retention W ≳ (e/2)θr²hC_h; grows linearly") is a leading-order, per-device statement at vanishing work. It should not be read as a cost law at finite C_h. Conjecture A would give only C_h ≤ F⁻¹(G·b).

8. **Minor.** Multi-horizon.md:68 M3 compares against single direct bits only (acknowledged at line 81). Calling it an "analytic separation" makes it sound stronger than it is.

## 4. Strongest and weakest parts

**Strongest**

- R1/R2 and case 4′. They are clean, correct, carefully scoped as pointwise leading-order statements, and honestly compared with Mancini et al., including the γ ≥ r branch detail, which I confirmed numerically (0.609 vs 0.6214).
- The R3 clipping refutation is a neat rigorous negative.
- D6's path-reversal proof is short and correct, and the flip-statistic generalization is right; the reflected Poisson process is independent of (X_{t−h}, Z_{t−h}).
- The certification tool (interval arithmetic with exact rational passivity checks) is good practice for turning optimizer output into rigorous lower bounds.

**Weakest / most inflated**

- The volume of the numerical-frontier material (D5, R6, P5, the 1114-, 820- and 1900-task searches). It is optimizer-limited and non-monotone in n, and its headline qualitative claim was wrong for a day.
- M3 and the "convexification as a common principle" rhetoric (Multi-horizon.md:77; synthesis) dress elementary LP/convex-hull facts as theory.
- Register rows R6 and D5 are now palimpsests: the claim plus its retraction in one cell, which is hard to read.

## 5. Conceptual and physical critique

1. **The "artefact" may have been the more physical comparison.**
   - For passive devices, P3 shows b ≤ δ/4, where δ is the range of input-induced energy modulation. Every passive device at b = 3 needs δ ≥ 12 kT, and at b = 10 it needs δ ≥ 40 kT.
   - The old passive family had |E| ≤ 10, so δ ≤ 40 and b ≤ 10. That explains exactly why "passive graphs settle at b ≈ 5–8 even when B = 30". The notes attribute this to the cap but never connect it to their own δ/4 theorem.
   - The cap-free passive winners are event-triggered staircases whose energies the input reshapes by tens to hundreds of kT. Real receptors have binding-energy modulations of order 10–20 kT.
   - So the correct reading is not "fuel doesn't help". It is "fuel substitutes for input-coupling energy range δ". A matched comparison at fixed finite δ, with δ in the physically relevant 5–20 kT range, is the meaningful open question, and the old numerics are weak evidence that fuel does help there.

2. **The input is free.** The telegraph flips have zero medium entropy and the external agent supplies arbitrary signal work. Passive devices are "powered by the input", which is a modelling choice, not a law. Activity, rate ceilings (e^10) and input-generation cost are all outside b.

3. **Unaccounted costs.** b is a stationary steady-state EP with no readout, decoder or preparation. Per AGENTS.md this is acknowledged, but the "costs" here are abstract-model costs. They are not device evidence.

4. **Why linear targets look easy.** Single-mode optimality at weak coupling is close to a tautology of linear response: the information-bearing response is a positive mixture of exponential filters. The interesting physics (finite coupling, nonlinear targets) is exactly where the cluster has only conjectures and optimizer results.

## 6. Research-process critique

**The 20 kT episode.**

- The 29 Nov retention search found driven ahead of passive by 7–8%, and the result was written up as "Unexpectedly… numerical evidence that C fails".
- The Codex audit explicitly flagged non-nested caps (Retention falsification search.md:61: passive log-rates reach ±20 vs driven ±10, "a bias that could act in either direction"). The flag was recorded but not acted on.
- The claim was then promoted into the synthesis as a candidate principle ("dissipation spent on directed internal cycles replaces hardware"), the register (R6, D5) and research priorities.
- It was overturned only when the forest lemma showed that a 4-state chain, automatically passive, matched the best "driven" value.

**Lessons**

- Audits that identify a confound but do not force a controlled re-run give false comfort.
- Comparisons between nested classes must use nested parameterizations, and "driven beats passive" at a fixed n is impossible to establish from below. It needs a passive upper bound, as the notes themselves said at the time.
- Many of the "driven" optima were effectively passive trees with large unused cycle affinities. The optimizer was exploiting parameter range, not mechanism.

**How well it was corrected**

- Quickly, and with real care: about 1900 tasks, projection, forest pruning and interval certification.
- Withdrawn text is kept and labelled in most places, and a negative result is recorded as the main finding.
- Shortfalls: the residues listed in §3.3; the physical reinterpretation in §5.1 was missed; and the replacement claim ("no evidence remains") is again slightly stronger than the data.

**Other numerical-reliability signals**

- The two-state μ₀ cancellation produced spurious ratios of exactly 1/G (caught).
- Coarse grids inflated 1.515 to 1.53 (caught).
- Several soft-floor violations (b = 2.9995, 10.00025) were caught.
- In my own quick searches, unguarded float optimizers immediately "found" a retention ratio of 974 and a D/b of 1.8e5. Both were b ≈ 1e-19 to 1e-23 cancellation artefacts.
- The repo's practice of 40–50-digit recomputation of top records is therefore essential and was mostly followed.
- Non-monotonicity in n, and passive certified values exceeding driven ones in a superset class, show that optimizer error of about 5% is typical. Every numerical frontier value should carry that error bar.

**Process**

- "Audited" here means another LLM agent re-derived the result or re-ran it. That caught real errors (R2's missing signal-edge EP, the μ₀ cancellation, the 1.53 ratio).
- It also missed a literature identification (D6) and failed to act on the cap confound. Treat it as useful internal review, not independent refereeing.

## 7. What would most improve this cluster

1. Reframe passive vs driven around δ: compute or bound passive frontiers at fixed finite δ (e.g. 10–20 kT) and compare with driven devices at matched per-edge fuel. This is the physically meaningful version of question C, and P3 already supplies b ≤ δ/4 as a starting point.
2. Concentrate theoretical effort on conjecture A. Even a non-sharp all-coupling bound J_h/4 ≤ c(rh)·b with c → 0 as rh → ∞, uniformly in device size, would be a real result; P2 does not give this. Fix the "weak-coupling" scope in R1/R5 (gap §3.1).
3. Prune: collapse register rows R6/D5 to their current status, tag the residues in §3.3, and demote M3, D1, P1, P4 and the copy notes to "elementary lemmas/examples".
4. Attach optimizer-uncertainty statements (about 5%) to every numerical frontier table, and only claim orderings when certified passive vs driven differences exceed that.
5. Do a fuller literature check of Mancini et al. 2016 (delay-optimal information), Becker–Mugler–ten Wolde 2015, Tjalma et al. 2023, Sartori et al. 2014 (adaptation = change detection) and Mehta–Schwab 2012 before any novelty language on R1, R7 or the change-detection results.

## Not checked by me

- D4 formula; H₁₂ integral; Region I/II algebra of case 4″ beyond reading.
- RC and array all-horizon proofs (B for RC).
- All cluster-scale searches and the certification code itself.
- Bo et al. 2015 original text; 1.515 work ratio; evolving-sensor exact numbers.
