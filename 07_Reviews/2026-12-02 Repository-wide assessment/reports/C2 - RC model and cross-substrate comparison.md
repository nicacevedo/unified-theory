# Referee report C2: RC model, cross-substrate comparison, shared benchmark, chemical comparison

Scope: every file in the C2 list was read in full, including all 574 lines of `Restricted cross-substrate work comparison.md`. I worked through about 30 derivations by hand and wrote independent checks: `checks/C2/check1.py` and `checks/C2/mc_rc.py` in this review folder. I also ran `rc_bayes_current.py`, `rc_bayes_delayed.py`, `delayed_benchmark.py` and `readout_tradeoff_explore.py`. Their printed numbers match the notes. Paths below are relative to the research snapshot (branch `research/interface-continuation-20261130` at a7ce0db, which contains main up to 6c4780d). "R" means `03_Theory/Restricted cross-substrate work comparison.md`.

## 1. Plain summary

- **Correctness.** I found no mathematical error in any derivation I checked. The RC energy, noise and estimation formulas are correct, but they are textbook material:
  - the series-RC dissipation (C/2)Δv²(1−a²);
  - kT/C noise with sampled autocovariance a^|m|;
  - finite-interval mean work and heat;
  - telegraph-driven source power A²(1−q)/R, which I confirmed by Monte Carlo: 0.1802 ± 0.0008 against 0.18 predicted;
  - linear MMSE capacities and the one-step memory optimum.
- **The one result that goes beyond textbook is T4** (R:511–533). At a matched mean "signal work" budget, a fast two-state memory has higher current-target MSE capacity than every single-voltage RC design, including the optimal nonlinear decoder. The proof is short and correct, and the inequality held at every γ I tested numerically. However, it is built entirely from standard pieces:
  - the Jeffreys-divergence identity E[m atanh m] = J/4;
  - Jensen's inequality on a convex series;
  - a Markov-chain coupling plus convexity of KL divergence.
- **T4 has a close known relative.** It is essentially the "learning rate ≤ dissipation" second law (Barato–Hartich–Seifert 2014; Horowitz–Esposito 2014), specialised to an RC element and sharpened by the factor 2q/(1+q). R itself does not cite those works. The later `Thermodynamic tracking bound.md` does make the connection.
- **"Cross-substrate" overstates what is compared.** Nothing electrical or chemical enters beyond kT/C. The comparison is between two stochastic model classes: an overdamped harmonic (Ornstein–Uhlenbeck-type) degree of freedom dragged by a telegraph signal, and a two-level system with a signal-tilted energy. Both are ideal, single-bath models. The "chemical" note uses a rate-modulated molecule with no energy accounting at all.
- **Fairness.** As a model-class comparison under the "sensor dissipation" boundary (Still et al. 2012), the comparison is internally fair and the in-model conclusions follow.
- **No bearing on hardware.** The authors' own TLV3691 scale check shows that a comparator's quiescent power exceeds the modeled work by about 2×10^14. The ideal frontier is therefore irrelevant to real device ranking.
- **Writing.** The notes hedge heavily rather than overclaim. They are verbose and accretive: roughly half of the cluster is superseded, redundant or low-value digression.

## 2. Results table

