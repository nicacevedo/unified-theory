# Physical interaction and a digital baseline: what the ideal frontier can actually decide

**Purpose.** Bridge the simultaneous-task result to physically comparable implementation costs without inventing device parameters or declaring a substrate winner. Use the same autonomous two fair telegraphs, capacities >=1/4, decoder at a stationary arbitrary observation time, and common time unit 1/r and energy scale theta. No direct raw input or history is available to the final readout. Source/transduction access for each candidate must be specified. This note is a conditional design benchmark, not experimental hardware validation.

## 1. What the integrated witness needs physically

The four-state passive witness has E(x,z)/theta=-g 1{x=z}, g=log(205/39). Expanding the matching indicator,

    E/theta = -(g/4)(1 + x1 z1 + x2 z2 + x1 x2 z1 z2).

It contains two local pair couplings and a joint four-variable coupling with dimensionless coefficient magnitude g/4. The allowed kinetic graph is input dependent: transitions from a single mismatch to the matched state at rate 41r and reverse at 39r/5, no other edges. This can be specified as a thermodynamically consistent ideal barrier model (edge symmetric rate sqrt(41*39/5) r; antisymmetric ratio from the energy). But the physical apparatus that modulates both energies and barriers in response to x, and the work of controlling those barriers, are not supplied by this abstract construction. In the frozen bookkeeping the externally imposed input supplies the counted mean work. A physical source that maintains autonomy in spite of back-action must be separately realized and charged.

If such a joint interaction is available, the ideal integrated candidate uses w_J=0.8297241665 and alpha=20. Every declared specialist portfolio requires w_P>=0.85. Write extra normalized lifecycle power costs e_J,e_P>=0, without double counting modeled work. If all P implementations have e_P>=e_min,P, the strict separation survives whenever

    e_J-e_min,P < 0.85-w_J ≈ 0.0202758335.

A conservative sufficient threshold is 0.85-(13/16+40/1599)>0.01248. This is a rigorous conditional break-even criterion, not an estimate of actual hardware overhead. It makes the main uncertainty concrete: a seemingly small implementation cost can erase the ideal advantage. Extra costs can also change the dynamics and capacity, in which case the posterior and frontier must be recomputed rather than merely adding a constant.

## 2. Conventional sampled digital baseline

Specify an ideal external sampling clock with period T_s, stationary uniform phase independent of inputs. At each sampling instant acquire both signs, store two bits until the next sample; final decoder sees the stored signs only (not the phase). No direct input at the decoder. Assume for this baseline exact simultaneous acquisition and error-free holding. Decoder may compute XOR and scale to posterior mean; their costs are not assumed zero in resource comparisons. Let u=rT_s. Conditional on sample age s, a stored input has correlation exp(-rs) with the present, and parity exp(-2rs). Since age is independent of the stored fair signs, with phase-blind readout,

    C1=C2=[(1-exp(-u))/u]^2,
    C12=[(1-exp(-2u))/(2u)]^2.

If the readout is also provided the age, the capacities instead are (1-exp(-2u))/(2u) and (1-exp(-4u))/(4u) respectively. This is an explicit different interface and requires timing information to be available and charged. For the phase-blind example u=3/4, C1=C2≈0.49493 and C12≈0.26823, so all three demands are met. The inequalities can be proved using exp(-3/2)<1/4 (exp(3/2)>4 from positive Taylor terms), giving parity conditional correlation >1/2, and the local correlation is larger. This periodic protocol is not in the time-homogeneous autonomous-input stationary Markov device class of K8 unless its clock and update machinery are modeled. Its stationary randomized phase is a declared preparation, not a free physical clock. There is no contradiction with the ideal stationary bound.

**Accounting:** let E_cycle be mean physical energy per sample/update cycle including both acquisitions, write, controller clock switching, source interface and decoding when performed once per cycle. Let P_hold include leakage, clock standby and other continuous operating power, P_query include separately charged readout/logic for the common request rate, and P_prep amortize initial preparation and final reset over a specified service lifetime. All nonoverlapping physical contributions only; no generic Landauer cost per write is assumed. Then

    w_digital = E_cycle/(theta u) + (P_hold+P_query+P_prep)/(r theta).

