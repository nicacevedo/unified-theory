# Passive versus driven devices: specification, exact results and a numerical correction

**Question.** Does allowing nonequilibrium driving (fuel) strictly enlarge what a finite device can compute about a temporal signal, under matched constraints on state count n, work b and activity A? Earlier searches suggested "fuel substitutes for state count" in two tasks ([change detection D5](Theorem%20register.md#temporal-change-detection-target-y--x_tx_th-capacity-d_h), [retention R6](Theorem%20register.md#retention-past-targets)). An external review (29 November 2026) recommended turning this into a certified separation, or explaining why it fails.

**Why it matters.** "Which mechanism is preferable, under which constraints, for which task, and why" is the central question of the project. A rigorous separation would be an instance of resource-dependent architectural optimality. A rigorous negative result would remove a mechanism from that list.

**Status (29 November 2026, late).** Main outcome: the earlier numerical driven advantage is withdrawn (§5); four exact results are added (§§2–4, 6). Every result below carries its own label (proved, audited, certified or numerical). Authors: Claude orchestrated and wrote this note. Codex derived the forest lemma, the modulation bound and the explicit driven example, and audited the whole-window bound. A Claude agent built the certified evaluator, and another did the literature reading.

## 1. Specification

The model, units and accounting are the frozen specification of the [tracking-bound note](Thermodynamic%20tracking%20bound.md#model-class), with r = θ = 1 unless stated otherwise.
- **Passive class P.** Extra work w ≡ 0. For each fixed input x the device generator is reversible with respect to exp(−E(·,x)). Work enters only at input flips, as E(z,−x) − E(z,x).
- **Driven class D.** Any rates with reciprocal support. Work may also enter through declared extra channels (fuel).
- **Resources.** b is the total stationary entropy production per correlation time, which equals the total work rate. A is the mean total device jump rate. n is the number of device states. As noted in the [review](../05_Research_Journal/Research%20priorities.md), state count is a measure of model complexity, not physical size.
- **Frontiers.** For a task τ (here change detection, capacity D_h, or retention, ratio R or capacity C_h), let C*_X(τ; b, A, n) = sup over the class X ∈ {P, D}. Since P ⊂ D, C*_P ≤ C*_D.
- **Certified separation format.** Find numbers with C*_P ≤ U_P < L_D ≤ C*_D. Here L_D is a rigorously evaluated driven device and U_P is a proved passive upper bound. Optimizer values are lower bounds for their class, never upper bounds.
- **Hierarchy of targets.**
  1. A driven device beats a specified passive family.
  2. It beats every passive device with at most n states.
  3. It beats every passive device under matched b and A, of any size.
  4. A characterization of when driving helps, across tasks.

## 2. Forest lemma: driving matters only through fixed-input cycles (proved, Codex; checked by Claude)

**Lemma.** Suppose that for each fixed x the undirected support graph of the device rates is a forest. The forests may differ between the two x values. Then the same rate tensor has a passive realization with the same joint generator, stationary law, path law, b and A. More generally, a fixed-x generator is passive-realizable exactly when every cycle of its support has zero log rate-ratio sum (Kolmogorov's criterion).

*Proof.* On each tree, fix a root energy and set E(j,x) − E(i,x) = −log[k_x(i→j)/k_x(j→i)] along the unique paths, with w ≡ 0. Local detailed balance then holds edge by edge. The generator is unchanged, and b is a function of the generator and its stationary law alone: in the code it is Σ p·k·log(k/k_rev). ∎

**Consequences.**
- *Where the classes coincide.* They coincide for two-state devices and for every chain or tree topology. Any capability difference must come from cycles at a single fixed x.
- *Two kinds of driving.* The cycle created by flipping X and moving Z (the joint nonequilibrium that passive devices already use) is not fixed-x driving.
- *Qualification.* The passive realization may need a strongly x-dependent energy landscape. The lemma therefore says nothing about design spaces that also restrict the landscape (§4).

## 3. A whole-window information bound for every device (proved; audited by Codex)

**Theorem.** For every device in the frozen class (passive or driven, any finite size, any stationary law) and every h ≥ 0,

    I(X_{[t−h,t]}; Z_t) ≤ (1 + rh)·b   (nats).

So I(G; Z_t) ≤ (1 + rh)·b for every statistic G of the input path on the window. For a ±1-valued G, Var(E[G|Z_t]) ≤ 2(1 + rh)·b. In particular, the retention capacity satisfies C_h ≤ 2(1 + rh)·b.

*Proof.* Use the chain rule, I(path; Z_t) = I(X_t; Z_t) + I(path; Z_t | X_t).
1. *Present value.* X_t is uniform, so I(X_t; Z_t) = E[f(m)] with f(m) = ½[(1+m)ln(1+m) + (1−m)ln(1−m)] and m = E[X_t|Z_t]. Since m·atanh m − f(m) = −½ln(1−m²) ≥ 0, we get I(X_t; Z_t) ≤ E[m atanh m] = l_Z/r. The first two steps of [T1](Thermodynamic%20tracking%20bound.md#theorem-current-target) (energy balance and the subsystem second law) hold with extra work as well, giving l_Z/r ≤ b.
2. *History beyond the present.* Let P be the stationary window path law and P^R its time reversal; D(P‖P^R) = hσ = rhb. Project both to (input path, Z_t). Under the reversed law, Z_t is the initial device state of a forward path, and the future input is autonomous given its initial value. With input reversibility and stationarity, the projected reversed law is P(path)·P(Z_t | X_t). Data processing then gives I(path; Z_t | X_t) ≤ rhb. This is the continuous-time stationary form of [Bo, Del Giudice and Celani (2015)](../01_Literature/Bo%20et%20al%202015.md), Eq. 6, with a direct proof supplied by the Codex audit. ∎

**Remarks.**
- *Known ingredients.* Both steps are known (the learning-rate bound and Bo et al. Eq. 6); the combination is elementary. No novelty is claimed.
- *What it gives.* It is a single bound for every target in the project: tracking, retention, change detection, counting and any nonlinear functional of the window.
- *Flip statistics.* For statistics independent of X_t, step 1 drops out, leaving the h-only bound [D6](Temporal%20change%20detection.md#4a-a-uniform-arrow-of-time-bound-proved-corollary-of-bo-et-al-2015).
- *Sharpness.* The rh term alone is not enough. A passive two-state memory (γ = r, η = ½) has I(X_t; Z_t) ≈ 0.0316 > rhb at rh = 0.01 (Codex). Whether the full-path bound can be improved to I ≤ b is open.
- *Comparison with the open retention conjectures.* The bound is weaker than conjecture A (J_h/4 ≤ G(rh)b) and question B (C_h ≤ F⁻¹(b)), but it is proved for all devices.

## 4. If the input only controls kinetics, information needs fuel (proved, Codex; audited)

**Design-space assumption.** The physical energy landscape E(z,x) and the work channels are prescribed, as in a model in which the input acts on barriers or catalysis. The same constraint is imposed on both classes. A rate tensor alone does not fix the energy/work decomposition, so this is an additional modelling constraint and is not part of the frozen class.

**Proposition.** Let g(z) = E(z,−1) − E(z,+1) and let δ = osc(g/θ) be its range. Every passive device satisfies b ≤ δ/4, and hence, by §3,

    I(X_{[t−h,t]}; Z_t) ≤ (1 + rh)·δ/4.

*Proof.* The signal work rate is (r/2)Σ_z [p(+,z) − p(−,z)]g(z). The coefficients sum to zero and have total absolute value at most 1. Centring g at the midpoint of its range gives the bound. ∎

**Explicit driven witness (Codex; certified).** Three states, flat energies E ≡ 0, and one fuelled edge with w_+(0→1) = log 2. At x = +1 the rates from state 0 are 2 (to 1) and 1 (to 2); every other rate equals 1. This gives b = (5/93)·log 2 = 0.0372660 and A = 66/31.
- *Analytic certificate.* Codex derived a closed form, D_{1/2} = d(½)²(31/9 + 93/35)/(1 − e^{−1}) > 1/4 000 000.
- *Numerical certificate.* The interval evaluator gives D_{1/2} ∈ [9.06752381188559·10⁻⁶, 9.06752381188560·10⁻⁶].
- *Result.* For δ < 10⁻⁷, every passive device, of any size and with any rates, has D_{1/2} < 5·10⁻⁸. So under kinetic-only input coupling, driving strictly enlarges the capability region; this is **level 3 of the hierarchy, under the added constraint.**

**Status and prior art.**
- *The δ = 0 case is known.* A passive device with x-independent energies is a jointly equilibrium bipartite chain with no feedback, so it holds no information ([Bo et al.](../01_Literature/Bo%20et%20al%202015.md), equilibrium corollary). Compare also [Mehta and Schwab (2012)](../01_Literature/Passive%20versus%20driven%20prior%20art.md) on signalling requiring energy consumption.
- *What is added.* The quantitative form for small δ, and the uniform whole-window statement.
- *Limitation.* This is a small separation. It explains nothing about the much larger gaps reported at b = 10 (§5).

## 5. Correction: the numerical "fuel substitutes for state count" gaps (numerical; key values certified)

**Summary.** The driven-over-passive gaps reported for change detection (D5) and for retention (question C, R6) were mostly an artefact of the passive parameterization. Once that is fixed, the best passive device found matches the best driven device found, within optimization noise, in almost every cell. In several cells, passive is ahead.

**Cause.**
- `retention_falsification.Family` writes passive devices through energies capped at |E| ≤ LOGCAP = 10, so the energy span is at most 20 k_BT. The driven families cap each log-rate at 10 instead.
- An event-triggered "staircase" relaxation needs a large total energy drop, and the cap forbids it. That explains a symptom recorded in phase 2, where passive graphs "settle at b ≈ 5–8 even when B = 30": the cap, not the budget, was binding.
- Raising the energy cap to 30 is not a fix. Rates up to e⁶⁰ overflow the matrix exponential, and the optimizer then exploits values like D ≈ 10⁹⁰. That run is discarded.

**Method of the recheck** (scripts in `04_Experiments/`, all on the Engaging cluster).
1. *Families* (`passive_driven_recheck.py`, 864 configurations).
   - Tree supports with free rates: chain and comb. These are passive by §2.
   - Cyclic graphs (ring, ladder, complete) through an overflow-safe passive family, `TreePassive`. Energies come from free log-ratios on a spanning tree, every co-tree edge has exactly zero cycle affinity, and every rate is at most e¹⁰, the same ceiling as the driven families.
   - Driven ring and ladder families, at log-rate caps 10 and 30.
   - Grid: n = 4–12; change detection at h ∈ {0.5, 1}, b ≤ 10 and 30; retention ratio R at rh ∈ {0.5, 1}, b ≥ 3. Three seeds and 900 s per configuration.
2. *Projection* (`passive_projection.py`). Each top driven optimum is projected onto the passive set: energies are fitted to its log rate-ratios by least squares, keeping each edge's geometric-mean rate. Passive optimization then starts from that projection (86 driven optima, n ≥ 6, h ≤ 4).
3. *Forest pruning* (`forest_pruning.py`). Each driven optimum keeps only a maximum-traffic spanning forest at each x. It is then passive whatever its rates, and is evaluated as is and after re-optimization.
4. *Re-polish* (`passive_repolish.py`). Marginal budget violations are removed under a 10⁻⁵-tightened budget.
5. *Certification* (`certify_capacity.py`). Rigorous interval enclosures cover D, R (including a two-sided enclosure of G), b, and exact passivity: zero cycle affinities in rational arithmetic.

**Results.**

*Change detection, certified pairs (h = 0.5, b ≤ 10 unless stated).*

| n | best passive (family) | best driven | difference |
| --- | --- | --- | --- |
| 4 | 0.409570 (chain) | 0.409569 | +0.000001 |
| 6 | 0.505725 (chain) | 0.505743 | −0.00004 |
| 6, h = 1 | 0.400094 (chain) | 0.390143 | **+0.0100** |
| 8 | **0.562341** (pruned forest) | 0.563767 | −0.25% |
| 8, h = 1 | 0.44656 (pruned forest; float) | 0.446559 | 0.0000 |
| 12 | 0.6041 (TreePassive from the projection; float) | 0.604142 | 0.0000 |
| 12, h = 1 | 0.5049 (pruned forest; float) | 0.507494 | −0.5% |

*Change detection, all 86 projected cells.*
- In 66 of 86 cells, projection or pruning plus re-optimization gives a passive device within 1% of the driven optimum. In 20 cells the passive value is higher.
- In almost every cell, the edges that pruning removes carry less than 10⁻⁴ of the driven optimum's traffic. Pruning them without any re-optimization leaves the capacity essentially unchanged.
- *Interpretation.* Most "driven" optima were effectively passive trees, with large but unused cycle affinities.

*Retention ratio R (question C).*
- At (rh, b) = (0.5, 3): certified passive values are R = 0.558478789 (8-state comb) and **0.581239243** (12-state pruned forest, b = 3.0000312). The best driven record is 0.558340.
- At (1, 3): certified passive R = 0.439145 (10-state chain), against the certified 12-state driven record 0.438898. The earlier 0.4455 was a 16-state ring at b ≈ 2.9996, just under the floor. **Addendum (14/16-state rerun under the exact floor b ≥ 3, 104 tasks).** At (1, 3) a passive 14-state comb reaches a **certified R = 0.460397386**, above every driven run (best 0.4394 at n = 16) and above the earlier 0.4455 that was slightly under the floor. At (0.5, 3) the best driven value at n = 14–16 is 0.5711, below the certified passive 0.581239.

**Residual gaps.**
- *The largest one.* The largest initial gap was change detection at n = 8, h = 0.5, b ≤ 10: driven 0.563767, against 0.5405 for the best feasible passive device from the first passes.
- *How it was reduced.* Pruning the driven ring to a forest and re-optimizing under a budget continuation gives a **certified passive D = 0.562341328 at b = 9.9999985**. The gap is now 0.25%. Before re-optimization, removing the ring's lowest-traffic edge (traffic share 1.2·10⁻⁸) lowers D to 0.49, so that rarely used cycle edge matters to that particular optimum. A nearby passive device nevertheless nearly matches it.
- *The rest.* A few other cells retain driven leads of 0.5–2.4%, for example 0.5% at n = 12, h = 1. These are attributed to optimization until shown otherwise.

**Phase B: three states, low work and activity caps (630 tasks, then projection, pruning and certification).**
- *Three-state sweep.* The sweep covers b ∈ [0.1, 30] and h ∈ {0.5, 1, 2}. Passive and driven values agree to 3–4 digits everywhere, except that the random-start search left driven ahead at b ≤ 0.3. Pruning those driven optima to a forest and re-optimizing removes the gap.
- *Activity caps.* The caps are A ∈ {1, 10} at b ≤ 10. With A = 10 the classes agree within 0.5%. With A = 1, random-start search left the driven devices ahead by 4–17% at n = 6–8. In every such cell, the pruned driven optimum (dropped traffic ≤ 3·10⁻⁴), after re-optimization and a uniform slowdown of at most 0.1%, is a strictly feasible passive device. It matches or exceeds the driven value.
- *Certified pairs* (passive vs driven): n = 6, h = 0.5, A ≤ 1: 0.377108 vs 0.376880; n = 6, h = 1: 0.343897 vs 0.343550; n = 8, h = 1: 0.341803 vs 0.341780; n = 8, h = 2: 0.248351 vs 0.248300; n = 3, b ≤ 0.1, h = 0.5: 0.0111096 vs 0.0111096.
- *What certification covers.* The interval certificates cover D, b ≤ B and A ≤ 1 for all 11 cells.
- *Conclusion.* "Fuel substitutes for activity" is not supported either. In every cell examined, the driven optimum is effectively a passive forest.

**What this establishes and what it does not.**
- *Established (numerical, with certified passive witnesses).* No numerical evidence remains that driving helps at fixed state count and work for these two tasks. The earlier statements "a driven 12-state timer beats every passive device found" and "driven counters beat passive devices (question C)" are withdrawn. The certified passive values above are rigorous *lower bounds* on the passive frontier.
- *Not established.* Passive sufficiency itself, meaning C*_P = C*_D at fixed (n, b), is open; see §7.

## 6. Tracking the present: fuel never helps at fixed work (proved, Codex; checked by Claude)

- *Driven side.* Every device with b > 0 and C > 0 has C < F⁻¹(b), by [T1](Thermodynamic%20tracking%20bound.md#theorem-current-target), part 1.
- *Passive side.* Passive two-state memories approach F⁻¹(b) at fixed b as their rate grows (T1, part 3).
- *Conclusion.* For every driven device there is a passive device with no more work and strictly higher tracking capacity.
- *Caveats.* The passive device's activity is unbounded, and equality of suprema does not imply attainment. At finite activity the [joint frontier](Tracking%20and%20activity%20frontiers.md) is already attained by passive prepared gated memories, with irreducible approximation under the stated slack conditions. Thus passive sufficiency holds for that binary current-target region.

## 7. What is now known, and the next question

| Statement | Status |
| --- | --- |
| Driving matters only through fixed-input cycles (P1) | proved |
| Every device: I(window; Z_t) ≤ (1 + rh)·b (P2) | proved, audited |
| Input acts only on kinetics: passive devices are nearly blind, while fuelled devices are not (P3) | proved, audited; witness certified |
| Tracking: passive suffices at fixed work (P4) | proved |
| Change detection and retention: passive matches driven at fixed (n, b), and at fixed (n, b, A) for change detection | numerical (key passive values certified); open as a theorem |
| A separation in the frozen class with no added constraint | not found; open |

**Interpretation (hypothesis, not a result).**
- *What the optimal mechanisms do.* For the tasks studied, the optimal mechanisms need timing that is *triggered by input events*: time since the last flip, or the value h ago. A passive staircase (hourglass) implements this, and the input flip pays its work. Fixed-input cycles (free-running clocks) bring nothing that the event-triggered staircase cannot.
- *Where fuel should matter.* Two cases: (i) the input cannot pay, which is kinetic-only coupling (P3, proved); and (ii) the task needs timing that runs without being reset by input events.
- *Supporting observation.* A reversible fixed-input generator has only real, decaying relaxation modes, while a driven ring can oscillate. Codex computed the homogeneous-triangle return probability P₀₀(t) = [1 + 2e^{−3(a+c)t/2}cos(√3(a−c)t/2)]/3, which dips below π₀ only when a ≠ c.

**Recommended next question.** Construct a temporal task inside an extended frozen framework, with an autonomous hidden-state input that has periodic or phase structure and honest accounting of σ_input, for which a fixed-input cycle provably helps. Equivalently, find the task property that makes free-running timing necessary. The obstacle identified by Codex is a quantitative upper bound on the Bayes capacity of every passive generator; oscillation by itself proves nothing. If no such task exists, then "fuel helps only when the input cannot pay" would become a candidate general principle.

## Relationship to prior work

- *Bo et al. (2015).* The [equilibrium corollary](../01_Literature/Bo%20et%20al%202015.md) contains the δ = 0 case of P3, and their Eq. 6 is step 2 of P2.
- *Barato and Seifert (2016).* [Barato and Seifert](../01_Literature/Barato%20and%20Seifert%202016.md) find protocol-driven, detailed-balance clocks *more* precise than fuelled ones when the protocol's cost is not counted. Here the input's flips are free in exactly that sense, which is consistent with passive devices doing well.
- *Raz, Subaşı and Jarzynski (2016).* They show that periodically driven detailed-balance systems can mimic a non-equilibrium steady state's one-time statistics. This is related in spirit to P1 and §5, but it does not preserve posteriors, state count or work.
- *Other related work.* See the [prior-art note](../01_Literature/Passive%20versus%20driven%20prior%20art.md). No published theorem separating passive from fuelled devices at fixed state count was found; this is a limited search.

**Track I audit update:** [Exact input-coupling frontier and quadratic history bound](Track%20I%20frontier%20audit.md). The forest lemma requires resolved channels (an aggregated tree can hide parallel-channel dissipation) and permitted energy reassignment. P3 is strengthened to b≤(δ/4)tanh(δ/4); the existing parity witness separates for δ≤0.009. The constrained current-target passive region is exact, and flat-energy driven realizations recover the unconstrained joint work/activity region. These refinements await a separate referee.