| Result | Statement | Verification (mine) | Significance | Novelty |
|---|---|---|---|---|
| RC dissipation per interval (`RC dynamics…`:45–49) | E_R = (C/2)(u−x)²(1−a²); stationary mean Cσ²(1−a) | Integrated by hand: correct | Low | Textbook |
| Linear memory C_k = (1−a²)a^{2k}, ΣC_k = 1 (:28–33) | Scalar linear reservoir | Correct | Low | Known (Jaeger 2001 short-term-memory bound; Dambre 2012) |
| kT/C noise, readout noise, two-sample result C_two = C_one/a² (thermal, readout, history notes) | Linear-Gaussian estimation | Correct; the Markov property explains the zero weight on y_n | Low | Textbook |
| Finite-interval first law (`RC finite interval energy`:26–42) | E[Q] = (C/2)(u−m)²(1−a²); stationary E[W] = E[Q] = Cσ²(1−a) | Re-derived: correct | Low | Textbook |
| Sampler with leakage (`RC physical observation model`:22–58) | Gain γ, time constant R_eq C, variance (kT/C)(1−b²α²), E[W_s] | Re-derived E[W_s]: correct | Low; dead end | Textbook |
| Source-work budget optimum (`RC source-work budget`:21–31) | Unique maximiser in (0, 1/√2) | Log-derivative argument checked | Low | Routine |
| OU baseline τ* = τ_u√[D/(Sτ_u+D)] (`Shared…`:21–33) | Linear filter optimum | Checked | Low | Known (Tjalma 2023, Becker 2015) |
| Matched work, telegraph input: P_RC/θ = rqs, P_M/θ = rqη atanh η (R:35–41) | Mean signal-work rates | Checked, plus RC Monte Carlo | Moderate (defines the comparison) | Still et al. signal-work framework |
| q_crit ordering (R:340–353) | Affine RC beats bit iff q < q_crit(η), with q_crit increasing from 1/3 to 1; tie at η ≈ 0.92258 | Series/likelihood-ratio argument checked; numbers reproduced | Moderate within model | Probably new, but elementary |
| **T4** (R:511–523) | F(C_RC,Bayes) ≤ E[m atanh m] ≤ 2bq/(1+q) < b; some finite-rate bit beats every RC design | Every step checked. Coupling gives E[(Y₊−Y₋)²] = 8q²/(1+q). Numerically (b = 0.14) the bound holds at γ ∈ {0.1, …, 100}, e.g. γ = 1: Bayes 0.0617 ≤ bound 0.0904; Gaussian limit 0.12383 < η∞² = 0.13353 | Best result in the cluster; still modest | Specific statement possibly new; method is standard (see §5) |
| Finite-rate certificate (R:527–533) | 0.0904 < 0.0916 | Reproduced | Low | — |
| Long-delay reversal and bounded-s reversal (R:431–484) | B(u) = e^{−u/2} + 4/(eu); RC Θ(1/u) vs bit O(1/u²); with s ≤ s_max both Θ(u⁻²); bit wins if s_max < 1/6 | Bounds checked; 0.05823 vs 0.02369 reproduced; E[L²] bound checked | Moderate (shows the analog advantage comes from unbounded SNR) | Elementary |
| Switching-rate bound J ≥ c/[2(h+1/r)] (R:240–258) | Necessary rate for a fair binary readout | Proof checked; sharp at h = 0 | Modest, clean | Likely known in spirit (speed-limit/activity literature) |
| Array of bits → RC (R:366–427) | Affine limit, local limit theorem, joint work limit | Affine formula and limit checked; 1/N expansion consistent with numbers. Local-limit and joint-work arguments not checked in detail | Conceptually useful | Central limit theorem; not new |
| Hysteretic relay bounds (R:189–219) | Tail and reflection bounds | Reflection bound correct; 0.0022 / 0.0542 reproduced | Low | — |
| Exact one-molecule chemical comparison (`Exact bounded-input…`) | Capacity 1/60; N = 2 gives 46/1427; N → ∞ gives 23/47 | Reproduced exactly with sympy | Low | Known (Hu et al. 2011; classical receptor models) |
| Digital baseline (`Physical interaction…`:21–32) | C1 = [(1−e^{−u})/u]², C12 = [(1−e^{−2u})/(2u)]² | Checked (0.49493, 0.26823) | Low; misses a standard bound (§3) | — |

Not checked: J_M monotonicity (R:547); continuity/compactness details (R:523); local-limit L¹ convergence (R:391); TLV3691 datasheet values (the PDF did not parse); w_J and other Track II inputs used in `Physical interaction…`.

## 3. Errors, gaps and overclaims

1. **Missing prior-art framing for T4** (R:503–525). The "matched signal work" is the Still–Sivak–Bell–Crooks (2012) work done by an exogenous protocol, which in steady state equals the sensor's dissipation.
   - The Jeffreys identity plus the second law for a subsystem gives J/4 ≤ (learning rate)/r ≤ b. That is Barato–Hartich–Seifert 2014, whose Eqs. 22–23 have the Jeffreys form, together with Horowitz–Esposito, PRX 2014, which covers bipartite Langevin systems.
   - With Jensen, this gives C ≤ F⁻¹(b) without the coupling.
   - What is new is the strict factor 2q/(1+q) and the direct, self-contained proof.
   - R:525 says "no exhaustive prior-art review". `Thermodynamic tracking bound.md`:88 says no source for a diffusion bipartite second law was checked. Horowitz–Esposito 2014 should be checked for exactly this.
