# Theoretical synthesis: what the thermodynamic module says about computational suitability

**Purpose.** This note keeps the thermodynamic tracking and retention results (Track I) connected to the project's central question (Track II). That question is how physical mechanisms, computational capabilities and resource requirements determine which systems suit which tasks, and why. The original note interprets results recorded elsewhere. The new [Track II formal core](../03_Theory/Unified%20computational%20theory.md) and [task–interaction benchmark](../03_Theory/Task%20structure%20and%20physical%20interaction.md) contain the subsequent proofs, audit and generalizations. Evidence levels are in the [theorem register](../03_Theory/Theorem%20register.md).

Written 28 November 2026 (late), after the external review of revision 79d2838.

## The common object: task-dependent achievable regions

For a task τ, an admissible device class S_adm and a resource vector, define the achievable region

    V(τ) = { (L_τ(S), W(S), A(S), R(S)) : S ∈ S_adm },

where L_τ is the task loss, W the modeled work, A the activity and R any further resources. Every result in the module is a statement about one projection of one such region.

| Result | Task τ | Projection of V(τ) | Extremal architecture |
| --- | --- | --- | --- |
| [Tracking theorem](../03_Theory/Thermodynamic%20tracking%20bound.md#theorem-current-target) | estimate X_t, squared error | capacity versus work | fast direct bit (supremum) |
| [Joint frontier](../03_Theory/Tracking%20and%20activity%20frontiers.md#a-joint-workactivity-capacity-bound) | estimate X_t | capacity versus work and activity | gated memory: time-sharing between a direct bit and an idle state |
| [Classification frontier](../03_Theory/Tracking%20and%20activity%20frontiers.md#a-different-task-classify-the-current-signal) | sign of X_t | error versus work and activity | single direct bit |
| [Weak-coupling retention](../03_Theory/Weak-coupling%20retention.md) | estimate X_{t−h} | capacity versus work, low work | single mode at rate γ*(h) |
| [Multi-horizon](../03_Theory/Multi-horizon%20capability.md) | several horizons at once | profile or operator versus work | one compromise mode (linear objectives), or several modes (simultaneous requirements) |
| [Retention conjecture](../03_Theory/Nonlinear%20retention%20conjecture.md) | estimate X_{t−h} | capacity versus work, all couplings | unknown |
| [Change detection](../03_Theory/Temporal%20change%20detection.md) (added 29 Nov) | estimate Y = X_tX_{t−h} | capacity D_h versus work | not weak coupling: sparse strong excursions or persistence detectors at low work; graded fast+slow comparators at high work (numerical) |

## Four principles, each with its proved instance and its limit

1. **Computational equivalence.**
   - *Instance.* For one-time decisions about a binary Markov signal, every finite device has a prepared passive two-state-branch replacement at no more modeled work and the same activity, in the ideal class. For general finite-state Markov signals the posterior-transport construction supplies passive realizations, not necessarily two-state branches. At weak coupling, each fixed passive device has the same linear-target explained-variance operator per unit work as a convex combination of single relaxation modes; equilibrium-base driven devices do no better.
   - *Limit.* The equivalence is one-time and decision-specific. It fails for temporal tasks: two devices with identical one-time laws and mean resources can differ on a past target. It also assumes free branch preparation and readout, and ignores implementation costs.

2. **Convexification creates heterogeneous optima.**
   - *Instance.* Mixing simple mechanisms generates the convex hull of their resource–capability vectors:
     - the gated memory is the convexification of the direct-bit frontier with the idle device;
     - multi-mode devices convexify single-mode retention.
   - *Requirements.* The selection must be independent of the input, the decoder must see the selected component, and resources must add.
   - *Consequence.* An unconstrained linear objective over a justified convex hull has the same supremum as over its generators; a linear objective subject to resource constraints can require mixing. Simultaneous demands can make an interior hull point preferable to every single generating point. This is a conditional existence statement about prepared portfolios, not a proof that heterogeneous physical substrates are necessary.

3. **Resource-dependent architecture.**
   - *Instance.* The work-optimal current-target device switches from a direct bit to a gated memory below an explicit activity threshold A_crit(C) ∼ 3r/(2C).
   - *Limit.* Activity counts jumps, not switching energy, time or hardware.
   - *Second instance (numerical, 29 Nov), change detection.* At high work without an activity cap, graded fast+slow arrays are best, using thousands of jumps per correlation time. Under an activity cap of 100 or less, compact 8-state graphs are best, and driven ones edge out passive ones ([phase 3](../04_Experiments/Change%20detection%20search.md#phase-3-joint-workactivity-budgets-405-runs)).
   - *Fuel substitutes for state count and activity (numerical, 29 Nov, two tasks).*
     - *Retention (historical restricted search, withdrawn below).* For past-value retention at high work, driven input-steered counters with 10–12 states beat every passive device found, including 65-state arrays; see question C in the [falsification search](../04_Experiments/Retention%20falsification%20search.md).
     - *Change detection (historical restricted search, withdrawn below).* At h ≤ 1 and b ≤ 10, a driven 12-state fuelled timer beats every passive device found, including 289-state arrays that need about 700× more activity ([phase 2](../04_Experiments/Change%20detection%20search.md#phase-2-larger-devices-202-runs)).
     - *Status.* Codex audited both. The common pattern is that dissipation spent on directed internal cycles replaces hardware (states) and switching (activity) in temporal tasks at high work. A passive finite-coupling upper bound for either task is needed before this becomes a principle.
     - **Withdrawn (29 Nov, late).** Both observations were artefacts of a passive parameterization that capped the energy span at 20 k_BT. With cap-free passive families, passive devices match or beat the driven records. For retention, a certified passive R = 0.5812 beats the best driven value, 0.5583. For change detection, the certified passive and driven values agree within 0.25% at n = 4, 6, 8 (b ≤ 10, h = 0.5). See [passive versus driven](../03_Theory/Passive%20versus%20driven%20separation.md).
     - *What replaces it.* (a) Driving matters only through fixed-input cycles (forest lemma). (b) If the input acts only on kinetics, passive devices are nearly blind and fuel is necessary (proved). (c) For tracking, passive devices suffice at fixed work (proved). (d) For the history tasks studied, some of the best known mechanisms are event-triggered staircases (hourglasses) powered by input flips, which trees implement; optimality is unproved. A fuel advantage at fixed work remains undemonstrated in the frozen class.

4. **Task-dependent physical suitability.**
   - *Instance.* Saturating binary states are best for present tracking, because they have no Jensen loss. A graded RC observation beats every single direct bit for long-horizon retention at high work. Simultaneous present-and-past requirements are met by fast-plus-slow combinations that no single direct bit can match at any work.
   - *Second instance (29 Nov).* The symmetric binary memory, which is extremal for present tracking, has zero change-detection capacity at every work (proved). A comparison target needs a representation carrying flip-invariant information (asymmetric states, or several output symmetry orbits, for example) ([change detection](../03_Theory/Temporal%20change%20detection.md)).
   - *Limit.* These are ideal benchmark comparisons, not rankings of complete substrates.

## What the module does **not** show

- It does not show that physical substrates are interchangeable outside the studied task class. The class is one-time and temporal estimation of an autonomous binary or finite Markov signal from a single device state. Multidimensional sensing, nonlinear transformation, combinatorial search and parallel computation are untouched.
- It does not make implementation costs secondary. Readout, control, input generation, preparation and reuse are excluded from every frontier. Accounting for them is the open cross-substrate comparison.
- It does not establish a fundamental retention limit. The all-coupling bound is a conjecture. Its passive-optimality counterpart (question C) is not implied even if it holds. The proved whole-window bound I(X_{[t−h,t]}; Z_t) ≤ (1 + rh)·b (P2 in the [register](../03_Theory/Theorem%20register.md)) is weaker but holds for every device and every window target.

## Next Track II questions

1. **Multi-task specifications.** Find exact frontiers for simultaneous requirements beyond weak coupling, and with activity, to learn when the number of distinct timescales is forced by the task.
2. **Reuse and preparation.** Charge the gated memory and the branch mixtures for preparation, readout and mixing time. Does convexification survive once the gate is a physical controller?
3. **Cross-substrate implementation comparison.** Return to RC versus molecular versus CMOS implementations of the same benchmark, now with the exact frontiers as reference points, including observation and source costs.
4. **Beyond binary estimation.** Find a task family whose optimal architecture is *not* a convexification of single-mechanism designs, for example a nonlinear function of several inputs. Such a task would mark where a genuinely compositional theory is needed.
   - *Partial answer (29 Nov), the [change-detection module](../03_Theory/Temporal%20change%20detection.md).* For Y = X_tX_{t−h}, weak coupling has zero capacity per unit work: D = O(ε⁴) while b = Θ(ε²). The low-work frontier is still a convexification (time-sharing with idle), but of *strongly coupled* devices. Those are sparse-excursion detectors, persistence detectors and graded comparators, not single relaxation modes. Convexification survives as a structural principle, but its generators depend on the task, and the linear-response operator theory cannot produce them. A uniform arrow-of-time bound, I(Y; Z_t) ≤ h·σ, is proved for every finite device. Detecting a change requires breaking time-reversal symmetry over the window, so capacity per unit work is finite. The bound is loose by 12–130× against the best devices found.

## Track II refinement (after Track I audit, 29 Nov)

The original four questions now have a common formal core and a new exact test beyond temporal binary estimation. Track I I2 gives exact coupling-constrained tracking/classification frontiers. U1 establishes quotient sufficiency for reversible lumpable inputs and U2 proves a strict physical interaction advantage for multi-input parity: direct joint coupling outperforms **all** local factorized architectures and their labeled prepared mixtures under matched ideal work/activity. This does not show heterogeneous substrates are necessary; it shows that task structure and physical interaction constraints can determine optimal design. See [unified theory](../03_Theory/Unified%20computational%20theory.md) and [benchmark](../03_Theory/Task%20structure%20and%20physical%20interaction.md). The current highest-value next work is independent audit, multi-task local/joint/hybrid requirements, and explicit physical interaction/decoder accounting with a digital baseline. The earlier numerical fuel advantage remains withdrawn; universal passive sufficiency for history tasks remains open. D6 is a corollary of Bo et al. 2015, not new.

## Simultaneous-task architecture refinement

S1–S5 connect task, posterior information, physical transition graph and modeled work/activity. Local independent sensing is exactly sufficient in the work-only regime d12<=d1*d2. At demands (.25,.25,.25), a four-state irreducible integrated passive memory meets all three at w=0.829724... and A/r=20, whereas every prepared portfolio of factorized local and parity-only specialists needs w>=0.85. This proves task-dependent benefit of integration, not of a particular substrate, fuel, or all forms of physical heterogeneity. Concurrent local-plus-parity bits have an exact evaluation but their global optimum is open. [Derivations](../03_Theory/Simultaneous%20tasks%20and%20architectural%20optimality.md); [physical implementation boundary](../03_Theory/Physical%20interaction%20and%20digital%20baseline.md).

## Hybrid resolution and physical model milestone

S6–S10 strengthen the central task–interaction–resource relationship. The direct-character hybrid and all its prepared mixtures require w>=0.86 at the equal quarter-capacity demands (exact polynomial certificate); a finite feasible mixture has w<0.922, alpha<20. This confirms strict separation from S3, without an unbounded-rate search. Work-only local sufficiency can fail at finite activity due to transition topology. A chemical source model gives exact compensating work, a shared thermal refresh register also lies below the same capacity frontier, and a finite readout example illustrates why implementation and altered capacity matter. Crucially, instantaneous free mismatch-flag exchange can reproduce S3: no universal separation of communicating architectures follows. The self-contained [manuscript](../06_Manuscripts/Task-dependent%20resource%20frontiers.md) collects the core logic; see [hybrid certificate](../03_Theory/Certified%20concurrent%20hybrid%20separation.md) and [physical models](../03_Theory/Explicit%20interaction%20and%20source%20accounting.md).

## Energetic–kinetic distinction and matched observation

The review's S7' lower certificate 0.8762675 is stronger, but H/P work-only exact equality is unproved (gap <1.1e-4). S11–S12 establish that the S3 four-body stable-state energy is unnecessary; additive local energies plus conditional kinetic gates suffice, even with finite leakage for the task demands. Non-product posterior formation, not diagonal memory transitions, is the source of the specified separation. Energy assignments can preserve the same generator and net work while changing gross recovery requirements. S13 demonstrates explicitly that replacing the kinetic dependence by a finite noisy flag can require substantial resources in one implementation. S15 certifies a reversed ranking for a restricted symmetric integrated family versus a specialist portfolio under the **same** physical readout: J0 >=3.589778, P0 <3.586 at final capacities >=1/4. Unrestricted J includes P0, so this is not a universal reversal. The physical interface changes the design problem. See [energy/kinetics](../03_Theory/Energetic%20and%20kinetic%20realizability.md), [matched readout](../03_Theory/Matched%20readout%20and%20architectural%20reversal.md), and the revised [manuscript](../06_Manuscripts/Task-dependent%20resource%20frontiers.md). No new independent referee or novelty claim.

## Dynamical composition milestone

S16–S19 provide the direct bridge from task-sufficient posterior ensembles to physically costed serial composition. A general positive refresh channel adds work according to an oriented two-time law's KL contraction and activity according to its inner-product contraction. The labeled one-time law and normalized pair resolvent, with base resources, compose exactly across any finite serial sequence; positive binary work probes can distinguish the full resolvent, and exact approximate substitution bounds follow from uniform pair-TV error. Counterexamples with equal one-time work/activity but different readout cost and even equal pair law but different triple statistics explain why the abstraction is interface-dependent. This is a constrained theorem, not all composition. The next mathematical bottleneck is the admissible joint posterior/temporal realization frontier. The [dynamical interface note](../03_Theory/Dynamical%20interfaces%20for%20physical%20composition.md), [revision audit](../05_Research_Journal/Revision%20audit%20and%20manuscript%20readiness%202026-11-30.md) and [manuscript](../06_Manuscripts/Task-dependent%20resource%20frontiers.md) specify proofs and remaining independent-review obligations.
