# Research priorities and status assessment

*28 November 2026. Assessment by Claude, made after reading the vision, synthesis, common framework, shared benchmark and restricted comparison notes at commit `c03ea8e`, plus Codex's later array commits. It compares the repository with the external five-session plan (assessment of revision `6913374`) and records which open questions actually stand in the way of the central goal.*

## 1. Status against the five-session plan

| Work package | Status | Evidence |
| --- | --- | --- |
| 1. Consolidate theory | **Partial** | [Common framework](../02_Concepts/Common%20computational%20framework.md) maps the three layers to notes. The [synthesis](Cross-substrate%20synthesis.md) is still mostly a chronological list of more than 40 conditional findings. |
| 2. Common benchmark | **Done** | Same telegraph input, delayed target, single current observation, and matched exponential mean response for RC and binary memory ([baseline](../03_Theory/Shared%20temporal%20estimation%20baseline.md#common-delayed-binary-input-benchmark)). Also extended to non-Markov inputs. |
| 3. Cross-substrate performance | **Done, in depth** | Exact affine orderings, the q_crit threshold, nonlinear RC bounds, rate optimization, arrays converging to RC, and the long-delay reversal ([restricted comparison](../03_Theory/Restricted%20cross-substrate%20work%20comparison.md)). |
| 4. Comparable resource accounting | **Partial** | Ideal input-work rates are matched, and the four-state entropy balance is closed. Readout, loading and comparator costs are illustrated but not matched across substrates. |
| 5. Abstraction combined with optimization | **Weak** | The TV/achievable-region guarantees cannot be applied: RC and bit output laws are mutually singular. Only an interval-based decision rule for two fixed candidates exists. |

**Main concern.** Most recent effort went into many narrow comparisons within one benchmark: fixed parameters, specific comparators, hysteresis relays, component boxes. Each is careful and well qualified. Collectively they show *that* orderings depend on rate, work, decoder and horizon. Until now they did not show *why*, or give a statement over a whole class of mechanisms. This is the integration risk the external assessment flagged.

## 2. What the tracking bound changes

The [thermodynamic tracking bound](../03_Theory/Thermodynamic%20tracking%20bound.md) is the first result in the repository that ranges over a class of mechanisms rather than two chosen devices. It connects the three layers of the plan:

- **Layer I, physics.** From only two assumptions, bipartite coupling and local detailed balance in one bath, the device's own heat flow bounds its learning rate. For a telegraph signal that learning rate is r·E[m atanh m].
- **Layer II, abstraction.** For current-target MSE under a dissipation budget, the relevant summary of a device is not its output law. It is the law of its posterior confidence |m| together with its entropy production σ_Z. This explains why the existing TV-based guarantees were the wrong tool for cross-substrate comparison: they demand closeness of laws that are mutually singular, while the decision depends on much coarser statistics. The weakest decision-preserving equivalence is task-specific. Here it is equality of (C, Q̇) and, for the decomposition, of (l_Z, Q̇).
- **Layer III, design.** The frontier C ≤ F⁻¹(W/(rθ)) depends only on θ and the signal rate. Substrates differ only in efficiency below it, through two named mechanisms: lag dissipation and confidence dispersion. These two terms account for the RC-versus-memory reversal at γ = r. A linear-response extension (unaudited) gives a retention frontier G(rh) for past targets, reached by a single relaxation mode.

Combined with Codex's long-delay result, this gives the repository's first *explanatory* answer to "which mechanism for which task". Saturating (bit-like) states are favored for tracking the present. Graded (analog) states are favored for long-horizon retention at high work. Both statements are conditional on the stated class.

## 3. Priorities, ranked by how directly they obstruct the central goal

1. **Audit the new results.**
   - Have the linear-response retention proposition checked independently.
   - Prove or refute the all-coupling conjecture C_h ≤ G(rh)·F⁻¹(b) for passive devices.
   - Read [arXiv:2608.23764](https://arxiv.org/abs/2608.23764), Bo et al. (2015) and Lang et al. (2014) in full before making any novelty statement.
2. **Speed-limited frontier.** The class frontier is only approached as the response rate goes to infinity. Real devices have finite rates.
   - Define a substrate-neutral rate resource, for example mean total device jump activity or the relaxation spectral gap.
   - Derive the frontier C*(b, activity). This replaces the many fixed-γ orderings with one surface.
   - Codex's switching-budget results are special cases to check against.
3. **Driven versus passive devices.** Can a fuel-driven device (w ≠ 0), whose response kernel can be oscillatory or delayed, beat G(rh) per unit of *total* work for retention? The answer decides whether active substrates, such as biochemical or CMOS-like ones, have a principled advantage for memory tasks.
4. **Signal generality.** Extend to asymmetric telegraph, multi-level and Gaussian (OU) signals. Determine the replacement for F, and whether the saturating-state optimum survives. Compare with Lahiri, Sohl-Dickstein and Ganguli's linear-response precision bound.
5. **Readout and implementation costs.** Add a declared readout and erasure cost to the frontier, so the efficiency figure includes observation. Continue only when it alters a frontier-level conclusion. Avoid further fixed-part datasheet case studies.
6. **Consolidation.** Rewrite the [synthesis](Cross-substrate%20synthesis.md) as a short ledger organized by class-level results, with the existing chronological record kept below.

**Deprioritize.** Additional fixed-parameter orderings within the RC and memory benchmark. Further general TV or sequential abstraction theorems. Additional physical substrates, until items 2 and 3 are resolved.

## 3a. Progress update (same day)

- **Priority 1.**
  - The linear-response retention proposition received an independent read-only audit by Codex. The leading-order coefficients and the single-mode argument were confirmed; the remainders were weakened to o(ε²).
  - The strong conjecture C_h ≤ G(rh)·F⁻¹(b) is **refuted** at high work. Clipping the noise-free filter's affine estimate beats G; numerically the γ = r = h = 1 Bayes capacity is ≥ 0.624 > G(1) = 0.6214.
  - The weak conjecture C_h ≤ F⁻¹(b) remains open, and no counterexample was found.
- **Priority 2, first step.**
  - A thermodynamics-free activity bound rC ≤ ΣJ|Δm| ≤ 2A holds for every jump device driven by the telegraph signal.
  - Under joint dissipation and activity budgets, the binary memory is **not** optimal: three-state passive devices beat it by up to 6.9× at low activity. The speed-limited frontier needs a new extremal family; a candidate is devices with a quiet, low-activity state.
  - Diffusive devices escape the activity bound entirely. That is a concrete, substrate-type distinction worth formalizing.
- **Priority 2, second step.** The [activity-limited tracking note](../03_Theory/Activity-limited%20tracking.md) proves C_memory < (2A/r)² and shows that an idealized quiet-state sentinel attains C = A/r. A passive three-state chain reaches about 0.92·A/r, but its work cost grows like log(r/A). Dissipation and activity are thus optimized by different architectures. The joint frontier C*(b, A) is the next concrete target.
- **Codex progress, same evening.** Codex derived the exact joint work–activity frontier: a gated direct memory attains it, and the activity-only ceiling is min(1, 2A/r). It also extended the frontier to classification, general Markov signals, convex finite-action design and rate caps. Priority 2 is therefore resolved for one-time current-target tasks. The [activity note](../03_Theory/Activity-limited%20tracking.md) now marks the sentinel as suboptimal.
- **Priorities 1 and 3, evening.**
  - *Weak-coupling driven devices.* Driven devices with an equilibrium base cannot beat G(rh) per unit total work at weak coupling, by Thomson's principle. With a nonequilibrium base, the ratio vanishes at weak coupling.
  - *Jeffreys retention conjecture.* The all-coupling candidate J_h/4 ≤ G(rh)·b, which implies the weak conjecture, survived adversarial searches over passive, driven, cascade and array devices. It is proved in four special cases. A read-only Codex proof attempt failed but supplied the slope identity m_h′(0) = r·m₀ and the b = 0 case.
- **Why retention is now the central open problem of the thermodynamic module** (not of the whole project). For one-time current-target decisions, Codex's results show that any device reduces to prepared passive branches at no resource loss. Substrate then matters only through temporal tasks and implementation constraints. *(Qualified 28 November late, after an external review: this holds only within the studied class. The class is one-time decisions about the current state of an autonomous finite-state Markov signal, with modeled work and resolved activity as the only resources and with free branch preparation and readout. It does not show that substrates are interchangeable for multidimensional, nonlinear, combinatorial or parallel computations. Nor does it make implementation costs secondary, since they are a primary object of the theory.)* The retention frontier, and whether large devices or driven delay lines can exploit high work, is where a substrate-level distinction can still appear.
- **Attribution note.** The tracking-bound note, its script and this file were first committed inside Codex's commit `8689dba` ("Connect array limit to work-budget events"). Concurrent staging in the shared index swept them in. The content is Claude's; the history was not rewritten.

## 4. Decision rule

Keep the plan's rule: pursue a question only if resolving it improves the ability to decide which physical system is preferable for a task under constraints. A strong additional filter is whether the result holds over a *class* of mechanisms. A comparison of two fixed designs should now be justified as a test of a class-level statement.

## 5. Plan after the external review of revision 79d2838 (28 November, late)

The review's main points were accepted, with two qualifications.
- Its new prediction identity, C_future(u) = e^{−2ru}C, was already a corollary in the repository.
- Several of its audit concerns (prepared mixtures, irreducible approximation, mixing time) were already treated in the notes, but not stated prominently.

**Two tracks.**
- *Track I, fundamental bounds.* Tracking, activity and retention results are kept in separate modules, with a [theorem register](../03_Theory/Theorem%20register.md).
- *Track II, unified theory.* General principles and new task families, recorded in the [theoretical synthesis](Theoretical%20synthesis.md).

The retention conjecture is a focused Track I problem, not the centre of the project. Proof attempts are time-boxed and must name a specific intermediate result.

**Roles.**
- No agent certifies its own results.
- Claude-authored results are audited by Codex; Codex-authored results by an independent Claude referee.
- Literature and falsification run as separate agents that own their own files (`01_Literature/`, `04_Experiments/retention_falsification.py`).

**Milestone checklist (review §13).**
- [x] Freeze the model and notation: a frozen specification in the hub and in the conjecture module.
- [x] Separate established results from conjectures: modules plus the register.
- [x] Independently verify the exact tracking and activity frontiers. No errors were found; eight wording fixes were applied.
- [x] Audit the weak-coupling passive-replacement argument. An error in the dissipation step was found and corrected; the conclusion holds; uniformity is open.
- [x] Review Mancini et al. and Chen & Limmer in depth: Mancini (arXiv v1) read in full and Chen–Limmer read with its supplement. Mancini already contains the single-bit retention ratio with a delay-tuned rate, so credit was added. Still unread: the Mancini journal version, and the Szymańska-Rożek et al. Entropy 2019 follow-up (access was blocked).
- [x] Separate the universal bound, sharpness and passive optimality: questions A, B and C.
- [ ] Targeted counterexample searches (falsification agent running).
- [x] Extract implications for the unified theory: the synthesis note, plus the new multi-horizon module.

## 6. Status when paused (29 November 2026, at the user's request)

All work is committed. Background agents were stopped.

**Done since the external review:**
- Module split and theorem register.
- Independent audit of the joint work–activity frontier: no errors, eight wording fixes.
- Codex audit and correction of the driven weak-coupling proof.
- Questions A, B and C separated.
- Multi-horizon capability module, audited by Codex.
- Theoretical synthesis note.
- Seven literature notes; Mancini et al. (2015) credited for the single-bit retention ratio.
- Conjecture A proved for every two-state device with equal relaxation rates.

**Interrupted: targeted falsification of conjecture A.**
- The agent was stopped before writing `04_Experiments/retention_falsification.py` or verifying candidates at high precision. Its partial results are only in session scratch files, which may not persist.
- 166 recorded optimizations covered complete graphs with 4–8 states, rings with 3–8 states and driven clock-type designs, all passive and driven, mostly at rh = 0.5 and b ≥ 0.3.
- None exceeded the bound. The largest ratio was J_h/(4G(rh)b) ≈ 0.93, for a passive 8-state ring. The largest values found were F(C_h)/b ≈ 0.72 and (J_h/4)/b ≈ 0.73.
- These are unverified floating-point values.
- Untested: directional delay lines, metastable and rare-state designs, singular families, and long delays at higher work.

**Next decisions on resumption:**
1. Rerun the falsification with a reproducible script and high-precision checks of the best candidates.
2. Time-box the unequal-rate two-state case as the next proof target.
3. Extend the multi-horizon question to activity budgets, or return to the cross-substrate implementation comparison (Track II).

## 7. Session of 29 November 2026 (resumed on the MIT Engaging cluster)

The plan in §6 was followed. Roles were kept: Claude orchestrated, ran the cluster search and wrote the notes; Codex derived, audited and refereed; a separate Claude literature agent owned `01_Literature/`.

**Done:**
- *Unequal-rate two-state devices (question A), time-boxed proof target.*
  - Codex reduced the problem to one scalar inequality, and Claude checked the reduction numerically.
  - Claude proved the bound on the label-invariant half (p−½)(e₊−e₋) ≥ 0. Codex audited the proof and the p = ½ gap was fixed.
  - Codex proved a further weak-coupling region, and Claude checked it.
  - The remaining region is open. Its maximizers have strictly unequal rates, so pushing to the equal-rate boundary cannot work. See case 4″ in the [conjecture module](../03_Theory/Nonlinear%20retention%20conjecture.md).
- *Reproducible targeted falsification* ([experiment note](../04_Experiments/Retention%20falsification%20search.md)). The cluster ran 820 configurations, then equal-effort, warm-start, large-device and hard-floor phases. No violation of A was found, and the top ratios were rechecked at 50 digits.
- *Unexpected finding for question C.* At high work (b = 3, rh = 0.5 and 1), driven input-steered ring counters beat every passive device found by about 7–8%. Codex reproduced the driven values independently. The finding holds under an exact work floor, but it is not a proof; the passive supremum over all sizes is unknown.
- *Prior art.* Nine literature notes were added. No published bound equivalent to A was found. The h = 0 and b = 0 cases appear in Das, Iyengar and Rao (2017).

**Not done.**
- *Push.* Commits are local. This machine has no GitHub credentials (an HTTPS remote, and the SSH key is rejected), so the user must push.
- *Track II.* No new work this session.

**Next decisions:**
1. *Question C now looks like the most promising Track I problem.* A finite-coupling passive upper bound below 0.5585 at (rh, b) = (0.5, 3) would turn the numerical driven advantage into a theorem. Reducing the driven counter to a few-parameter family is the complementary step.
2. *The open half of the two-state case of A.* Keep it time-boxed; it is not obviously close to solution.
3. *Track II.* If confirmed, "fuel substitutes for state count in temporal memory" is a clean instance of resource-dependent architecture, and should be connected to the [theoretical synthesis](Theoretical%20synthesis.md).

## 8. Session of 29 November 2026, continued: Track II

The user asked to continue with Track II. The roles were the same as in §7: Claude orchestrated, ran the cluster and checked Codex's proofs; Codex derived and audited; the literature agent owned `01_Literature/`.

**Chosen question.** Synthesis question 4 asks for a task whose optimal architecture is not a convexification of single mechanisms. The multi-horizon module had already flagged that binary decisions about X_t·X_{t−h} were not covered. Temporal change detection, Y = X_tX_{t−h}, is the simplest nonlinear temporal computation, so it was the test case. Results are in the [change-detection module](../03_Theory/Temporal%20change%20detection.md) and the [experiment note](../04_Experiments/Change%20detection%20search.md); register entries are D1–D6.

**Done.**
- *Proved and audited.*
  - The symmetric direct bit has zero change-detection capacity at every work; there is an exact two-state formula.
  - Weak coupling gives D = O(ε⁴), so capacity per unit work vanishes in the linear-response regime.
  - The two-bit comparator has an exact formula at all couplings.
  - The fixed-generator sparse-excursion formula holds.
- *Uniform arrow-of-time bound (Codex proof, checked by Claude).* I(Y; Z_t) ≤ h·σ for every finite device, so κ* = sup D/b is finite. Claude generalized it to all statistics of the flip times in the window; the Codex audit found it correct with fixes, which are applied. Targeted prior-art reading found no equivalent, including the full text of Ohga, Ito and Kolchinsky (2023).
- *Cluster search.* 1114 configurations in phase 1; 44 records were reproduced by Codex at 40 digits.
  - Low-work slope: about 0.127–0.128 for h ≤ 1.
  - Strongly coupled sparse-excursion devices and persistence detectors beat weakly coupled designs about 100× at b = 0.01.
  - Graded fast+slow comparators win at high work.
  - Two timescales beat one graded timescale by 1.3–1.6×.

- *Joint work–activity budgets (phase 3, 405 runs).* Low work is activity-cheap. At high work the activity budget reorders the architectures: graded arrays win without a cap, and compact 8-state graphs win under A ≤ 100, with driven ones slightly ahead.

- *Larger devices (phase 2, 202 runs, audited).* κ saturates at about 0.129 (h ≤ 1) with 7–12 states. At high work a driven 12-state ladder acting as a fuelled timer beats every passive device found at h ≤ 1, including 289-state arrays that use about 700× more activity. This is the same "fuel substitutes for state count" pattern as question C, now seen in two tasks.

**Answer to synthesis question 4 (for this task).** Convexification survives as a structural principle: the frontier near zero work is linear, through time-sharing. But its generators are strongly coupled nonlinear devices, not single relaxation modes, so the linear-response operator theory cannot produce them.

**Dead end (time-boxed).** Sharpening the arrow-of-time bound. It is loose by 12–130× and grows with h, while the true capacity falls. Tightening it appears to need control of information about past values, which is the open retention problem A from Track I.

**Not done.** The push again failed for lack of GitHub credentials, so all commits are local.

**Next decisions.**
1. *Proof target shared by Tracks I and II.* A finite-coupling passive upper bound, either for change detection at (h, b) = (0.5, 10) below 0.592, or for retention at (0.5, 3) below 0.5585. Either would turn the "fuel substitutes for state count" pattern into a theorem.
2. *Sharpen the arrow-of-time bound.* Combine it with a bound on past information; this depends on problem A.
3. *Next Track II tasks.* Use the flip-statistic generalization of §4a (event counting or rate estimation) to test whether the universal I ≤ hσ structure, and the fuelled-timer advantage, carry over to counting tasks.

## 9. Session of 29 November 2026, late: passive versus driven, after an external review

**Input.** An external assessment recommended three things: (0) reconcile the arrow-of-time bound with Bo, Del Giudice and Celani (2015), and consolidate; (1) turn the numerical driven-over-passive advantage into a certified separation, or explain why it fails; (2) keep the task-mechanism synthesis central.

**Roles.**
- Claude orchestrated the session, ran the Slurm phases and wrote the notes.
- Codex worked on separation theory (two rounds) and refereed the whole-window bound.
- One Claude agent read the literature (Bo et al. in full, clocks, counting).
- Another Claude agent built the interval-arithmetic certifier.

**Done.**
- *Correction (P0).* D6 is a corollary of Bo et al. Eq. 6 plus F ⊥ X_t, and Bo et al.'s route also gives the stronger conditional bound. The novelty text and register entry are corrected, and the literature note now covers the full reading, including the proofs.
- *Exact results* ([passive versus driven](../03_Theory/Passive%20versus%20driven%20separation.md); register P1–P4):
  - forest lemma: driving matters only through fixed-input cycles;
  - whole-window bound I(X_{[t−h,t]}; Z_t) ≤ (1 + rh)·b for every device, audited;
  - kinetic-only input coupling forces fuel: passive b ≤ δ/4, with a certified flat-energy driven witness;
  - tracking: passive devices suffice at fixed work.
- *Main finding: a negative result.* The numerical "fuel substitutes for state count" pattern (D5, R6) was an artefact of the passive parameterization, whose energy span was capped at 20 k_BT. With cap-free passive families, together with projection, forest pruning and re-polishing (about 1900 cluster tasks), passive devices match the driven records.
  - Certified examples: change detection 0.409570 vs 0.409569 (n = 4), 0.505725 vs 0.505743 (n = 6) and 0.562341 vs 0.563767 (n = 8), all at h = 0.5, b ≤ 10.
  - Retention R = 0.581239 (passive) vs 0.558340 (driven) at (0.5, 3).
  - The withdrawn claims are labelled in place in the synthesis, the change-detection and retention notes, and the experiment notes.
- *Certification tool.* `certify_capacity.py` gives rigorous enclosures of b, D, R (including G(h)) and A, and checks exact passivity.

**Dead end and open problem.**
- *Dead end.* A certified passive upper bound at fixed n (Codex): no reduction to few dimensions is justified, and the unbounded-rate boundary prevents a compact search.
- *Open problem.* Passive sufficiency for history tasks (C*_P = C*_D at fixed n and b) is supported numerically but unproved.

**Next decision (needs the user).** No separation exists in the frozen class without added constraints, as far as the evidence goes. Three directions are possible:
- (a) *Extend the input class.* Use a hidden-state input with phase or periodic structure, with honest σ_input accounting, and look for a task where free-running, fuel-driven timing is necessary (Codex's candidate: phase inference between rare reset events).
- (b) *Attempt a proof of passive sufficiency*, for example for the low-work slope κ or for retention.
- (c) *Return to Track II*, using "event-triggered timing is paid by the input; fuel is needed only when the input cannot pay" as the working principle, and test it on counting and timing tasks.

## 10. Track II formal refinement (29 November 2026)

**Current direction supersedes the earlier decision prompts.** The [Track I audit](../03_Theory/Track%20I%20frontier%20audit.md) establishes coupling-dependent frontiers. The [unified formal core](../03_Theory/Unified%20computational%20theory.md) and [multi-input interaction benchmark](../03_Theory/Task%20structure%20and%20physical%20interaction.md) integrate physical task and resource specifications, correct mixture/composition and optimality overstatements, and give a rigorous new task-dependent architectural separation. 162 deterministic checks passed. New results are not independently refereed or established novel. Previous local-push limitations are historical, not current status.

**Next:** (1) independent audit of U1–U4 and I1–I3, focused prior-art review; (2) simultaneous local-value and parity requirements, compare local, joint and hybrid achievable regions; (3) explicit joint-coupling/readout resource with an electrical/chemical/digital comparator and matched access; (4) investigate preparation/reuse and temporal extensions when required by the comparison. Do not assume a preferred fuel or substrate advantage. The unrestricted retention conjecture is not a blocker.

## 11. Simultaneous-task milestone (29 November 2026)

Current work supersedes earlier prompts. [Proof closure](../03_Theory/Posterior%20frontier%20proof%20closure.md) reconstructs remaining K8/I1 and U1 boundaries, independently encloses the inherited kinetic-only witness, and compares relevant primary-text results in Dechant, Boyd et al. and the 2020 cooperative sensing paper. [Simultaneous-task theory](../03_Theory/Simultaneous%20tasks%20and%20architectural%20optimality.md) derives exact J/L/P variational frontiers, a solved local-sufficiency regime, a strict finite integrated-vs-portfolio separation and exact concurrent hybrid evaluation. [Physical and digital comparison](../03_Theory/Physical%20interaction%20and%20digital%20baseline.md) gives a conditional break-even threshold and sample-and-hold digital benchmark. No substrate ranking or novelty claim.

**Highest priorities:** (1) separate referee S1–S5 and boundary proofs; (2) develop sharper global atom lower certificates and concurrent-hybrid/communicating-local constraints, with explicit resource interfaces; (3) specify an actual physical realization (pair/four-variable interactions, barrier control, input back-action, source, measurement and reuse) and compare with the digital baseline using justified costs; (4) targeted further literature and preparation of a self-contained restricted mathematical paper. Broader temporal, adaptive and learning tasks follow once comparable resources are defined. The unrestricted retention conjecture and fuel searches are not the bottleneck. No user decision is required for the mathematical comparison; a real implementation ranking requires physical parameters/constraints not supplied by the current model.

## 12. Hybrid closure and explicit interaction accounting (29 November 2026)

The [local review at 71b2261](Review%20of%20multitask%20architecture%202026-11-29.md) is on GitHub. Its concrete open H comparison is now resolved for the stated direct-bit family including mixtures: [S6–S7](../03_Theory/Certified%20concurrent%20hybrid%20separation.md) prove a uniform w>=0.86 against the joint feasible witness 0.829724 at equal quarter-capacity demands, regardless of activity. A finite H mixture w<0.922 and alpha<20 is certified. No need to continue the six-parameter global optimum search merely to sharpen this gap. The [self-contained manuscript](../06_Manuscripts/Task-dependent%20resource%20frontiers.md) consolidates K8/S1–S3 and proves S8a/b (general posterior moments and finite-activity graph effect). [Explicit interaction and source accounting](../03_Theory/Explicit%20interaction%20and%20source%20accounting.md) specifies chemical source compensation, a thermal shared refresh register and finite readout; instantaneous mismatch exchange reproduces S3. No actual electrical/chemical device calibration or complete comparative costs yet.

**Next priorities, in order:** (1) independent mathematical referee for the manuscript and exact polynomial certificate; reproduce all certificate checks from pinned revision and check prior art on multi-input stochastic estimation and thermodynamics of modularity; (2) explicitly define a finite-rate/noisy/costed communication interface (no access to true remote mismatch for free); investigate trade-offs of communication versus joint coupling, including alternative physical energy landscapes; (3) compare physically specified source, sensing, readout, preparation/reuse and clock costs under the same task and decoder boundary, selecting a concrete component technology or a justified parametric physical mechanism rather than arbitrary overhead. The ideal separation is complete for its specified H/P/shared-refresh models. Remaining physical ranking is underdetermined by the supplied model; it requires specified components/interfaces and resource parameters, not simply more numerical searches. Do not claim independent audit of author proof closure or established novelty. Further generalization beyond stationary tasks should be driven by this theory's central relation between task, physical interaction and resource constraints.


## Review of 5e3e44e (29 November 2026)

[Review](Review%20of%20hybrid%20certificate%20and%20physical%20models%202026-11-29.md): S6–S10 correct; H bound sharpened to 0.8762675 (= P to within 1.1e-4), H bracket at alpha<=20 now [0.8762675, 0.907), J margin 0.0465. **Next question:** minimum physical cost of the parity–parity coupling (or a finite-rate, noisy mismatch-flag channel) that lets a composite of local bits represent the a=b=c=1/2 posterior, compared with the 0.0465 margin, under one readout model fixed in advance with the visible-label/idle convention stated. Stop refining the H constant.

## 13. Physical realizability and common readout milestone (29 November 2026)

Latest author refinement based on b5ba058: correct exact H/P equality and four-body energetic necessity overstatements; S11–S12 give fixed-generator energy freedom and a finite leakage separation with additive energies; S13 gives a costed finite flag model; S14–S15 give a common four-state readout and rigorous J0/P0 ranking change. See [energy/kinetics](../03_Theory/Energetic%20and%20kinetic%20realizability.md), [matched readout](../03_Theory/Matched%20readout%20and%20architectural%20reversal.md), [certificate script](../04_Experiments/certify_interfaces.py) and consolidated [pre-submission manuscript](../06_Manuscripts/Task-dependent%20resource%20frontiers.md). Exact new checks passed. S15 compares a specific symmetric hard-gated family, not all integrated systems. The remote review commit b5ba058 is already on GitHub.

**Highest-value remaining work:** (1) independent referee and reproducibility audit of S11–S15 and unresolved S1/S2/U1 boundaries, including the 691-box certificate, graph-component equivalence, inverse-design boundary cases and flag accounting; (2) focused full-text novelty review of stationary posterior-resource transport, kinetically facilitated sensing, cooperative sensing/readout and distributed information processing; (3) derive sufficient dynamical statistics for a specified physical observation/communication interface (the current posterior alone does not determine H); optimize richer interacting or physically constrained architectures under that interface only if it produces explanatory results; (4) select technology-grounded admissible rate/barrier/energy, propagation, gross work recovery, preparation/reuse and decoding models for actual cross-substrate comparison. Do not invent implementation costs or claim a preferred mechanism. The latest manuscript draft has enough restricted results for focused referee review, but is not ready for a novelty claim or submission. Further autonomous author proof-writing cannot substitute for independent review. The technology choice is not logically necessary for the restricted theorems, but is necessary for a physical hardware ranking. Do not refine the direct-observation H constant or restart unrestricted fuel searches.

## 14. Review-ready restricted theory and dynamical composition (30 November 2026 UTC)

Author revision of 0c82052: reconstructed the S11–S15 proofs/checks including exact 691-box readout lower certificate, finite rational witnesses and flag balance; no scoped contradiction. New [S16–S19](../03_Theory/Dynamical%20interfaces%20for%20physical%20composition.md) establish exact serial refresh closure, operational necessity, finite rational identification, error bounds and limits of two-time abstraction. The new verification script passed 24 exact resolvent comparisons, work coefficient/activity checks and explicit reciprocal counterexamples. [Revision audit and manuscript readiness](Revision%20audit%20and%20manuscript%20readiness%202026-11-30.md) distinguishes author verification from independent review. Lean unavailable, no formal proof claim. [Manuscript](../06_Manuscripts/Task-dependent%20resource%20frontiers.md) §8 integrates the new theory.

**Next gate:** (1) independent review of the current pinned manuscript and certificates, including the unresolved foundational boundaries and new S16–S19; (2) primary-literature novelty review focused on exact stationary posterior-resource realization and physical-interface composition; (3) investigate achievable joint (U,T,W,A) frontiers only with a justified physical model or tractable class (not arbitrary independent moments); (4) for general communication, feedback, temporal tasks and branching use richer causal descriptors, or derive a new interface-specific theorem; (5) choose actual technology-grounded constraints before hardware ranking. The restricted paper now has a coherent scientific contribution to evaluate; do not expand it merely by accumulating more specialized numerical comparisons. Independent referee and physical realization constraints are substantive gates, not administrative delays.

**Final extension S20:** [posterior-constrained temporal transport](../03_Theory/Posterior-constrained%20temporal%20transport%20bounds.md) supplies a rigorous outer relaxation of the joint realization problem. The next theorem must constrain or realize those couplings across time, not assume arbitrary transport feasibility suffices. The paper is ready for targeted independent mathematical review of its restricted contribution.

## 15. Final author-side review freeze (30 November 2026 UTC)

S21–S22 establish a dynamical flow constraint with exact fully observed realization and a minimal exact co-design optimum. [Joint design](../03_Theory/Joint%20posterior-dynamical%20design.md); [referee handoff](../06_Manuscripts/Referee%20handoff.md). Reconstructed S16–S20 scripts match their Git blob hashes and pass; 60 exact new rational examples and tagged-flow/derivative/log assertions pass. The manuscript now has the complete restricted theory chain from posterior realization through physical interface composition and joint optimization. Independent review and full primary-literature novelty comparison are the immediate gate. The next mathematical challenge is the joint hidden-state realizability class with explicit constraints; the next physical challenge is matched technology-grounded source/interaction/measurement models. Do not add additional narrow comparisons before independent review unless needed to repair a specific defect.


## Review of S11–S22 (30 November 2026)

[Review](Review%20of%20S11-S22%202026-11-30.md): the mathematics is correct; three interpretive corrections (S22′ dominance, S15 scope, S21 novelty); one retraction in the earlier review (R3). Highest-value open comparison: does any unrestricted J design (soft-gate, asymmetric, mixed) beat all P/H under the common S15 readout?

## Literature-led continuation

[Research map](Literature-led%20research%20map.md) identifies explicitly published open directions and already established antecedents. S23–S26 provide a parallel/finite-DAG interface theorem, exact hierarchy and full variable-rate binary solution; close hidden-state K8 and repeated-rate gaps. The highest-value remaining mathematics is quantitative approximate interface complexity at fixed tolerance, hidden size/rates and physical costs; exact hierarchy alone does not imply practical advantage. Referee and novelty review proceed in parallel; do not force a J-vs-P/H winner.

## Goal setting and S27 (30 November 2026, second agent)

[Project goal and targets](../00_Research_Vision/Project%20goal%20and%20targets.md) proposes:
- one goal: ε-sufficient abstraction versus the resources needed to exploit what it discards;
- two papers;
- targets T1–T5.

S27 answers the fixed-tolerance question for noisy reader banks: the abstraction order needed depends on coupling and ε, not on the number of readers. See the [review](Review%20of%20S23-S26%20and%20goal%20setting%202026-11-30.md).

## Historical review and state-complexity gate

[Historical foundations and prior-art audit](../05_Research_Journal/Historical%20foundations%20and%20prior-art%20audit.md) maps pre-2020 literature and corrects priority: use existing decision theory, positive realization, lumpability, dissipative interconnection, retroactivity and noise stability. The constructive reduction and two classical bridges give scoped progress on physical sufficiency, necessary state complexity, and loading. Highest-value next step is quantitative state complexity at fixed bandwidth/latency and informative task accuracy, followed by admissible loaded-interface design and explicit physical technologies. Do not claim novelty for Loewner rank, stationary aggregation or insulation. Keep the two manuscripts focused; independently check the new proofs first.

**Fixed-bandwidth follow-through:** the classical realization note C closes the narrow reversible fair-binary fixed-bandwidth problem with matching logarithmic order. Next priority is informative task-accuracy necessity and admissible physical implementation, together with independent proof review and Stieltjes approximation/passive synthesis novelty comparison.

## Rare-observation review and readout-interface threshold (30 November 2026, second agent)

Two independent agent referees found no error in the cap-free answers to both S11 questions of Dobrynin–Stroujkova (register RO1–RO3; see the [review](Review%20of%20rare-observation%20extensions%20and%20recent%20commits%202026-11-30.md)). New result: the two-/three-state threshold is a **memory-only readout** effect. With joint sensor–memory readout, two memory states attain the logarithmic order and one state gives Θ(P²) (RO4). Necessary complexity is therefore set by task, access protocol **and** readout interface. Next steps, in order: (1) fix an accounting convention for pulse/timestamp access (decision needed) and test whether the logarithm survives; (2) integrate RO4 into Papers I/II as the central worked example; (3) the user decides whether to contact the preprint authors.

## Quantitative continuation and exact RO4 closure (30 November 2026)

[Quantitative interface continuation](../03_Theory/Quantitative%20interface%20continuation.md) directly addresses T1–T3, and supplies the exact RO4 lower-bound proof. The T2 constant-gap family relies on scheduled observations and growing driven phase precision, coupling and correlation time; it does not solve the resource-matched exponential-refresh lower bound. Prioritize that gap and T4 physical coupling/access accounting next, alongside T5 primary-source novelty review. Do not infer a universal work bound from coupling alone. No external refereeing or publication steps taken.

## Autonomous access continuation (30 November 2026)

[Autonomous refresh and pulse access](../03_Theory/Autonomous%20refresh%20and%20pulse%20access.md) advances T2 with an actual autonomous-refresh constant-gap family and T4 with a conditional work-price inequality. The rare-pulse logarithmic converse follows from pulse-flow KL contraction and the background resolvent; exact two-state attainment changes the held-sensor memory threshold. The ideal timestamp benchmark has a different, unpriced timing boundary. Next mathematical gate is matching coupling order, weaker work-price assumptions, alternative event-channel accounting and external review; do not add disconnected special cases. Author verification only.

**Sharp pulse follow-through:** [Sharp pulse asymptotics](../03_Theory/Sharp%20pulse%20asymptotics.md) proves the matching coefficient (ln 2−π²/24)/(rθ) at zero horizon in the reciprocal pulse model, with general horizon integral. Independent review of the uniform bound and finite reverse-rate construction is now the gate; quantify finite architecture loss rather than adding unrelated special cases. The anonymous iid converse shows why the mean-estimation approach needs quadratic coupling at fixed alignment; general autonomous lower bounds remain open.

## Review of PR #1 results (1 December 2026)

[Review](Review%20of%20autonomous%20access%20and%20sharp%20pulse%20results%202026-12-01.md): all new proofs verified; summary-level overstatements corrected (chart rows are 193–12,289-state memories; two states give 46.5 % of the sharp coefficient; T2 needs ~10⁶ timescale separation at n=3 and is effectively quasi-static latent sampling). Next, in order: (1) conjecture P1, finite-memory/second-order pulse asymptotics; (2) user decision on merging PR #1; (3) T5 novelty gate incl. Age-of-Information (Sun–Cyr) and phase-type literature; (4) T2 state complexity; (5) T2 coupling gap; (6) T4 without λ_min. Stop adding scoped special cases.

## Current priority superseding earlier work queues (1 December 2026)

The user agreed to prioritize substantive integration and novelty. [Access-constrained equivalence](../03_Theory/Access-constrained%20computational%20equivalence.md) now supplies a common physical realization principle, thermodynamic access substitution, uniform latest-event approximation and sharp multi-task asymptotic frontier. [Paper II outline](../06_Manuscripts/Resource-constrained%20computational%20abstraction.md) organizes the unified contribution. Stop expanding unrelated cases. First independently referee the new theorems (especially observation-mark accounting, matched-marginal comparator and shared-weight entropy bound); then complete theorem-level novelty comparisons; then address fixed-size/rate and temporal-resource complexity in the common framework. Correct the local review's two-state global optimality wording: 46.5% is a directed-family numerical value, not a proven arbitrary two-state upper bound. The earlier finite-power script evaluates a next-order expression without acquisition energy and with L=ln(r/f), not the actual finite-budget objective. The new check includes acquisition and actual budget log in an example. FM1 inverse-size order now proved for directed chains; general converse and second-order law remain open. No merge, submission or author contact in this cycle.

## Finite-memory frontier review (2 December 2026)

[Review](Review%20of%20finite-memory%20and%20kinetic%20frontiers%202026-12-02.md): FM1(i) and the kinetic frontier verified (no errors; one acquisition-cost condition added). They are leading-coefficient laws only; at realistic budgets the author's own examples rank K=8 below K=2,4. Priority 1 is now FM1(ii), the finite-power size/rate/affinity frontier; then vector modes, T5 novelty (Hellman–Cover, deficiency, AoI) and a Paper III draft.

## Joint finite-resource cycle (2 December 2026)

[Bounded-bias joint frontier](../03_Theory/Bounded%20transition%20bias%20and%20joint%20resource%20frontier.md) gives matching small-power order laws uniform in K, with fixed positive A and Γ, using a refined stationary mass cut and bounded-bias ladder. Separate free prepared modes change a log factor. The reviewer's earlier unoptimized equal-f examples do not establish an optimized ranking reversal (classes |M|≤K are nested, and total power differed). New finite-budget examples include acquisition and fit a common budget, but are not optimized. Priority: independent proof challenge of the uniform-in-K/log factors and component accounting, primary-source novelty comparison (Maes–Netočný, Liang et al., Hellman–Cover and subsequent switching automata), then focused manuscript/finite-budget certification. Do not claim that this closes unrestricted-affinity FM1(ii) or a global cycle-affinity constraint. Main remains untouched.

Review of 67a1d3a ([note](Review%20of%20bounded-bias%20joint%20frontier%202026-12-02.md)): theorem verified with no errors. The rebuttal above is accepted: the earlier "ranking reverses" referred only to unoptimized equal-f designs; that review now carries a revision. New evidence: under bounded bias, more states provably help at finite budgets (rigorous sandwich within ×4–41), and no prepared-mode advantage is visible at b ≥ 1e-12. Next priorities, in order: (1) uniform-in-s/A statement, (2) certified finite-power frontier from the sandwich, (3) global affinity/energy-span constraint, (4) theorem-level comparison with Owen–Horowitz, Maes–Netočný, Dobrynin–Stroujkova and Leighton–Rivest.

## Originality gate (2 December 2026, later)

[Five-candidate literature audit](Scientific%20originality%20audit%202026-12-02.md) narrows publication claims. Dobrynin–Stroujkova explicitly anticipate affinity distribution and state thresholds; Gorle–Weissman give the ideal benchmark constant via Poissonized filtering; Petkov (Hexagon, not arXiv), Monte–Said and Chatterjee et al. establish dynamic finite-state inference antecedents. Prioritize A/B and focused held-sensor open questions; C as strong extension; D/E as framework with established ingredients. [Global cycle affinity](../03_Theory/Global%20cycle%20affinity%20and%20rare-pulse%20prediction.md) gives a new author-side uniform order under a different physical cap, to referee independently. Full novelty and human expert review still required. Do not delay a focused manuscript solely for exact finite-power optimization.

## Ten-paper literature follow-up (2 December 2026)

[Primary-text review](../05_Research_Journal/Ten-paper%20primary-text%20follow-up%202026-12-02.md) confirms direct historical cut/chain/partition antecedents and identifies Strasberg et al. 2017 Eq 107 as direct arrival-KL antecedent. [Conditioned collision extension](../03_Theory/Conditioned%20collision%20thermodynamics%20and%20convex%20posterior%20flow.md) derives a conditioned classical free-energy accounting identity extending sharp pulse coefficient upper/lower results to an ideal externally clocked unit model; physical clock/control/preparation caveats and independent referee pending. Also derives finite-f sensor-aware convex task bound. 48 exact convex-score and 24 collision-model checks (logs numerical) passed locally. No claim of new generic entropy law or closure of actual hardware implementation. Prioritize external review and manuscript consolidation; full originality still open.