2. **Misattributed telegraph stationary density** (R:74). The Beta/arcsine law for a telegraph-driven linear filter is classical dichotomous-noise theory (Kitahara–Horsthemke–Lefever 1979; Horsthemke–Lefever 1984), not Frydel 2022.
3. **Digital baseline left open when a standard bound decides it** (`Physical interaction…`:30–32). An exact phase-blind sampler of two fair telegraphs gains 2·h₂((1−e^{−u})/2) nats per cycle. That is about 1.154θ at u = 3/4. The learning-rate / Sagawa–Ueda-type second law then requires E_cycle ≳ 1.15θ, while the allowable budget is 0.622θ. Over all u meeting C12 ≥ 1/4, the required normalized work is ≥ 1.47 > w_J ≈ 0.83. So under the note's own "all nonoverlapping contributions" accounting, this digital baseline is infeasible.
   - Caveat: this is my sketch. It assumes no back-action on X and one bath, and noisy sampling was not explored.
   - The note's "no generic Landauer cost per write is assumed" passes over the relevant information-thermodynamic lower bound.
4. **Notation clash.** θ means RC at R:13–21 and k_BT from R:31 onward.
5. **Scope of the title.** "Cross-substrate" (R:1, synthesis :19–20) overstates the content. The comparison is between model classes, Gaussian-linear and binary-saturating. The chemical note (`Exact bounded-input…`:32–40) compares capacities only, with no work accounting, and uses arbitrary rate parameters.
6. **Long-delay "RC advantage"** (R:431–454). It requires s → ∞ and γ → 0. The bounded-s section (R:462–484) shows this advantage is an artifact of unbounded SNR. The synthesis (:143 of the tracking note, :18–20 of the synthesis) reports it correctly, but the headline framing in R:429 ("reverses the ideal-family comparison") should carry the s_max caveat up front.
7. **Relay stationarity** (R:217). With a switch probability of about 10⁻³ per 3 s, the "stationary sign-symmetric relay" is effectively an assumption about initialization, not a dynamical steady state that is reachable on relevant timescales.
8. **Inflated labels.** "Rigorous conditional break-even criterion" (`Physical interaction…`:17) is one subtraction. "Surprisingly" (R:503) introduces a Jensen consequence. "Decision under declared uncertainty" (R:565–574) is interval arithmetic.
9. **Unused reasoning.** `RC observation protocol costs.md`:16–27 stipulates costs m_early and m_late and draws trivially true conclusions from them.
10. **Unresolved delayed-task case.** It relies on first-order upwind finite volumes (`rc_bayes_delayed.py`). I reproduced the refinement sequence (memory beats RC Bayes by about 0.0023 at η = 0.5). The orderings look stable, but nothing is certified, as the note says.

## 4. Strongest and weakest material

**Strongest:**
- T4 and its finite-rate certificate (R:511–533);
- the q_crit complete ordering (R:340–353);
- the bounded-s analysis (R:462–484), which correctly identifies unbounded SNR as the source of the analog long-delay advantage;
- the stationarity switching-rate bound (R:240–258);
- the array → RC limit (R:366–400) as a conceptual bridge: aggregating bits yields graded confidence.

All are clean, correct, short arguments.

**Weakest:**
- The comparator, loading and hysteresis digressions (R:101–220): about 2.5k words of hypothetical-parameter scale checks producing tail bounds like 10⁻³⁷⁵⁹.
- The earlier rate-only bounds (R:221–238), superseded by R:240–256.
- The two-η numerical examples (R:62–70, 83), superseded by the closed forms.
- The sampler note, protocol-cost note and source-budget note: textbook dead ends.
- The synthesis journal (`Cross-substrate synthesis.md`:62–170): about 100 lines of chronological restatement duplicating the theory notes.

## 5. Physical critique and fairness

**Same task:** yes. Same telegraph input, same target X_{t−h}, one current observation, normalized MSE.