Digital meets the integrated witness's modeled work budget if and only if the actual nonoverlapping costs satisfy this inequality with right side w_J (or w_J+e_J for a complete comparison). At u=3/4 and zero extra power, the allowable cycle energy is (3/4) w_J theta ≈0.622293 theta. This is a stringent conditional budget, not a claim that such an ideal acquisition/write cycle can be realized at this cost. The ideal digital benchmark could have different physical information access, which is exactly why acquisition transducers and clock costs must be charged. At equal target losses, optimize sample period and error model rather than impose the same sample rate on all systems.

The two memory bits change a mean total 1-exp(-u) times per sample cycle, so their logical flip rate is r(1-exp(-u))/u; this excludes all clock, sensing, latch and decoder transitions. It is not the same physical activity metric as counting every resolved Markov device jump. Report memory transitions, other switching, peak rates, latency, physical size and power separately until their common aggregation is justified. The sampled digital baseline is not an argument for a digital or analog winner.

## 3. Required physical specifications before a substrate ranking

| Quantity | Electrical/circuit implementation | Chemical or molecular implementation | Digital baseline |
| --- | --- | --- | --- |
| Input | voltage/charge source and load/back-action | concentrations and reservoir maintenance | input transduction/comparator and sampling |
| Joint coupling | implement pair/four-variable energy and conditional barrier rates, or alternative architecture | reaction network realizing the same state/transition law and chemical work channels | logic, communication, storage, clock |
| Accuracy | thermal/readout noise, quantization, settling | shot noise, concentration noise, observation | acquisition errors, retention errors, sampling age |
| Work | net source, driver, leakage, reset and readout | chemical free energy, controller/readout, replenishment | dynamic and static power, initialization and reuse |
| Timing/activity | resolved transitions, bandwidth and peak | resolved reaction counts and rates | clock, gate and memory transitions |
| Scale | components, area, coupling/control | molecular count, volume, reaction channels | transistor/gate count, area, memory |

A concrete physical comparison requires calibrated or independently justified device models and common source, observation, reliability, service-time and budget boundaries. It can initially be parametric rather than experimental. If the joint interaction is physically prohibited, the ideal integrated frontier is not feasible in that implementation; if it is feasible with overhead below the threshold, it remains advantageous relative to the **specified** portfolios. Other architectures, including communicating local systems, need their own justified feasible sets and can erase the separation.

## 4. What is finished and what is not

Exact ideal frontiers, the strict S3 comparison, finite-rate H formulas, a topology-aware bound and the conditional break-even test are concrete results of the unified framework. We have not derived a microscopic electrical or chemical realization of the particular four-variable interaction with its input-dependent kinetic gating; nor measured or derived a total energy for a digital acquisition cycle. Without specifying those mechanisms, an absolute physical ranking would be unsupported. This is a physical-modeling boundary, not grounds to assume a preferred mechanism. Future work should select the simplest realizable interaction (or a different provably separating mechanism) and derive its full accounting; retain the digital conditional benchmark as a reference. The next mathematical open target is sharp concurrent-hybrid and communicating-local comparisons under explicit interface constraints. Do not restart broad fuel searches or expand into unrelated substrates simply to obtain a preferred winner.

**Physical modeling refinement:** [Explicit interaction and source accounting](Explicit%20interaction%20and%20source%20accounting.md) specifies a thermodynamically consistent single-complex reaction network, compensated source flips and exact net chemical work; a shared Poisson thermal refresh comparator; and finite readout/reuse with explicit back-action compensation. The new certified H/P lower bound is 0.86, so the sufficient ideal additive-cost margin is ≈0.0302758335 if capacities are unchanged. A finite readout changes capacities and costs, so no full physical ranking follows. A communicating pair with instantaneous free mismatch flags and admissible coupling can reproduce S3 exactly.

**Updated physical comparison:** S11–S12 ([kinetic note](Energetic%20and%20kinetic%20realizability.md)) prove a four-body stable-state energy is unnecessary and finite gate leakage preserves the direct-state separation. The S7' hard-gate additive-cost margin is ≈0.0465433, conditional on unchanged capabilities; soft witness margin is >0.0112675. S14–S15 ([matched readout](Matched%20readout%20and%20architectural%20reversal.md)) fix one physical output mechanism and certify a reversed comparison for specific J0/P0 subfamilies. Neither ranking establishes a hardware advantage; the actual energetic, kinetic, communication and fabrication constraints remain physical modeling questions.
