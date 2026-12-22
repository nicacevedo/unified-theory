# Theorem register: thermodynamic tracking and retention module

**Purpose.** This register gives one line per result, so that any result can be checked without reading the full notes. Each line states the result, its location, its status and who has checked it.

The model and notation are frozen in the [tracking-bound note](Thermodynamic%20tracking%20bound.md#model-class): an autonomous symmetric telegraph signal at rate r; a finite-state bipartite device with local detailed balance and one bath; b = W_tot/(rθ); A is the total device jump rate.

Created 28 November 2026 (late) during consolidation; it is updated as audits finish.

**Status labels.**
- *Established*: a standard known result, cited.
- *Proved*: a full argument appears in the repository.
- *Proved, audited*: the argument has also been reconstructed or refereed by an agent other than its author.
- *Leading order*: proved only as ε → 0 for each fixed device.
- *Conjecture*, *Refuted* and *Numerical*: as named.

No result is claimed as novel. Several are elementary consequences of known stochastic thermodynamics.

## Current-target tracking

| ID | Result | Where | Status | Checked by |
| --- | --- | --- | --- | --- |
| T1 | W_tot/θ = Q̇/θ ≥ l_Z = rE[m atanh m] ≥ rF(C), so C ≤ F⁻¹(b). Equality only at b = C = 0. The bound is a supremum, approached as γ → ∞ by a direct bit. | [hub](Thermodynamic%20tracking%20bound.md#theorem-current-target) | First step established (Horowitz–Esposito 2014; Barato–Hartich–Seifert 2014); rest proved, audited | Codex referee pass |
| T2 | Exact decomposition b = F(C) + Jensen gap + σ_Z/r. | hub | Proved (identity) | — |
| T3 | Future targets: C_future(u) = e^{−2ru}C, device by device, so the frontier is e^{−2ru}F⁻¹(b). | hub, corollaries | Proved; structure prior art (Becker, Mugler, ten Wolde 2015, SI S1–S2) | Codex referee pass |
| T4 | RC element: E[m atanh m] ≤ 2bq/(1+q) < b. | [restricted comparison](Restricted%20cross-substrate%20work%20comparison.md) | Proved | Codex (author); not separately audited |

## Activity and joint work–activity frontiers

| ID | Result | Where | Status | Checked by |
| --- | --- | --- | --- | --- |
| K1 | Kinetic bound rC ≤ Σ J\|Δm\| ≤ 2A (no thermodynamics). | [frontiers](Tracking%20and%20activity%20frontiers.md) | Proved | — |
| K2 | Joint bound b ≥ inf_v v[atanh(C/v) + atanh(rv/(2A))]. | frontiers | Proved, audited | Codex (author); independent Claude referee (no errors; wording fixed) |
| K3 | Attainment by a prepared gated memory (reducible). Interior points (all small-C points at fixed A) are not attainable by finite-rate irreducible devices, only approached by rare-gate families with mixing time Ω(1/δ); whether every near-frontier irreducible device mixes slowly is open. The gated frontier is the time-sharing convexification of the direct-bit frontier. | frontiers | Proved, audited | as K2 |
| K4 | Activity-only ceiling sup C = min(1, 2A/r); not attained at finite work. | frontiers | Proved, audited | as K2 |
| K5 | The direct bit is work-optimal iff A ≥ A_crit(C) ∼ 3r/(2C). | frontiers | Proved, audited | as K2 |
| K6 | Classification: b ≥ v[atanh v + atanh(rv/(2A))], attained by one direct bit. | frontiers | Proved, audited | as K2 |
| K7 | One-time decision equivalence: any finite posterior law is realized by prepared passive two-state branches at no more work and the same activity. | frontiers | Proved, audited | as K2 |
| K8 | General finite Markov signals, asymmetric extensions, finite-action design, rate caps, state compression, multiclass frontier. | frontiers; [Track I audit](Track%20I%20frontier%20audit.md) | General posterior transport, compatibility, coarsening/compression and finite-action program independently reconstructed; rate-cap flow and symmetric reduction reviewed (activity threshold corrected). Other extensions not fully audited. | Codex (author); ChatGPT scoped reconstruction |
| K9 | Sentinel: C = A/r (singular ideal limit); superseded as an optimum by K4. | [activity note](Activity-limited%20tracking.md) | Proved; suboptimal | — |

## Retention (past targets)

| ID | Result | Where | Status | Checked by |
| --- | --- | --- | --- | --- |
| R1 | Passive devices, weak coupling: lim C_h/b ≤ G(rh), attained by a single mode at γ*(h). | [weak coupling](Weak-coupling%20retention.md) | Leading order, audited. **Single-bit case is prior art** (Mancini, Marsili, Walczak 2015, γ ≥ r branch) | Codex (leading coefficients) |
| R2 | Driven devices with an equilibrium base, weak coupling: same bound for total work. Driven cost = passive cost + cycle cost + baseline cost. | weak coupling | Leading order, audited after correction; pointwise, uniformity open | Claude (author); Codex audit found and fixed an error in the dissipation step |
| R3 | Strong conjecture C_h ≤ G(rh)F⁻¹(b). | [conjecture](Nonlinear%20retention%20conjecture.md) | Refuted (analytic clipping argument) | Codex and Claude |
| R4 | Question B: C_h ≤ F⁻¹(b). | conjecture | Conjecture; proved for the single bit and the RC element | — |
| R5 | Question A: J_h/4 ≤ G(rh)·b. | conjecture | Conjecture; proved at h = 0, b = 0, weak coupling, and for every two-state device with equal relaxation rates (Codex proof, checked by Claude). Unequal-rate two-state devices (29 Nov): exact scalar reduction (Codex, numerically checked by Claude); proved on the label-invariant half (p−½)(e₊−e₋) ≥ 0 (Claude, audited by Codex, p = ½ gap fixed) and on a weak-coupling region of the other half (Codex, checked by Claude); remainder open. Targeted cluster search (820 configurations, ≤ 12 states, rh ≤ 4, b ≤ 3): no violation; top ratios rechecked at 50 digits (max 0.99686752) | Codex referee of the search and of the driven values
| R6 | Question C: passive optimality at finite coupling. | conjecture; [falsification search](../04_Experiments/Retention%20falsification%20search.md) | Open; not implied by A. **Numerical evidence against C at fixed state count** (29 Nov): at (rh, b) = (0.5, 3) and (1, 3), driven 10–16-state devices reach R = 0.5585 and 0.4455 under a hard work floor. The best passive devices found, including general graphs with up to 16 states, homogeneous and two-population bit arrays and 65-state lumped arrays, stay at or below 0.5235 and 0.413. The supremum over passive devices of every size is unknown. **Correction (29 Nov, late): this evidence was an artefact of the passive parameterization (energy span capped at 20 kT).** Certified passive devices (tree supports) reach R = 0.558478789 at (0.5, 3), above the best driven record (0.558340), and 0.439145 (n = 10) and 0.460397 (n = 14, certified) at (1, 3), above every driven device found under the exact floor (best 0.4394); the earlier 0.4455 was a 16-state ring at b ≈ 2.9996, just under the floor. No numerical evidence against C remains. See [passive versus driven](Passive%20versus%20driven%20separation.md#5-correction-the-numerical-fuel-substitutes-for-state-count-gaps) | Codex reproduced the driven values independently; ranking is not a proof. Passive values certified by interval arithmetic (`certify_capacity.py`) |
| R7 | m_h′(0⁺) = rm₀, hence C_h′(0⁺) = 2rC₀. | conjecture | Proved | Codex (derived), Claude (written proof, finite-difference check) |

## Multi-horizon capability

| ID | Result | Where | Status | Checked by |
| --- | --- | --- | --- | --- |
| M1 | At weak coupling, the capability operator per unit work is a convex combination of single-mode rank-one operators. Prepared mixtures and products of bits attain every combination. | [multi-horizon](Multi-horizon%20capability.md) | Leading order; elementary from R1. Driven devices: inequality only | Claude (author); Codex audit (corrections applied) |
| M2 | Linear multi-horizon objectives are optimized by one compromise mode. Simultaneous requirements can need up to n modes, with work savings up to ≈1.515 for horizons (0, 3/r) (refined). | multi-horizon | M1 consequence proved; ratios numerical | Codex (independent recomputation) |
| M3 | Finite coupling: fast plus slow bits beat the best single direct bit by 1.5–2.3× for one requirement family. (C₀ ≥ 0.8, C₃ ≥ 0.05) is unreachable by any single bit, but two bits reach it at finite work. | multi-horizon | Separation proved, audited; ratios numerical | Codex |

## Temporal change detection (target Y = X_tX_{t−h}, capacity D_h)

| ID | Result | Where | Status | Checked by |
| --- | --- | --- | --- | --- |
| D1 | Symmetry lemma. Under a joint flip symmetry (x, z) → (−x, σz), E[Y\|z] = E[Y\|σz]. The symmetric direct bit therefore has D_h = 0 at every work. The two-state case has an exact closed form; D_h > 0 exactly when E[XZ]·d₁ ≠ 0. | [change detection](Temporal%20change%20detection.md) | Proved, audited | Codex (author); Claude (proof read, closed form checked against a generator to 10⁻¹⁵) |
| D2 | Weak coupling: E[Y\|Z] − ρ = O(ε²) and D_h = O(ε⁴) for every regular analytic family. So D_h/b → 0 whenever b ≥ cε² or the driven base dissipates. | change detection | Leading order, pointwise; audited | Codex (author); Claude (checked) |
| D3 | Two-bit comparator, exact at all couplings: D_h = η₁²η₂²H₁₂²/[(1−ρ²)(1−η₁²η₂²c₁₂²)], b = Σq_iη_i atanh η_i. | change detection | Proved, audited | Codex derivation; Claude extension; Codex audit of the extension (correct) |
| D4 | Sparse excursions, fixed generator: D_h/b → (posterior information per excursion)/(work per excursion). Two-state low-work slope κ₂ ≈ 0.0904, 0.1053, 0.0729, 0.0159 at h = 0.5, 1, 2, 4. | change detection | Formula proved under fixed-generator assumptions. κ₂ values numerical, and two independent computations agree to 4 digits. Optimality of the sparse family is open | Codex (formula, sparse optimum); Claude (cluster search) |
| D5 | Numerical frontier for ≤ 8 states and lumped arrays up to 81 states. sup D/b ≈ 0.127–0.128 (h ≤ 1), 0.104 (h = 2), 0.063 (h = 4). Persistence detectors are best at moderate work. At high work, a driven 12-state ladder acting as a fuel-driven timer (D = 0.592 and 0.506 at b ≤ 10, h = 0.5 and 1) beats every passive device found, including 289-state arrays with about 700× its activity; graded passive arrays win at h ≥ 2 or b = 30. κ saturates at 7–12 states. Activity caps reorder the high-work architectures. Weakly coupled symmetric designs are about 100× worse at b = 0.01. **Correction (29 Nov, late): the driven-over-passive rankings were largely an artefact of the passive parameterization (energy span capped at 20 kT).** Passive devices (tree supports, or cyclic with exact zero affinity) match the driven records within 1% in most cells, e.g. certified 0.409570 vs 0.409569 (n = 4), 0.505725 vs 0.505743 (n = 6) at h = 0.5, b ≤ 10; see [passive versus driven](Passive%20versus%20driven%20separation.md#5-correction-the-numerical-fuel-substitutes-for-state-count-gaps). | [experiment](../04_Experiments/Change%20detection%20search.md) | Numerical | Codex audit: 44 top records reproduced at 40 digits (relative error ≤ 1.2·10⁻¹⁰); interpretation corrected. Phase 2: 16 records reproduced at 50 digits; timer mechanism confirmed qualitatively |
| D6 | Uniform arrow-of-time bound: I(Y;Z_t) ≤ hσ, hence D_h ≤ [2h/(1−e^{−2h})]·b for every finite device (passive or driven, any size). So κ* is finite. Proof: path reversal, the autonomy of X, data processing and Pinsker. | change detection §4a | Proved, checked. **Corollary of Bo, Del Giudice and Celani (2015) Eq. 6** (continuous-time stationary limit, plus F ⊥ X_t), which also gives the stronger I(F;Z_t\|X_t) ≤ hσ; the path-reversal proof is independent (correction of 29 Nov, late). Generalized to every statistic of the window's flip times (Claude; Codex audit: correct with fixes). Corollary: KL(P(X_{t−h},Z_t)‖P(X_t,Z_{t−h})) ≤ hσ (audited: correct). Loose by 12–130× against the best devices; the sharp constant is open | Codex (author); Claude (proof checked, inequality verified on 248 optimized devices) |

## Passive versus driven devices (29 November 2026, late)

| ID | Result | Where | Status | Checked by |
| --- | --- | --- | --- | --- |
| P1 | Forest lemma: if each fixed-x support is a forest, the rate tensor has a passive realization with the same path law, b and A. A fixed-x generator is passive-realizable iff all its cycle affinities vanish. Driving can matter only through fixed-x cycles. | [passive vs driven](Passive%20versus%20driven%20separation.md) §2 | Proved (elementary) | Codex (author); Claude (checked) |
| P2 | Whole-window bound: I(X_{[t−h,t]}; Z_t) ≤ (1 + rh)·b for every device; hence I(G;Z_t) ≤ (1+rh)b for every window statistic and C_h ≤ 2(1+rh)b. | §3 | Proved; combination of the learning-rate bound (T1, first steps) and Bo et al. 2015 Eq. 6, with a direct continuous-time path-KL proof | Claude (author); Codex audit (correct) |
| P3 | Kinetic-only coupling needs fuel: passive devices with signal-energy modulation range δ = osc(g/θ) have b ≤ δ/4, so I(X_{[t−h,t]};Z_t) ≤ (1+rh)δ/4. An explicit flat-energy driven 3-state device has certified D_{1/2} = 9.0675·10⁻⁶ at b = (5/93)log 2. Separation under this added design-space constraint. δ = 0 case contained in Bo et al.'s equilibrium corollary | §4 | Proved, audited (units fix applied); witness certified | Codex (author); Claude (checked; interval certificate) |
| P4 | Tracking: passive sufficiency at fixed work. Every driven device with b > 0 has C < F⁻¹(b) (T1), and passive two-state memories approach F⁻¹(b) at the same b; so for each driven device a passive device with no more work and higher C exists (activity unbounded). | §6 | Proved (corollary of T1) | Codex (author); Claude (checked) |
| P5 | Numerical: with cap-free passive families, the best passive device found matches the best driven device within 1% in most cells of change detection and retention, and exceeds it in several; in particular question C's evidence disappears. Residual gaps are attributed to optimization until shown otherwise. | §5 | Numerical; key passive records certified | Claude (searches); Claude certification agent (interval certificates) |

## Track I refinement (29 November 2026)

| ID | Result | Where | Status |
| --- | --- | --- | --- |
| I1 | Finite-action optimum attained when finite for prepared class; multiclass joint rate-cap feasibility A>k(d−1)t; rate-only LP infimum unchanged by requiring passivity. | [Track I audit](Track%20I%20frontier%20audit.md) §§1–2 | Proved; regression checked; new refinements await separate referee |
| I2 | Exact modulation-constrained passive binary current-task region: vH≤b and 4H≤δ; H=atanh(C/v)+atanh(rv/(2A)). Prepared gates attain. | audit §3 | Proved; author numerical checks; separate referee pending |
| I3 | Passive b≤(δ/4)tanh(δ/4)≤δ²/16; quadratic history bound; existing parity witness separates for δ≤0.009. | audit §4 | Proved; inherited certified witness; separate referee pending |

Dechant (2022) is direct prior art for the fixed-activity device entropy term in K8. No novelty established.

## Track II refinement: task–mechanism compatibility (29 November 2026)

| ID | Result | Where | Status |
| --- | --- | --- | --- |
| U1 | Reversible strongly lumpable input: exact one-time quotient posterior work/activity frontier; driven-allowed rate-cap aggregation and lift preserve cap and device state count. | [Task structure and physical interaction](Task%20structure%20and%20physical%20interaction.md) §1 | Proved from K8 and log-sum; author checked 100 ensembles; independent referee pending |
| U2 | Independent n-input parity: joint-coupling work-only supremum F⁻¹(w/n); local factorized supremum [F⁻¹(w/n)]ⁿ, mixtures bounded by 3w/(4n); finite passive joint witness strictly separates even all local mixtures at equal modeled work/activity. | benchmark §§2–3 | Proved; independent implementation by author (60 generators plus witness); independent referee pending; not full hardware advantage |
| U3 | Posterior-law completeness for finite one-time decisions, unrestricted quadratic operator, symmetry restrictions and autonomous future-only decision reduction. | [Unified computational theory](Unified%20computational%20theory.md) §3 | Standard decision/projection identities and restricted corollaries; no novelty claim |
| U4 | Labeled independent mixtures convexify expected resource/risk vectors, not physical composition; fallback mixing removes expected-budget slack with quantified loss penalty under stated assumptions. | unified theory §§4–5 | Proved; established convexity plus scoped deduction; separate referee pending |

## Simultaneous-task architecture refinement (29 November 2026)

| ID | Result | Where | Status |
| --- | --- | --- | --- |
| S1 | Exact J posterior-orbit work/activity variational frontier for three simultaneous sign-character tasks, finite-value attainment with <=5 orbit types (<=20 states), dual certificate template. | [Simultaneous tasks and architectural optimality](Simultaneous%20tasks%20and%20architectural%20optimality.md) §2 | Proved from K8; separate referee pending |
| S2 | Exact factorized-local and local/parity-specialist portfolio moment frontiers, <=5 atom types; exact work-only local sufficiency for d12<=d1*d2. | simultaneous tasks §3 | Proved; separate referee pending |
| S3 | For d=(1/4,1/4,1/4), a finite irreducible passive four-state joint device at A/r=20, w=0.5 ln 5+atanh(1/40), beats every local/parity-specialist prepared portfolio (w>=0.85 even without activity cap). | simultaneous tasks §4 | Proved by analytic rational certificate; generator checked; separate referee pending |
| S4 | Exact finite-rate three-bit concurrent-hybrid evaluation via character recursion; no global hybrid optimum claimed. | simultaneous tasks §5 | Proved; 41 full-generator checks; separate referee pending |
| S5 | Fixed-input graph transport posterior frontier W/theta=ell+2J_G atanh(J_G/A); conservative attainment, subject to free energy/rates. | [Proof closure](Posterior%20frontier%20proof%20closure.md) §5 | Specialization of Dechant 2022; proof supplied; no novelty claim |

Proof closure §§1–4 supplies K8/I1 compatibility, compression, finite-action and rate-cap details, I2 threshold boundary proof, independent exact-rational I3 witness enclosure, and U1 extension to simultaneous forward/reverse lumpability. The contributor authored the earlier refinements; this does not upgrade them to independently audited. The [independent local review](../05_Research_Journal/Independent%20review%20of%20Track%20I%20and%20II%202026-11-29.md) remains the separate reviewer record. S3 applies only to specialist portfolios, not arbitrary concurrent hybrids or communicating devices.

## Concurrent-hybrid closure and physical interactions (29 November 2026)

| ID | Result | Where | Status |
| --- | --- | --- | --- |
| S6 | Three-direct-bit H capacities componentwise bounded by static noisy-character channel u_i=eta_i q_i, work >= sum k_i F(u_i); exact work-only variational infimum including mixtures. | [Certified concurrent hybrid separation](Certified%20concurrent%20hybrid%20separation.md) §1 | Proved by finite exact polynomial certificate, author verification; separate referee pending |
| S7 | Every H mixture (also P and mixtures of both) needs w>=0.86 at three quarter-capacity demands even with unlimited activity; finite mixture w<0.922, alpha<20, demands with slack. S3 joint witness w≈0.829724 strictly separates. | hybrid note §2 | Exact integer Bernstein lower certificate and rational feasible witness checks; separate referee pending |
| S8a | General continuous posterior-score minimum with finite-value attainment, <=d_input+K+1 atoms; transitive symmetry <=K+2 orbit types; self-contained S1/S2 proofs. | [Manuscript proof core](../06_Manuscripts/Task-dependent%20resource%20frontiers.md) §§1–3 | Proved from K8; author consolidation, separate referee pending |
| S8b | Fixed product posterior complete-vs-single-coordinate graph cost gap; at d1,d2>0 and d12<=d1*d2, J strictly beats L for sufficiently large finite activity despite equal work-only infima. | manuscript §4 | Proved; no explicit finite threshold or hardware advantage; separate referee pending |
| S9a | Chemostatted single-complex source/device network realizes S3 with explicit compensated input flips and net fuel flux r/2; instantaneous mismatch-flag exchange reproduces its generator. | [Explicit interaction and source accounting](Explicit%20interaction%20and%20source%20accounting.md) §1 | Local-detailed-balance construction, exact rational flux check; ideal reservoirs, no hardware claim |
| S9b | Common Poisson thermal refresh register with exact capacity/work/activity; work-only dominated by static local atoms, so S7 lower bound applies including prepared mixtures. | source note §2 | Proved; exact generator check; not all digital protocols |
| S10 | Explicit continuous readout register with compensated back-action, exact capacity and resource formulas, stationary reuse; finite readout example loses ideal cost margin. | source note §3 | Proved formulas and exact rational resolvent checked; no universal readout lower bound or matched full-cost ranking |

The local review at 71b2261 supports S3 analytically and reproduces the earlier checks, but does not independently referee S1/S2 boundary/attainment or all of S5/U1. The new manuscript makes those claims self-contained for a separate referee; no audit status is upgraded by the author. S7 resolves the declared H family, **not arbitrary concurrent specialists or communicating architectures**. The source construction assumes abstract chemical configurations and ideal chemostats. No novelty or hardware ranking is established.

## Rules for this register

- An entry is not upgraded to "audited" by its own author.
- If an assumption changes in a module, every entry that depends on it is downgraded until rechecked.
- Numerical results are labelled *Numerical* and never count as proofs.

**Review revision (29 November 2026, [review of 5e3e44e](../05_Research_Journal/Review%20of%20hybrid%20certificate%20and%20physical%20models%202026-11-29.md)):** S6–S10 checked and correct as stated. S7 sharpened to **S7′**: every H/P mixture needs w>=350507/400000=0.8762675 at d=(1/4,1/4,1/4), unlimited activity (exact Bernstein certificate, [review_hybrid_tight.py](../04_Experiments/review_hybrid_tight.py)); a static P witness gives work-only value <0.8764, so 0.8762675 <= inf w_H <= inf w_P < 0.8764 (tighter upper enclosure ≈0.8763727). The gap is <1.1e-4 using the tighter enclosure; exact equality remains unproved. A rational P mixture of direct bits gives w<0.907 at alpha<=20, so 0.8762675<=inf w_H(alpha<=20)<0.907. Certified J margin over H/P/refresh: 0.0465433. Any work-only benefit of concurrency at this symmetric benchmark is below the certified gap; status: proved (S7′ lower certificate and witness), exact equality and conjecture that optimal static H atoms use at most two channels remain numerical.

## Interaction and matched observation refinement (29 November 2026)

| ID | Result | Where | Status |
| --- | --- | --- | --- |
| S11 | Fixed passive generator energies differ by constants on fixed-input graph components; net stationary source work invariant; gross transfers need not be. S3 has identical additive-energy realization (no four-body stable-state term). | [Energetic and kinetic realizability](Energetic%20and%20kinetic%20realizability.md) §1 | Proved; exact flux/gauge checks; separate referee pending |
| S12 | Exact symmetric additive-energy imperfect-gate posterior/resources and fixed-posterior inverse frontier. With u=38, v=7.1, 0<=epsilon<=0.001, all quarter demands met, activity<20 and w<0.865; positive-leakage strict separation from S7'. | kinetic note §2 | Proved; exact generator and rational log enclosure; separate referee pending |
| S13 | Explicit two-flag feedback channel, local detailed balance with compensated back-action, exact work/activity balance and fast-flag limit. Finite example meets accuracy but flag work>134 and flag activity>4000. | kinetic note §3 | Proved model formulas, exact rational stationary example; not optimized or universal |
| S14 | Common M-state thermal refresh readout: posterior resolvent/character attenuation, autocorrelation-dependent work and activity including idle. | [Matched readout and architectural reversal](Matched%20readout%20and%20architectural%20reversal.md) §§1–3 | Proved; standard conditional identities plus explicit accounting |
| S15 | Same four-state readout beta=19/20,L=20: every symmetric hard-gated J0 mixture needs w>=129591/36100≈3.589778 at final quarter capacities, even without activity cap. Explicit P0 finite portfolio has w<3.586, total activity<20, demands with slack. | matched readout §4 | Exact symbolic resolvent, 691-box integer Bernstein proof, rational feasible witness; separate referee pending; not a ranking of unrestricted J/P |

S11–S12 supersede the review's energetic necessity interpretation: kinetic dependence remains essential to the specified witness, but stable-state energies can be additive. S15 is a certified reversal for **J0 versus P0** under a fixed common readout, not all integrated architectures. New certificate script: [certify_interfaces.py](../04_Experiments/certify_interfaces.py). Previous S7' remains valid at direct state observation. The local review is a second-agent review, not human peer review. New author results await separate referee; no established novelty or complete hardware comparison.

## Dynamical interface composition (30 November 2026 UTC)

| ID | Result | Where | Status |
| --- | --- | --- | --- |
| S16 | For general positive thermal refresh K, exact labeled joint law, extra work (KL contraction), activity (row-inner-product contraction), two-time transfer rule including repeated rates. (U,T,W,A) closed under finite serial compensated refresh cascades. | [Dynamical interfaces](Dynamical%20interfaces%20for%20physical%20composition.md) §2 | Proved; 24 exact rational generator comparisons and work coefficient/activity checks; separate referee pending |
| S17 | For fixed labeled margins and common input dynamics, incremental work probes over positive binary K identify T at each rate; labeled joint law probes recover U. Exact operational equivalence, not minimum state dimension or universal task sufficiency. | dynamical interfaces §3 | Proved by finite probe argument; separate referee pending |
| S18 | Bounded-order rational transfer equality from finitely many exact samples; exact cascade evaluation with repeated-rate derivative data; uniform pair-TV and joint-TV approximate substitution with explicit mean work/activity error bounds. | dynamical interfaces §4 | Proved; standard rational/probability tools; separate referee pending |
| S19 | Reciprocal finite-state counterexamples: identical U/work/activity yet unequal symmetric readout costs; equal return transforms but unequal general readout activity; equal full two-time law yet unequal three-time moment. | dynamical interfaces §5 | Proved; exact rational counterexample checks; separate referee pending |

[Revision audit](../05_Research_Journal/Revision%20audit%20and%20manuscript%20readiness%202026-11-30.md) records the scoped author reconstruction of S11–S15 including the 691-box certificate, exact witness checks and verification limits. It does not upgrade independent-review status. S16–S19 are restricted to their stated contexts; full joint (U,T,W,A) physical realization/optimization is open. Lean/Mathlib unavailable; no formal Lean verification claim.

| S20 | Conditional temporal coupling constraint given U and autonomous input, finite transport outer relaxation for readout work/activity, posterior-only TV/KL lower bounds. | [Posterior-constrained temporal transport](Posterior-constrained%20temporal%20transport%20bounds.md) | Proved by marginalization, coupling and log-sum; exact rational example; separate referee pending; not sufficient physical realizability |

## Final author-side co-design extension (30 November 2026 UTC)

| ID | Result | Where | Status |
| --- | --- | --- | --- |
| S21 | Tag-resolved stationary flows strengthen S20 with graph, activity and exit-cap constraints; shared-rate factorization gives exact single/multi-rate realization for fully observed fixed finite device with admissible ratios; finite-cap attainment for fixed positive U in driven-allowed class. Strict binary rate-cap lower example. | [Joint posterior–dynamical design](Joint%20posterior-dynamical%20design.md) §1 | Proved; exact stationary flow and rational inequalities checked; separate referee pending; not exact hidden-state realization |
| S22 | Exact binary co-design at fixed symmetric posterior and fixed mean upstream activity: downstream readout can favor asymmetric relaxation, unique optimal squared asymmetry given by monotone derivative-ratio test/quadratic root; strict rationally certified witness. | joint design §2 | Proved; 60 exact rational generator cases, derivative identity and log bounds verified; separate referee pending |

The last two committed scripts at e33a827 were reconstructed byte-for-byte (Git blob hashes c9f7302d01479e05faea125b7d24106722707685 and 659b7c0f22ca825b1ebc808574ac416402d5314e) and rerun successfully. New [check_joint_design.py](../04_Experiments/check_joint_design.py) passed exact checks. See [referee handoff](../06_Manuscripts/Referee%20handoff.md) for scope and evidence. No independent audit status upgrade.

**Review revision (30 November 2026, [review of S11–S22](../05_Research_Journal/Review%20of%20S11-S22%202026-11-30.md)):**
- S11–S22 are mathematically correct as scoped.
- **S22′** (exact certificate, [check_codesign_dominance.py](../04_Experiments/check_codesign_dominance.py)): every asymmetric S22 design (G,d≠0) is strictly dominated by the symmetric design G′=G−d²/(G+λ+r). It has the same P, capacity and readout costs, and strictly lower upstream work and activity. S22's asymmetric optimum is therefore valid only at pinned upstream activity.
- S15 reverses only the symmetric hard-gated J0 subfamily (J0 infimum ≈3.5999 numerically).
- S21's fully observed formulation is a reparametrization; its rate-cap bound is the new content.
- Dynamical interfaces line 101: replace "trace factors of T multiply" by "trace factors of B(t) multiply".
- The b5ba058 review's R3 "four-body term required" is retracted (S11), and its H=P statement is a 1.05e-4 bracket.

## Literature-led extension (30 November 2026)

| ID | Result | Status |
| --- | --- | --- |
| S23 | Exact parallel mixed-law transform and operational converse; known-hidden-order finite word bound (standard automata argument). | Author proof; [parallel note](Parallel%20physical%20interfaces.md) §1 |
| S24 | Arbitrary odd-order reciprocal hidden-process hierarchy, identical lower mixed laws and mean work/activity but different current-input capacity after parallel physical readouts. Exact n=3 witness. | Author proof; exact rational checks; no fixed-tolerance lower bound |
| S25 | Finite feedforward refresh DAG evaluation by backward query expansion; explicit TV resource bounds. | Author proof; restricted feedforward interface |
| S26 | Short integral proof of S22′; complete variable-rate optimum for fixed-posterior binary class with a common readout and activity caps. | Author proof; symbolic identity check; [joint design](Joint%20posterior-dynamical%20design.md) §4 |

The fdcc216 second-agent review verified S11–S22 as scoped, not external peer review. The hidden-state K8 projection and repeated-rate derivative arguments are supplied in the parallel note. New S23–S26 require independent review. [Literature-led map](../05_Research_Journal/Literature-led%20research%20map.md) distinguishes published open directions from proposed precise problems. No novelty claim.

## Review revision (30 November 2026, second agent)

| ID | Statement | Location | Status |
| --- | --- | --- | --- |
| S23–S25 | Parallel bank, order bound, parity hierarchy, feedforward networks | [Parallel physical interfaces](Parallel%20physical%20interfaces.md) | Independently refereed (subagent), including full-chain n=3 reproduction; correct with convention fixes. Order hierarchy known in automata/HMM theory. |
| S26 | Variable-G binary optimum | [Joint design](Joint%20posterior-dynamical%20design.md) §4 | Reproduced at 30 digits and by grid search; proof checked. |
| S27/S27b | Order-k agreement ⇒ TV ≤ sqrt(e_{>k}(a)) ≤ sqrt(Σ_{m>k}B^m/m!) for any bank of independent noisy readers and for fan-out trees; tight at n=k+1 | [Noise-limited abstraction order](Noise-limited%20abstraction%20order.md) | Reviewer-proved; random/exact checks; mechanism folklore (piling-up lemma, bounded independence + noise, noisy-leakage masking); external referee pending |
| S27c | Risk difference ≤ min(coupling, ½sqrt(N)Λ/(Λ+g)); product bound for the X-dependent part | same | Reviewer-proved; checked on S24 chains; product bound for the risk open |

## Historical bridges and reduction (30 November 2026)

| Result | Evidence and scope |
| --- | --- |
| Constructive stationary flux reduction (0237898) | [Reduction note](Constructive%20resource-preserving%20reduction.md): no greater ideal upstream mean work/activity and projected path/context error bound; corrected 3 Dec: flux-matched rates also uniquely minimize forward projected-path KL at fixed positive horizon on supported rows; standard aggregation/KL ingredients, author proof and finite checks |
| Loaded vs insulated thermal readers (a1016b1) | [Classical realization and physical loading](Classical%20realization%20and%20physical%20loading.md) A: matched posterior and fixed attempt rates, loaded activity strictly smaller, opposite work rankings certified; not unrestricted optima |
| Scalar readout resource state complexity (a1016b1) | Same B: worst-case Theta(1/epsilon) states for normalized symmetric thermal probe work over all rates, reversible fair-bit targets, prepared upper class, general stationary Markov lower competitors; not fixed bandwidth or task-accuracy necessity |

[Historical foundations and prior-art audit](../05_Research_Journal/Historical%20foundations%20and%20prior-art%20audit.md) attributes historical components and identifies unresolved novelty checks. All new general proofs await independent review.

**Fixed-bandwidth state complexity:** [Classical realization and physical loading](Classical%20realization%20and%20physical%20loading.md) C: Theta(log(1/epsilon)) states at fixed root exit cap and probe band [3,6], including absolute incremental work-rate tolerance. Prepared upper class, irreducible reversible lower targets, arbitrary finite stationary Markov competitors. Author proof; exact finite checks; independent review pending.

## Rare-observation prediction (Dobrynin–Stroujkova model)

Model, the 1/2/≥3 hierarchy under a cap, and the S8/S9 constructions are prior art: [Dobrynin and Stroujkova 2026](../01_Literature/Dobrynin%20and%20Stroujkova%202026.md), arXiv:2611.20248v1. The entries below are extensions; see [Rare observations without rate caps](Rare%20observations%20without%20rate%20caps.md).

| ID | Result | Where | Status | Checked by |
| --- | --- | --- | --- | --- |
| RO1 | Cap-free two-state posterior bound \|E[Y\|M=i]\| ≤ ηx(1+x), so C_M ≤ η²x²(1+x)²; with S8, memory-only two-state G = Θ(P²) without exit cap, any η. Answers the preprint's S11 second question. | §2 | Proved, audited | Claude referee (hand); Codex referee; 200+48 exact random models |
| RO1s | Leading constant sharp: fast copy memories give C_M → η²x²/(1+x)². | §5 | Proved (elementary) | exact check |
| RO2 | Clipped-entropy bound C_M ≤ C_(Z,M) ≤ η(7f+4P_m/θ)/(r ln(r/f)) for ln(r/f) ≥ 10, uniform in states, graph and finite rates, including η=1; G_τ ≤ (Φ(q)η/r)max(7/E_s,4/θ)P/ln(rE_s/P). Answers the S11 first question. | §3 | Proved, audited | Claude referee; Codex referee |
| RO3 | Cap-free work converse P_m/θ ≥ (rLC/η − 7f)/4 (cap-free counterpart of preprint S7.15). | §3 | Proved, audited (corollary of RO2) | as RO2 |
| RO4 | Readout-interface hierarchy: joint (Z,M) readout gives n=1: Θ(P²) exactly; n=2: Θ(P/ln) via a two-state lag memory (leading-order formula, exact checks to f=10⁻⁹) + RO2. The "third state" threshold holds only for memory-only readout. | §5 and quantitative continuation §1 | Upper and lower orders proved; exact lag solution audited by agents | `check_rare_observation_interfaces.py`, `check_interface_continuation.py` |
| RO5 | Independent exact reproduction of preprint S9 coefficients (K₃ = 4.095×10⁻⁴, P_m coefficient 3/4). | §5 | Numerical (exact stationary) | same script |

## Targeted quantitative interface continuation (30 November 2026)

[Proofs and evidence](Quantitative%20interface%20continuation.md): RO4 joint-readout lower asymptotic now proved by exact closed stationary moments, including the mutual-information coefficient for the lag family. T1 product bound for actual fair binary classification with autonomous telegraph input (no genie, no full-state reversibility). T2 order-n temporal moment gap at least 3/8, and for odd n scheduled-sample Bayes-risk gap at least 585/4096, with growing kinetics, state count, coupling and window; not an autonomous refresh-bank lower bound. T3 extends S27 to merging DAGs through a noisy-access boundary, with distinct first-layer event/path budget instead of final-output count. Exact checks passed; author proofs, independent review pending, novelty not established. Earlier general-loss T1 question remains open.

## Autonomous refresh and pulse-access continuation (30 November 2026)

[Proofs](Autonomous%20refresh%20and%20pulse%20access.md): T2 autonomous fixed-tolerance lower family, gap ≥11/32 for odd order n with B=64n² and O(θ n² log n) modeled work. T4 conditional work-price bound B≤(1/g+1/λ_min)W_bank/θ under root autocorrelation envelope and minimum refresh rate; no universal coupling-to-dissipation conversion. Reciprocal pulse-channel model (distinct from held sensor): C_M≤(5f+2P_m/θ)/(r ln(r/f)), no uniform exit cap or memory-order cap; exact two-state attaining construction, versus ideal free timestamp linear scaling. 72 exact generator cases and phase/probability checks; logs floating point. Author proofs, independent review and novelty clearance pending.

**Sharp pulse coefficient:** [Sharp pulse asymptotics](Sharp%20pulse%20asymptotics.md) proves lim G*_τ(P) ln(P_ref/P)/P = θ^(-1) integral Φ(exp(−r(t+τ))) dt for separately resolved reciprocal pulse memories, arbitrary finite size and finite rates (no uniform caps). Upper bound uniform via age-resolved KL, lower via reciprocal finite age stages with explicit limit order. Zero horizon coefficient (ln 2−π²/24)/(rθ). Also an Ω(n²) coupling converse in anonymous iid parity-tuple sampling at fixed alignment cap, not general autonomous banks. 24 exact full-chain comparisons, 16 exact directed-block checks, numerical coefficient/limit checks; independent review pending.

**Review 1 Dec 2026 ([note](../05_Research_Journal/Review%20of%20autonomous%20access%20and%20sharp%20pulse%20results%202026-12-01.md)):** RO4-exact, T1–T4, pulse bound, sharp coefficient and anonymous converse re-derived by hand and by an independent Codex pass; no errors. RO4 row above is superseded: lower asymptotic is now proved exactly. Note ID collision: register T1–T4 (tracking) ≠ project targets T1–T5. New numerical finding (not proof): optimized K-state pulse memories reach 0.465, 0.633, 0.720, 0.774 of the sharp coefficient for K=2–5 (deficit ≈0.33/K); one-sided records halve state count at no leading-order loss; at finite power the approach is ≈(ln 1/P)^(-1/2). Conjecture P1 recorded there.

## Access-constrained unification (1 December 2026)

To avoid collisions with tracking T1–T4 and passive-forest P1, project targets are hereafter named Goal-T1…Goal-T5; the finite-memory conjecture is FM1. Historical IDs remain unchanged.

[Proof note](Access-constrained%20computational%20equivalence.md): exact fixed-posterior access-factorized convex realization (generalizes K8 admissible rates); Blackwell access substitution preserves the unmarked generator/activity and contracts resolved mean heat (common acquisition boundary); latest-observation-and-age approximation with matched marginals and O(f²) joint L1 error; exact limiting multi-task rare-pulse benefit region for eligible convex locally flat Hölder scores; finite-action visible/invisible prior-tie distinction; directed-stage FM1 deficit Θ(1/K) proved. The latter is not a general finite-state converse. Author proofs, 36 exact access checks, nine exact rare-block checks and numerical checks including acquisition; independent referee and novelty review pending. The one-time statistical approximation does not itself guarantee dynamical work equivalence.

## Finite-memory and kinetic frontiers (72174d1; reviewed 2 December 2026)

[Proofs](Exact%20memory%20order%20and%20kinetic%20frontiers.md), [review](../05_Research_Journal/Review%20of%20finite-memory%20and%20kinetic%20frontiers%202026-12-02.md). FM1(i): global K-state leading coefficient for scalar eigenmode scores = best (K−1)-point lower Riemann sum, all topologies (posterior-cut inequality); squared score C_K=(a²/2rθ)(1−1/K); log score deficit Θ(1/K), K=2 optimum 46.525%. Kinetic: exit ceiling Γ gives region down conv{I_Γ(o)/θ}; squared 2Γ/(2Γ+r). Joint orders K, Γ/r = Θ(1/ε) in the coefficient limit only. §6 access simulation ⇔ garbling (acquisition comparison needs E_A≤E_B). Status: author proof; hand re-derivation, Codex pass, 8000 independent random-memory tests; no external referee; finite power (FM1(ii)) open.

## Bounded-bias joint frontier (2 December 2026)

[Proof](Bounded%20transition%20bias%20and%20joint%20resource%20frontier.md): for normalized budget b=P/(rθ), L=ln(1/b), D=A(K−1), fixed positive local medium-log-ratio cap A, total exit cap Γ, positive acquisition cost and informative binary observation channel, irreducible optimum is ≍min(b/L,b² exp(D)/(1+D)²), uniformly over K≥2; allowing unpriced stationary prepared disconnected modes with total counted K and common f changes the second term to b² exp(D)/(1+D). Converse by stationary mass cuts plus age/KL weighted L²; bounded-bias reciprocal ladder attains order. No uniform dependence on A,Γ; no global cycle-affinity cap. All-f necessary estimates and feasible lower family; unrestricted-affinity FM1(ii) still open. 32 exact reciprocal models and 24 exact ladder cases passed, finite-budget examples not optimality tests. Author proof, independent referee pending.

Review (2 December 2026, [note](../05_Research_Journal/Review%20of%20bounded-bias%20joint%20frontier%202026-12-02.md)): verified by hand, Codex and about 3400 independent adversarial cases; no errors. Added k=1 and kinetic-certificate derivations and corrected a citation. Finite-budget certificate/ladder sandwich within ×4–41 for b=1e-4…1e-12. Uniform-in-s form open.

## Global cycle driving (2 December 2026, later)

[Global cycle affinity and rare-pulse prediction](Global%20cycle%20affinity%20and%20rare-pulse%20prediction.md): author proof, 36 exact small checks; referee pending. With cap B on all simple resolved full joint cycles, u<=exp(B)p by established conformal cycle/force lemma (Liang et al. 2026), giving C<=exp(B)(b/s)^2, sharp quadratic order at fixed B>0 uniformly in memory size. For B,s>=1 and K>=3 fixed positive kinetic cap, both irreducible and prepared classes have matching order min(b/(s+L), b² exp(B)/(s(s+B))), uniform B,s,K; slow reciprocal gate, no local edge cap or mixing-time constraint. [Originality audit](../05_Research_Journal/Scientific%20originality%20audit%202026-12-02.md) restricts novelty to the predictive application and matching construction, not the force lemma.

## Ten-paper literature follow-up (2 December 2026)

[Primary-text review](../05_Research_Journal/Ten-paper%20primary-text%20follow-up%202026-12-02.md) confirms direct historical cut/chain/partition antecedents and identifies Strasberg et al. 2017 Eq 107 as direct arrival-KL antecedent. [Conditioned collision extension](../03_Theory/Conditioned%20collision%20thermodynamics%20and%20convex%20posterior%20flow.md) derives a conditioned classical free-energy accounting identity extending sharp pulse coefficient upper/lower results to an ideal externally clocked unit model; physical clock/control/preparation caveats and independent referee pending. Also derives finite-f sensor-aware convex task bound. 48 exact convex-score and 24 collision-model checks (logs numerical) passed locally. No claim of new generic entropy law or closure of actual hardware implementation. Prioritize external review and manuscript consolidation; full originality still open.

## Publication consolidation (3 December 2026)

[Held-sensor manuscript](../06_Manuscripts/Rare-observation%20prediction%20without%20rate%20caps.md) consolidates RO1–RO4 and supplies a direct three-state lower-order limit for the existing rare-state topology. [Pulse manuscript](../06_Manuscripts/Exact%20thermodynamic%20memory%20and%20kinetic%20limits.md) consolidates the sharp coefficient, FM1(i) and kinetic region with the prior-art and asymptotic restrictions. Neither is externally refereed or originality-cleared. No new numbered result. [Publication claim register](../05_Research_Journal/Publication%20consolidation%202026-12-03.md).

### Finite-power continuation (12 December 2026)

FM1(ii) remains open in general (global finite-budget and second-order optimum). An explicit finite-budget separation has now been proved using two-state stationary balance plus existing source-conditioned arrival KL: at normalized P/(rθ)=10^(-4), E_s/θ=20, perfect Poisson marks, memory-only squared posterior, every at-most-two-state device has C<5×10^(-7); a four-state witness gives C>5.1×10^(-7), an eight-state witness C>5.4×10^(-7), and an eight-state witness with total memory exit ceiling 4r gives C>5.3×10^(-7). Exact rational cell cover and sign-aware logarithmic power certificate. No minimum-order, global optimum, mutual-information separation or lifecycle claim; no new numbered theorem, pending human and originality review. [Proof, experimental results and literature](../05_Research_Journal/Finite%20power%20sweep%20and%20certified%20memory%20separation%202026-12-12.md); [exact certificate](../04_Experiments/check_finite_power_separation.py). The transient diagnostics distinguish ensemble relaxation from first-record latency, and do not assert stationary cost holds over every transient window.

### Three-state continuation (12 December 2026)

The preceding finite-power separation now holds already with three memory labels and for both squared posterior and zero-horizon predictive mutual information individually. At the same B=10^(-4), E_s/θ=20 and perfect pulse access, the refined entropy-production converse and exact rational cover give C≤4.8×10^(-7), I(Y;M)≤2.53×10^(-7) for all at-most-two-state devices. A three-label reciprocal reset witness exceeds both; a symmetric state-dependent kernel witness gives C>5.35×10^(-7), I>2.83×10^(-7), with both witnesses' total effective memory exit rates below 2r. Thus three is the minimum separating order at that budget in the declared effective model. No general finite-budget optimum, positive-horizon MI separation or physical apparatus guarantee. The stronger symmetric near-swap kernel has negative determinant and cannot be an exact CTMC propagator on the same labels; effective exit ceilings and medium heat do not price the physical pulse implementation. [Proof and literature comparison](../05_Research_Journal/Three%20state%20finite%20power%20separation%202026-12-12.md), [exact certificate](../04_Experiments/check_three_state_finite_power.py). Prior FM1(ii) broad open status retained.

### Charged-collision continuation and manuscript consolidation (12 December 2026)

The asymptotic sharp response, FM1 and kinetic results have a shared statistical proof and shared arrival-KL inequality under two distinct resource boundaries: resolved reciprocal jumps R and ideal charged collisions C (conditional independent incoming units, bijective interaction, no correlation recovery). The stronger finite-budget reversed-flow bound of R does NOT transfer unchanged to C. Using instead source loss plus conditional arrival KL, the new exact 16,000-cell C certificate gives C_square≤5.0822×10^(-7), I(Y;M)≤2.67271×10^(-7) for every two-label persistent memory at B=10^(-4), E_s/θ=20. A thermal three-label memory with energy-conserving full swaps and charged incoming preparation θD(k_o||μ), outgoing units discarded, gives C_square>5.3625×10^(-7), I>2.84271×10^(-7), with P<B and total effective exit ceiling <2r. A second witness with alignment .99 and additional .7θ per attempt also exceeds both universal bounds. This establishes minimum separating persistent order three in C at this budget, even against optimistic marginal-credit upper class, not total hardware minimum or finite-duration pulse implementation. The ideal three-label unit supply, timing/control and preparation apparatus are outside K. Exact finite-budget optimum, joint kinetic/memory/affinity optimum, finite-duration/lifecycle accounting and independent priority review remain open. [Audit and proof](../05_Research_Journal/Pulse%20manuscript%20consolidation%20and%20collision%20certificate%202026-12-12.md), [exact certificate](../04_Experiments/check_collision_finite_power.py), [revised manuscript](../06_Manuscripts/Exact%20thermodynamic%20memory%20and%20kinetic%20limits.md). Prior two certificates and all 84 sweep rows reproduced; see audit for exact hashes, variants and unrerun scripts. No new numbered theorem.

### Manuscript consolidation: all finite prediction horizons (12 December 2026)

The previous zero-horizon mutual-information certificates now extend to every finite horizon τ≥0, with the SAME fixed three-label reset witnesses. For the fair binary source put y=exp(−2rτ), A_j=E[m^(2j)]/[2j(2j−1)]. For any two-label memory G_τ/y≤(1−y)U_C/2+y U_G by the nonnegative series, where U_C,U_G are the exact square and zero-horizon bounds. Each three-label reset witness gives G_τ/y≥A_1+y A_2; both endpoint gaps are strictly positive by exact rational arithmetic. This holds under R and C separately, including the C witness with alignment .99 and .7θ extra attempt cost. The absolute gap is at least a positive constant times exp(−2rτ), not positive at τ=∞. The R reset alone suffices; negative-determinant near-swap not needed. Same normalized B=10^(-4), E_s/θ=20 and effective witness exit ceiling <2r, converse no uniform ceiling. The count is persistent memory labels, not complete physical apparatus. No exact finite-duration/lifecycle or joint optimum claim. [Technical supplement](../06_Manuscripts/Technical%20supplement%20-%20rare-pulse%20frontiers.md), [all-horizon certificate](../04_Experiments/check_prediction_horizons.py), [review manuscript](../06_Manuscripts/Exact%20thermodynamic%20memory%20and%20kinetic%20limits.md). Previous statements restricting the information result to zero horizon are historical, now superseded at this budget. The general FM1(ii) finite-power optimum remains open.

### Reduced finite-budget converse (12 December 2026, referee preparation)

For normalized budget b>0, acquisition price s>0, x_max=b/s, two-label rare mass p≤1/2, bias z∈(0,1) and signed mass w=pz, the existing cp≤1/2 constraint implies x=f/r≥2w/(1−z). Combining with the two model-specific entropy bounds yields b≥w[2s+(1−z)atanh(z)+l_I(t_0(z))]/(1−z), t_0(z)=2z/[x_max(1−z²)], l_R(t)=(1−1/t)ln t and l_C(t)=ln t−1+1/t for t≥1, zero otherwise. Both monotone. Use p≤min(1/2,x_max(1−z)/(2z)) and w≤x_max/[2(1+x_max)] to obtain the reduced one-dimensional square-score bound. A 100-interval rational cover per model at b=10^(-4),s=20 improves universal upper bounds to C_2≤4.74251e-7, G_0≤2.49336e-7 for R and C_2≤4.83425e-7, G_0≤2.54146e-7 for C (outward rounding). All three existing reset witnesses and uniform finite-horizon inequalities pass with larger margins, by independently implemented standard-library rational full-generator elimination. [Reduced certificate](../04_Experiments/check_reduced_certificate.py), [technical supplement G](../06_Manuscripts/Technical%20supplement%20-%20rare-pulse%20frontiers.md). This simplifies and strengthens the same theorem, not a new exact global optimum. Earlier two-dimensional covers remain regression checks. Model and implementation restrictions unchanged; qualified independent review and novelty assessment still pending.