**Same accounting boundary:** yes, at the level of the sensing element's steady-state dissipation.
- The RC side counts mean electrical source work A²(1−q)/R, which equals resistor heat.
- The bit side counts work from instantaneous level shifts at X flips, which equals heat, equals T·σ.
- Both are Still-type protocol work on a passive, single-bath system with no feedback. The shifted-potential identity at R:406–412 makes the equivalence explicit.
- This is the standard boundary in sensing thermodynamics, so in my judgment the comparison is fair within that class.

**Same resources:** no, and the notes say so.
- Readout cost is excluded on both sides. Physically it is wildly asymmetric: resolving a 34 μV analog voltage against 64 μV noise is costly, whereas reading a bit is cheap. This exclusion favors RC in the affine and Bayes comparisons.
- The bit reaches η∞² only as γ → ∞, with divergent flip rate. The J_max analysis (R:539–557) partially addresses this.
- The bit's ideal "pure-work channel" that tilts energies is an abstract parametric drive with no specified actuator. The RC's ideal zero-impedance telegraph voltage source is equally ideal.

**Why the bit wins, mechanistically.** At infinite speed both channels have the same Jeffreys divergence per unit work (J/4 = b). For a fixed Jeffreys divergence, MSE capacity is maximized when the posterior magnitude |m| is constant. The bit's posterior has constant magnitude; the Gaussian channel's posterior is dispersed. This is a statement about the shape of the conditional law, not about electrons versus molecules. It is a nice, clean insight and should be stated that way.

**Hardware relevance:** essentially none, and the notes concede this.
- The example uses R = 1 TΩ, C = 1 pF and A ≈ 34 μV, with work of about 5.7×10⁻²² W. At that operating point, real effects would dominate by many orders of magnitude: 1/f noise, dielectric absorption, board leakage comparable to 1 TΩ, source noise and comparator offset (±3 mV typical).
- TLV3691 usage is reasonable and honestly caveated. Quiescent current, offset, hysteresis and bias current are used only as scale checks; the 2.4×10¹⁴ ratio and A/R = 3.4×10⁻¹⁷ A arithmetic are right. I could not re-verify the datasheet numbers, though the 75 nA quiescent current and 17 mV hysteresis match my recollection.
- The scale check's real lesson is that the ideal kT-scale frontier says nothing about which substrate is better in practice.

**Sample-and-hold notes.** These cite Mohammed et al. and Enz et al. only for context. No hardware numbers are used. This is fine.

## 6. Recommendations

1. **Condense the eight RC notes** (about 5.7k words) into one "RC worked example" note of 1–2 pages: dynamics, kT/C, first law, telegraph source power. Archive the sampler, protocol-cost and source-budget notes as dead ends.
2. **Split R** into:
   - (a) a core note of about 3k words: matched-work definition, q_crit, T4 with its certificate, the bounded-s result, the array limit and the switching-rate bound;
   - (b) an archived appendix: comparator/loading/hysteresis digressions, superseded rate bounds, two-η numerics and interval-decision text.
3. **Reframe T4 against prior work.** Cite Still et al. 2012, Barato–Hartich–Seifert 2014 and Horowitz–Esposito 2014. Show that the non-strict version C ≤ F⁻¹(b) follows from the learning-rate second law plus Jensen, and present the strict 2q/(1+q) coupling bound as the incremental contribution. State the mechanism ("constant posterior magnitude maximizes MSE at fixed Jeffreys divergence") as the takeaway.
4. **Rename "cross-substrate"** to "Gaussian-linear versus binary sensor at matched dissipation". Either add energy accounting to the chemical note or label it capacity-only.
5. **Fix the attributions:** dichotomous-noise density (Horsthemke–Lefever) and the linear memory sum (Jaeger).
6. **Revisit the digital-baseline section** with the learning-rate lower bound (§3 item 3). It likely settles the open feasibility question negatively for exact sampling.
7. **Prune the synthesis journal** to its 20-line reading guide (lines 1–22). Move the chronological record to an archive.

Rough redundancy estimate:
- about 60% of the RC notes are superseded or could be merged;
- about 40–50% of R is digression or superseded;
- about 75% of the synthesis journal duplicates the notes.

Overall, roughly half of the cluster's ~31k words could be archived without losing a result.
