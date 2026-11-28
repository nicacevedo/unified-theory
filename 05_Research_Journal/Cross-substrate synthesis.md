# Cross-substrate synthesis: current status

## Current synthesis and reading guide

The project is investigating how physical dynamics, information access and resource constraints determine suitability for a task. The results are conditional mathematical examples, not yet a validated universal theory or a complete physical-device ranking.

- **Model and task:** The [common framework](../02_Concepts/Common%20computational%20framework.md) specifies input, dynamics, observation, decoder, task and resources. The [shared benchmark](../03_Theory/Shared%20temporal%20estimation%20baseline.md#common-delayed-binary-input-benchmark) applies it to an RC element and binary memory under the same signal and target.
- **Class-level frontier (new, 28 Nov):** The [thermodynamic tracking bound](../03_Theory/Thermodynamic%20tracking%20bound.md) covers finite-state bipartite devices with the stated single-bath local detailed balance, driven by an autonomous symmetric telegraph. For the current target it gives C ≤ F⁻¹(W/(rθ)), where F(v) = √v atanh √v. A fast binary memory approaches this frontier; finite-rate devices are strictly below it for positive work. The gap splits into device entropy production and confidence dispersion, accounting for the RC/memory reversal at γ = r. An independently checked linear-response proposition gives a past-target frontier G(rh) for fixed passive devices; its stronger proposed all-coupling extension has been refuted. [Research priorities](Research%20priorities.md) records an earlier status assessment.
- **Combined work and activity:** A one-variable confidence optimization gives the sharp current-task frontier for the stated finite-state class, including a C^(3/2) low-capacity correction. A passive gated-bit mixture attains it; when the optimizing gate is nontrivial, irreducible devices can only approach it as a supremum, and the exhibited family's worst-case mixing time is Ω(1/δ). Preparation, observation and other implementation costs remain excluded, and the jump-activity model does not apply directly to diffusions.
- **Architecture threshold:** The same frontier identifies an explicit activity threshold: a direct bit is work-optimal above it, while the ideal gated family is optimal below it. This is a conditional stationary design result, not a device-level recommendation.
- **Bounded-rate gap:** For a fixed finite, connected model family with transition rates bounded away from zero and infinity, compactness gives a strictly positive work gap from an interior gated optimum at the same capacity. The gap is not yet quantified for physical components.
- **Activity-only limit:** If modeled work is allowed to grow without bound, the exact tracking-capacity supremum is min(1,2A/r); a gated bit approaches it at the cost of diverging modeled work and rate.
- **Physical comparison:** For one shared current-target task and equal ideal signal work, the [restricted work comparison](../03_Theory/Restricted%20cross-substrate%20work%20comparison.md#a-nonlinear-bound-over-all-response-rates) bounds even the optimal nonlinear single-voltage RC decoder and proves a conditional binary-memory advantage when rates may be chosen independently. This is not a complete device ranking: interfaces, control and other costs remain outside the boundary. A comparator example illustrates threshold, loading and supply-power issues.
- **Task and information:** The benchmark separates current, past, future and uncertain-horizon targets. The fixed telegraph input gives an exact future-prediction factor, while a four-phase input shows when history can provide additional predictive information. Ideal access to input history or task metadata is not free.
- **Task-dependent reversal:** For the same ideal-work benchmark, a finite-rate binary memory beats all single-voltage RC designs for the current target, but for sufficiently old targets an affine RC design beats every single-state binary memory even without a memory-work limit. Both conclusions require unrestricted ideal parameters and incomplete physical boundaries; the model does not compare real devices.
- **Retention work bound:** The weaker inequality F(C_h) ≤ W/(rθ) holds at every delay for both a single-bit memory and the ideal RC element, including nonlinear voltage decoding. Its validity for arbitrary passive multi-state devices is still open; a stronger proposed bound has been analytically refuted.
- **A crossover exists:** Both optimized task values vary continuously with the target horizon, so the opposite current and long-delay orderings guarantee at least one intermediate tie. This establishes existence, not uniqueness or a computable transition point.
- **Design limits matter:** If the RC signal scale is bounded, its optimized score even with nonlinear voltage decoding and the single-bit memory score both decay on the order of the inverse squared delay. A two-sided telegraph coupling establishes the nonlinear bound. For the sufficient condition s_max < 1/6, memory eventually wins at long delays; the rest of the constrained ranking remains open.
- **Architecture matters:** At the same modeled mean input work, a conditionally independent array of increasingly weak binary memories approaches the RC's Gaussian observation law and its affine and unrestricted task capacities. A jittered local-limit argument supports the nonlinear conclusion. Bit count and total flip rate diverge, so this is not full resource equivalence.
- **Temporal correlations:** The array also approaches the RC thermal covariance at any fixed finite set of observation times. This finite-dimensional weak limit is not yet a guarantee for adaptive interaction or for resource trajectories.
- **A joint work limit:** On a finite horizon, the array's ideal input-flip work and observations jointly approach the RC's shifted-potential work and observations. Electrical source work differs by a fluctuating boundary term, and other resource costs remain unmatched.
- **Boundary-dependent heat:** The work difference per unit time vanishes in mean square at fixed stationary parameters, but the ideal models' finite-time heat laws differ by the capacitor endpoint-energy change. Equal mean work rates therefore do not identify finite-time resource distributions.
- **Budget events:** The joint array–RC limit preserves signed shifted-work threshold probabilities and their relationship with bounded continuous observation functions. Zero is an atom and needs a separate input-conditioned argument; electrical-source or total-implementation budgets need separate analysis.
- **Abstraction:** Joint behavior–resource laws and conditional histories can support the explicitly bounded [one-step](../03_Theory/Joint%20behavior%20resource%20abstraction.md) and [finite sequential](../03_Theory/Sequential%20behavior%20resource%20abstraction.md) guarantees. The [achievable-region note](../03_Theory/Approximate%20achievable%20regions.md) explains budget slack. The physical benchmark has not established the conditions to apply those guarantees to complete devices.
- **Optimization and verification:** Within the ideal memory family, work and mean-switching constraints give explicit feasibility tests and, for the current target, a finite response optimum. [Computational checks](../04_Experiments/) reproduce selected formulas; numerical refinement is not physical validation or a certified error bound.
- **Principal unresolved boundary:** Match signal generation, interfaces, observation, decoding, control and reuse costs under defensible constraints for both substrates. The listed source-work and ideal entropy terms alone do not support a real-device ranking. Compare any proposed contribution with [Hartich et al.](../01_Literature/Hartich%20et%20al%202016.md), [Censi](../01_Literature/Censi%202016.md) and other existing work before claiming novelty.

The sequence of individual findings and their qualifications is retained below as a research record.

## Question

What can the electrical RC and discrete sensor–memory examples jointly establish about physical computational suitability? The examples can be organized by a common specification of dynamics, observation, task, protocol and resources. They do not yet provide a resource-matched ranking of physical architectures or evidence of a novel unified theory.

## Results that have been established within declared models

1. The [common framework](../02_Concepts/Common%20computational%20framework.md) makes the task, observation, admissible designs and accounting boundary explicit. The achievable-set notation is established decision-theory structure, not itself a contribution.
2. The [incremental-capability identities](../03_Theory/Incremental%20computational%20capability.md) quantify when an additional observable reduces linear or unrestricted squared-error loss. More information is weakly beneficial for accuracy when the decoder can ignore it; it may consume additional resources.
3. The RC example gives restricted estimation and source-work expressions. The [shared bounded-input comparison](../03_Theory/Restricted%20cross-substrate%20work%20comparison.md) matches a specific input and loss, but not the complete physical resource boundaries.
4. The [sensor–memory model](../03_Theory/Evolving%20sensor%20and%20driven%20memory.md) has exact finite-state numerical checks. Its additional memory improves the declared estimation score for one parameter set, and a stationary-limit argument establishes at least one finite speed optimum within the specified family. This is not an optimum over architectures or substrates.
5. A [resolved-channel energy assignment](../03_Theory/One-way%20sensor%20memory%20thermodynamic%20boundary.md) makes the one-way model consistent with local detailed balance under an ideal external driver and includes signal work. The work required to implement and maintain those external mechanisms is not accounted for.

## Prior work and interpretation

[Hartich et al.](../01_Literature/Hartich%20et%20al%202016.md) already study information-rate sensory capacity, memory and thermodynamic efficiency, including an example with an optimal memory timescale. [Ouldridge, Govern and ten Wolde](../03_Theory/Evolving%20sensor%20and%20driven%20memory.md#relationship-to-prior-work) study physical copying and dissipation. [Mulder et al.](../03_Theory/Finite-time%20conditional%20memory%20copy.md#prior-work-and-boundary) study optimized finite-time copying. These overlap substantially with the current examples; source analyses have the reading-depth limits noted in each file. No originality or literature gap has been established.

The information-rate sensory capacity of Hartich et al. is not the normalized MSE score used in the current examples. Their equality, ordering or connection would require explicit assumptions and calculations; neither follows from sharing the word capacity.

## Next high-value questions

1. Test how physical rate, coupling and observation constraints change the proved current-versus-long-delay ordering reversal. The current-target nonlinear proof does not determine every intermediate delayed task.
2. Specify comparable resource boundaries, including the signal source, control, observation, memory and reuse. Until then, report restricted work terms separately and avoid complete-device rankings.
3. Check the nonlinear comparison and its statistical inequalities against closely related prior work. Apply abstraction guarantees to a physical design decision only where their hypotheses can be verified.
4. Develop a channel-resolved autonomous memory realization only when it closes a specific cost or feasibility gap; avoid open-ended expansion of either physical model.

## Follow-up: behavior and resource abstractions

The [joint behavior–resource note](../03_Theory/Joint%20behavior%20resource%20abstraction.md) specifies a one-step interface and shows what exact equality or total-variation closeness of its joint output–cost law preserves under a common downstream kernel. It also demonstrates why unbounded costs and resource–outcome dependence cannot be ignored. This is a restricted probability baseline, not a new compositional result or an assertion that existing frameworks cannot represent the same properties.

The [binary information–estimation note](../03_Theory/Binary%20estimation%20and%20mutual%20information.md) relates instantaneous mutual information to unrestricted MSE capacity for a fair binary target, and gives channels whose rankings differ. It does not identify Hartich's information-rate sensory capacity with either quantity.

The eight-state calculation also checks these bounds for the existing sensor–memory example, using exact stationary probabilities and floating-point logarithms. This is a model check rather than a calculation of information rates or an experimental validation.

The [sequential abstraction note](../03_Theory/Sequential%20behavior%20resource%20abstraction.md) extends the one-step bound to a finite adaptive interaction under uniform conditional-history assumptions. It includes an example where equal one-time marginals fail because of shared state. This is a standard coupling baseline, not an infinite-horizon or general physical-composition result.

The [achievable-region note](../03_Theory/Approximate%20achievable%20regions.md) derives a budget-slack guarantee when every admissible protocol has a matched one with a close bounded transcript law. It explicitly separates expected costs from hard or tail budgets and explains why same-budget optima may be discontinuous under small numerical cost changes.

## Common delayed-task benchmark

The [shared temporal baseline](../03_Theory/Shared%20temporal%20estimation%20baseline.md#common-delayed-binary-input-benchmark) now specifies the same telegraph input, delayed binary target and current-observation affine decoder for an RC element and a direct binary memory. It derives equal normalized conditional mean response and task scores while retaining their different fluctuations. Equal affine performance does not imply equal output laws or a total-variation guarantee. The binary memory is not the earlier eight-state architecture, and unrestricted decoding is not matched by the RC calculation.

The [restricted work comparison](../03_Theory/Restricted%20cross-substrate%20work%20comparison.md#delayed-binary-task-a-matched-ideal-work-comparison) now derives ideal signal-work rates and budget-optimal affine scores for fixed response rate. Two worked budgets give opposite orderings within those narrow design families. The result excludes source generation, control and observation costs and is not a full-system ranking; the abstract TV guarantee has not been shown to apply to the physical models.

The shared baseline also shows a qualitative horizon dependence for the binary memory when γ varies without a work constraint: no finite optimum for the current target, but at least one finite optimum for every strictly past target. This should not be confused with the earlier intermediate-speed result, which additionally observes the current sensor and optimizes a different task.

The standard-library check `04_Experiments/delayed_benchmark.py` independently integrates the response kernel, solves a four-state stationary model and reproduces the two displayed work-budget examples. It checks selected mathematical predictions and does not validate either physical implementation.

The work comparison now applies explicit hypothetical loss and work intervals to its two fixed-design examples. It gives sufficient conditions for a robust ordering and notes that nominal budget saturation gives no feasibility margin under nonzero symmetric work uncertainty. No physical uncertainty bounds have been inferred from the idealized models.

For the current-input task at γ = r, the [restricted work comparison](../03_Theory/Restricted%20cross-substrate%20work%20comparison.md#optimal-rc-decoding-for-the-current-target) now derives the unrestricted RC posterior and evaluates it numerically. Both illustrative budget orderings persist for that current task; the delayed-task unrestricted RC ordering is still unresolved. Quadrature convergence is checked, but no certified numerical error bound or physical cost validation is claimed.

For h = 1, a separate finite-volume approximation now suggests the same unrestricted-decoder orderings in both examples. It is not a certified delayed-task result: convergence is checked only across selected grids, and no rigorous error bound or physical validation is available.

Using an ideal one-bit zero-threshold RC output instead of a real-valued voltage changes the two selected h = 1 comparisons: the binary memory scores higher in both. This comparison still omits comparator and memory-readout costs, and neither proves the zero threshold is optimal nor certifies the numerical inequalities.

At that one-bit interface, symmetry makes each fixed-time channel a binary symmetric channel. The work-comparison note relates its conditional total-variation distance to the two target–output correlations and estimates it in the two examples. The bound applies only to bounded downstream losses at one time, not to work distributions, repeated interactions or complete design regions.

The binary memory's work boundary is now also expressed as a four-state, single-bath Markov model with a state-dependent ideal pure-work channel on signal flips. Its stationary entropy production equals its modeled input work divided by temperature. This closes the balance of that declared ideal model, not the physical costs of constructing or maintaining the controller and readout.

The [shared benchmark](../03_Theory/Shared%20temporal%20estimation%20baseline.md#a-stronger-relationship-the-binary-state-is-a-randomized-readout) now identifies an exact decision-theoretic relationship: the binary memory's current-state channel is a randomized postprocessing of the noise-free exponential filter, for tasks depending on the specified input history. It gives a strict delayed-task score comparison in that ideal limit, but does not rank the finite-temperature RC implementation or include the cost of randomization.

The [one-bit comparison](../03_Theory/Restricted%20cross-substrate%20work%20comparison.md#task-specific-and-history-wide-information-comparisons) distinguishes ordering for one fixed binary target from comparison of information about the whole input history. For finite thermal noise, neither the RC sign bit nor the memory bit is a fixed garbling of the other across all histories, despite the fixed-target channels being ordered by correlation magnitude. Neither statement includes implementation costs.

The same note now gives an analytic non-garbling argument for the full noisy RC voltage versus the binary memory, indexed by input histories. It does not rule out task-specific or approximate equivalence and does not compare resource costs.

For one telegraph input and the same ideal-work budget, the cross-substrate comparison now contrasts two allowed response rates. Both models prefer the faster rate for the current target and the slower rate for a three-second-old target. This compares two fixed candidates, not globally optimized or complete devices.

Within the idealized family that varies all positive response rates at a fixed modeled work budget, the affine RC and single-bit memory scores have no finite maximizing rate for the current target, but each has at least one finite maximizer for any strictly past target. This existence result does not establish uniqueness and can change under component, switching or control constraints.

Adding a positive mean memory-switching budget produces a unique finite current-target optimum in the stated direct-memory family: its work-saturated switching rate rises strictly with response rate. This is not an optimum over architectures or an accounting of peak rates and full physical costs.

For a past target under the same two budgets, a constrained optimum exists and any interior optimum satisfies an explicit derivative condition. A candidate comparison suggests the switching boundary is not optimal in one example; uniqueness and numerical certification remain open.

For the current binary target, the comparison now also gives an analytic sufficient condition under which the binary memory's one-bit observation dominates the prescribed zero-threshold RC bit at equal ideal work. It does not order the full analog voltage or establish a complete-device advantage.

In the opposite, unbounded ideal-work limit, the same current-target one-bit model gives a strict advantage to the RC sign. Thus at least one ordering reversal exists by continuity for fixed response and input rates. Neither the location nor uniqueness is established, and the limit omits the physical cost of the actual readout and controller.

A [datasheet-grounded scale example](../03_Theory/Restricted%20cross-substrate%20work%20comparison.md#what-a-real-comparator-changes) shows that for one deliberately slow, low-signal RC parameter choice, the ideal source-work rate is far below the nominal continuously powered quiescent contribution of one commercial comparator. Its offset and hysteresis also invalidate an unqualified ideal-sign readout. This is an illustrative boundary check, not a built device, lower bound, or comparison with a specified memory readout.

The shared benchmark now derives how an ideal fixed observation delay affects a historical target. A delay can increase performance for one past-target task because it changes which state is observed. A real comparator's delay and hysteresis depend on operating conditions, so this is a timing model rather than a direct prediction from a datasheet.

The comparator scale check now also gives an exact one-bit MSE formula with a fixed offset and an illustrative Gaussian tail bound. This is a simple static threshold model; it does not predict the selected part's hysteretic, calibrated or time-dependent behavior.

An ideal two-threshold relay now makes hysteresis an explicit readout state. Its risk difference from an instantaneous sign bit is bounded by the probability of lying inside the threshold band, but the bound is uninformative for the low-signal scale example. Band occupancy alone does not determine capacity because the relay stores its previous crossing.

The same comparison now bounds a hysteretic relay's target correlation using both input mixing and the probability of a threshold crossing. A conservative Brownian maximal bound gives a nontrivial current-task capacity upper bound for the illustrative low-signal parameters, assuming an ideal symmetric relay and sign-symmetric stationarity. It is not a prediction of the commercial comparator or a full-cost ranking.

The mixing bound also applies to a selected delayed target: with the same hypothetical relay, its capacity upper bound is below the ideal binary-memory capacity at h = 1 s. This is an analytical comparison of the stipulated models, not empirical evidence about the comparator.

The RC comparison now identifies a scaling ambiguity: changing amplitude, resistance and capacitance together can leave ideal response, normalized accuracy and source work unchanged while changing the readout's absolute voltage scales. Thus an ideal frontier cannot by itself establish physical feasibility or readout cost; absolute component and interface constraints matter.

An illustrative capacitive and constant-current loading model now shows how a readout can alter RC response, variance and input-source work before decoding. Its parameters are hypothetical, and the constant-bias approximation is not valid beyond its operating assumptions; the calculation does not predict a commercial comparator's connected behavior.

For that model, the stationary energy balance now separates input-source work, signed load-interface transfer and resistor-bath heat. A hypothetical DC-bias example shows why the source term cannot simply be identified with total dissipation or added to a separate readout cost without checking for double counting.

For fixed resistance and signal amplitude, added ideal input capacitance can initially improve current-target affine accuracy by reducing thermal voltage noise, but eventually worsens it by slowing the circuit. The exact optimum and the signal-work trade-off are derived for this restricted family; neither applies automatically to an optimized complete readout.

Eliminating capacitance gives an explicit feasibility interval for a specified affine-accuracy requirement and mean signal-work budget. This is a concrete example of deriving a design decision from a physical model, while keeping the restricted accounting boundary visible.

The equal-work comparison at fixed response rate now has a complete affine-RC versus binary-memory ordering: below a response-ratio threshold the RC score always wins, while above it exactly one ordering reversal occurs as the ideal work budget increases. This depends on the common telegraph task, fixed rate, stipulated decoders and partial work boundary; it is not a physical channel or implementation-energy ordering.

At a fixed positive modeled work rate, the same restricted comparison has exactly one ordering reversal as the shared response rate changes. Its implicit crossover equation makes explicit how the ideal work budget and physical timescale ratio jointly determine the decision; it does not compare each substrate at its own optimized rate.

For the current target, allowing each ideal architecture all positive rates changes that question: the binary-memory capacity supremum strictly exceeds the affine-RC supremum at every positive budget. Neither supremum is attained at a finite rate, so this does not establish a practical design winner; speed, switching and decoding constraints matter.

The current-target comparison now extends to an unrestricted nonlinear single-voltage decoder at **all** rates: a coupling and KL bound imply a uniform gap below the ideal binary-memory supremum at the same mean input-source-work budget. Some finite-rate memory therefore exceeds every RC design in this unrestricted-rate ideal family. This is a conditional model result, not a full-device comparison; its source, observation and control costs remain incomplete and prior art has not been exhausted.

The same bound supplies an explicit finite-rate certificate for one RC rate and one memory rate at equal modeled work, even without numerically solving the RC posterior. It remains a sufficient condition, so failure of the certificate does not establish the reverse ordering.

The information step has been separated from the circuit calculation: for any fair binary target, its unrestricted squared-error capacity is half a triangular discrimination and is bounded by a convex function of Jeffreys divergence. This is standard divergence mathematics; the cited prior art discusses related tight bounds. Physical work enters only through additional, model-specific estimates.

For a declared box of absolute component ranges, the comparison now derives the feasible coupling interval and restricted budget optimum. An explicitly hypothetical range excludes a previously considered ideal budget, illustrating dependence on design assumptions rather than establishing a device ranking.

The target-correlation argument now gives a necessary output-switch-rate condition for any adapted stationary fair binary readout driven by the autonomous telegraph process. It is a task-dependent timing constraint, not an energy bound; a physical mechanism is needed to connect switching to work.

Optimizing the freely chosen history window produces a unique scalar equation for the strongest bound of that form. The resulting numbers remain necessary conditions, not an optimization over all physical readouts.

A subsequent stationarity argument gives a stronger rate-only condition, J ≥ c/[2(h+1/r)], for a fair binary readout to achieve target correlation c. It improves the two illustrative requirements while retaining the earlier threshold-crossing bound for situations where a direct crossing probability is known. Neither rate bound gives a work cost or a sufficient design condition.

In the ideal direct-memory family, increasing coupling improves the task score while reducing the mean memory-flip rate and increasing modeled signal work. This explicit counterexample shows that a switching-rate requirement is not itself an energy requirement; it depends on the chosen physical transition and work model.

The same family now has an explicit feasibility test for simultaneous accuracy, mean memory-switching and modeled-work constraints. A worked example shows how the constraints combine; it remains a fixed-architecture ideal model and excludes physical controller and readout costs.

The benchmark check now also verifies the memory flip-rate identity against the exact four-state stationary distribution and checks the numerical joint-constraint example. This tests the stated model algebra, not physical switching or power measurements.

The shared benchmark now treats an uncertain target horizon using one fixed decoder and a minimax MSE criterion. For the stated telegraph models, the worst horizon on a bounded interval occurs at an endpoint; an example shows that covering a range can require more modeled work than a single known horizon. No complete physical resource claim follows.

For an independently randomized horizon, the same note distinguishes average performance when the horizon is hidden from the performance when it is revealed. The gap is governed by the variance of the horizon-dependent response; access to this side information is idealized and its costs are not included.

For prediction of the future autonomous telegraph signal, the shared baseline derives an exact model-wide factor exp(−2ru) relating future and current MSE capacities for any causal observation. Under unchanged feasible protocols and costs, the ranking is therefore unchanged by prediction horizon. This does not apply automatically to non-Markov inputs, feedback or horizon-dependent resource costs.

A four-phase counterexample now shows why binary-valued does not imply Markov: the current sign's run age changes its near-future transition probability. It establishes a possible role for history in prediction without asserting that the present physical benchmark extracts that history or that doing so is free.

The four-phase example now also quantifies the ideal predictive gain from knowing exact run age. For a selected future horizon, current sign alone has zero capacity while sign plus age has a small positive capacity. This is a task and information-access result, not a modeled hardware advantage.

The matched-response benchmark now extends its affine task scores and ideal mean-work matching to stationary sign-symmetric binary inputs with finite jump activity, including non-Markov inputs. For fixed device parameters and input law, the affine ordering is the same for every input-derived target with nonzero correlation with the filtered signal. That invariance exposes a limitation of the restricted architecture, not a universal claim about task-independent suitability.

The two matched devices have now been evaluated on the four-phase input for a future-prediction target. The filtered states can carry predictive information when current sign alone does not, with the sign of the optimal coefficient reversing at the selected horizon. The example uses ideal matched work and does not compare complete physical implementations.

An independent eight-state stationary enumeration checks the four-phase memory's current covariance and selected future-prediction values. It does not establish the accuracy of a physical input or memory model.

At the same specified ideal-work budget and response rate, changing the signal from telegraph to a particular four-phase process reverses the two models' affine current-estimation ordering. This illustrates dependence on input dynamics; it is not an unrestricted-decoder or complete-device ranking.

The common framework now connects physical modeling, abstraction and design to the actual notes and states where their assumptions have not yet been bridged. Further general abstraction work is deferred unless a physical comparison needs it; the priority is obtaining defensible input, observation, controller and reuse boundaries.
