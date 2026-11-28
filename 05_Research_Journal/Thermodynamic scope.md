# Thermodynamic scope of the RC example

**Status:** Initial source comparison. [Wolpert et al. (2024)](../01_Literature/Wolpert%20et%20al%202024.md) is a perspective and does not directly establish the thermodynamics of our analog task. Further primary sources and model-specific derivations are necessary.

The [budgeted RC example](../03_Theory/RC%20source-work%20budget.md) answers a restricted mathematical question: how well can one sampled voltage estimate one delayed input, under a bound on expected signed work delivered by an ideal input source? Its result depends on the specified input distribution, stationary thermal model, readout, and permitted component values.

It does not yet answer how much total heat is dissipated, how much work is needed to generate inputs or read outputs, or what a physical implementation must consume over its full lifecycle. The equilibrium variance k_B T/C is not itself a work or heat cost. A complete analysis would identify the system, source and thermal reservoir; choose sign conventions and a stochastic dynamics; define work and heat along trajectories; include initialization and measurement where relevant; and distinguish expected values from pathwise and tail guarantees.

The broad lesson of Wolpert et al. is that constraints and physical implementation can add costs beyond simplified entropy-change bounds. That is established research motivation, not evidence of a novel gap. The article does not directly validate the RC model, and no Landauer-style bit-erasure claim is made for this continuous-valued task.

## Next step

Study a primary stochastic-thermodynamic treatment of driven RC circuits. Use it to write a first-law accounting for a specified finite protocol and boundary, or explicitly record why its assumptions do not match our idealized task. Compare a noise-free limiting case against the existing source-work derivation before making any claim about total dissipation.

## Follow-up: finite first-law check

The [finite-interval calculation](../03_Theory/RC%20finite%20interval%20energy.md) defines source work, stored-energy change and bath heat for a restricted one-source, one-bath boundary. Under a specified stationary workload, mean work equals mean heat because mean stored energy is unchanged. This is not pathwise equality or a total-system energy result. [Freitas et al.](../01_Literature/Freitas%20et%20al%202020.md) provide a primary treatment of the more general stochastic-circuit setting.

## Follow-up: observations are resources

The [two-sample RC analysis](../03_Theory/RC%20observation%20history.md) shows that access to an earlier observation improves the one-step task in the specific linear model. It also exposes a missing boundary: acquiring and storing observations can have physical costs. No universal measurement-energy formula is assumed.

## Follow-up: measurement and retention

The [observation-protocol note](../03_Theory/RC%20observation%20protocol%20costs.md) separates the benefit of the earlier sample from the cost of retaining it. [Sagawa and Ueda (2009)](../01_Literature/Sagawa%20and%20Ueda%202009.md) show why measurement and reset costs depend on the memory and protocol; their results do not assign a universal cost to the ideal analog observation used here.

A further calculation in the [protocol-cost note](../03_Theory/RC%20observation%20protocol%20costs.md) adds stipulated independent retention noise. The earlier sample is no longer always more accurate: a simple threshold compares its added noise variance with the stationary sampled-voltage variance. It remains a model comparison, not a measured device result.

## Follow-up: finite acquisition and hold

The [physical observation model](../03_Theory/RC%20physical%20observation%20model.md) includes a switch resistance and a leakage resistor present during both stages. It derives finite settling, thermal innovations, a restricted task estimate and acquisition source work. It assumes the voltage being sampled is held constant by an ideal source, so the cost and mechanism of obtaining that held voltage remain unresolved; the model is not a complete early-versus-late physical comparison.

## Follow-up: task-space comparison

The [linear capability note](../03_Theory/Computational%20capability%20operators.md) captures mixed-task performance and explicitly shows how an additional noisy observation can improve the RC estimate. It is a standard population projection calculation, not an originality claim. It keeps observation costs outside the matrix, so a physical resource comparison remains open. The author attribution in the sample-and-hold source note was also corrected against the arXiv record.

## Follow-up: a different physical substrate

[Govern and ten Wolde's sensing model](../01_Literature/Govern%20and%20ten%20Wolde%202014.md) already connects physical kinetics, sensing accuracy and multiple resources in a chemical network. The comparison identifies a strong precedent, not evidence of a new universal principle. The task and resource boundaries differ from the RC example; a meaningful mathematical comparison needs a common input, target, horizon and loss. The paper's supplement and empirical application have not been audited.

The [shared temporal baseline](../03_Theory/Shared%20temporal%20estimation%20baseline.md) now specifies such a task and derives the performance and unique time constant optimum of a simple noisy exponential filter. It is an abstract calculation: deriving the matching parameters and costs of either physical implementation remains future work.

For an ideal RC implementation, the same note now identifies τ = RC, D = k_B T R and a restricted mean source-power expression. Changing a physical parameter can change more than the abstract response time; the fixed-D optimum is therefore not a general physical optimum. Measurement, input generation and the chemical mapping remain open.

The [two-state chemical note](../03_Theory/Two-state%20chemical%20sensing%20baseline.md) derives an approximate mapping to the same filter from reaction propensities. It exposes a real consistency limit: an affine rate driven by an unbounded Gaussian input can become negative, so this is a local approximation rather than a globally defined exact chemical model. Switching activity is not chemical work, and the physical energy comparison remains open.

The [bounded-input comparison](../03_Theory/Exact%20bounded-input%20chemical%20comparison.md) removes that rate inconsistency for a single molecule and derives its exact stationary estimation performance. The same bounded signal has the exponential covariance needed for the RC linear-estimation formula. The comparison still excludes input generation and observation costs and does not establish a shared physical resource budget.

The same bounded-input note now gives exact second-moment equations for any finite number of molecules sharing the input. A conditional-variance decomposition separates finite-population fluctuations from variation caused by the shared input history. It does not assign an energy price to molecular copies or switching.

The [driven energy-level note](../03_Theory/Molecular%20switch%20driven%20energy%20levels.md) now supplies one explicit single-bath implementation and its mean input-work rate. This resolves the accounting only inside that idealized boundary: the autonomous controller, measurement and any chemical reservoirs remain external, so it is not a universal cost of molecular sensing.

For fixed kinetics, the driven energy-level note also derives a discrete accuracy–work frontier as molecular count varies. The example exhibits diminishing returns and a nonzero error limit as count and modeled work grow. This is not an optimum over all molecular sensors and excludes input-controller and readout costs.

The [restricted cross-substrate comparison](../03_Theory/Restricted%20cross-substrate%20work%20comparison.md) places that molecular family next to an RC family with fixed resistance and variable capacitance, on a shared input and loss. It derives each budget optimum within its own limited design space. The work boundaries and interfaces still differ, so no conclusion about full-device superiority is supported.

The [stationary master-equation experiment](../04_Experiments/Molecular%20stationary%20check.md) checks four finite population cases in exact arithmetic and compares linear and optimal current-count decoders. For the selected parameters the nonlinear decoder improves the N > 1 results slightly; this is a model-specific calculation, not empirical validation or a general bound.

A second parameter choice in the same experiment gives a larger decoding gap, about 0.053 in normalized capacity. The exact projection identity explains why nonlinear current-count estimation is at least as good as linear estimation, while the example cautions against generalizing the size of the gap.

A separate [history experiment](../04_Experiments/Molecular%20observation%20history.md) finds that retaining one earlier molecule state improves current-input estimation for a specified lag and parameter set. This adds an information-access comparison; the memory and observation costs are still excluded.

Additional lag checks show that the gain depends on observation timing. For this irreducible finite-state example it tends to zero at both zero and infinite lag, so the positive gain at an intermediate lag implies at least one finite maximum. The repository README now reflects the user's authorization for computational checks.

The [noisy-retention note](../03_Theory/Noisy%20molecular%20observation%20retention.md) proves that independently flipping the stored molecular observation can only decrease its decision value as the flip probability grows from 0 to 1/2. The numerical example quantifies the effect, but the binary channel is stipulated: no energy or physical memory mechanism has yet been derived.

The [two-state memory note](../03_Theory/Two-state%20memory%20retention.md) derives that channel from symmetric stochastic flips during the hold stage. It leaves the initial copy and the memory's reuse unspecified; its constant transition rate is a model parameter, not a derived engineering cost.

The [conditional-copy thought experiment](../03_Theory/Ideal%20conditional%20memory%20copy.md) specifies a memory initial state and an ideal quasistatic bias–quench protocol, producing a model-specific copy work and error. The controller must already know and hold the sensor state, and the quasistatic operation takes time; the calculation therefore does not complete a finite-time measurement cycle or resolve controller and reuse costs.

Its work can be decomposed into mutual information and a nonuniform-memory term under the specified initial equilibrium. This identifies why information alone does not equal work in this protocol when the copied source is biased; it does not establish a universal measurement cost.

The [finite-time copy note](../03_Theory/Finite-time%20conditional%20memory%20copy.md) gives an exactly solvable two-quench protocol with a fixed source bit. It makes finite duration and its model-specific error floor explicit, and records directly relevant prior work on optimal finite-time copying. The source must still be supplied and held externally, so coupling the copy to an evolving sensor remains unresolved.

The [evolving-sensor model](../03_Theory/Evolving%20sensor%20and%20driven%20memory.md) removes the frozen-sensor assumption using an eight-state Markov chain. Exact stationary enumeration finds a gain from the driven memory for one parameter set. Maintaining unchanged sensor rates while the memory energy depends on the sensor requires an ideal one-way driver in the stated accounting; a fully autonomous physical mechanism and full cost remain open.

The same model now varies the memory's relaxation rate. In this specific current-input task, with the current sensor also available, added memory information vanishes in the slow and fast limits; the positive intermediate gain implies a finite optimum within that family. The numerical work estimates retain the ideal-driver boundary and do not define a full-device optimum.

The [common model specification](../02_Concepts/Common%20computational%20framework.md) and [incremental capability note](../03_Theory/Incremental%20computational%20capability.md) consolidate the models and separate linear from unrestricted decoding. The sensor–memory example uses optimal conditional means; its approximately 8.76% relative capacity increase is only about a 0.1486% reduction in baseline normalized MSE.

[Hartich et al.](../01_Literature/Hartich%20et%20al%202016.md) already study receptor memory, a finite optimal memory timescale in a Langevin example, and thermodynamic efficiency. Their sensory capacity is a ratio of information rates, not our MSE reconstruction score. This is strong prior art, and no equivalence between these measures or novelty of the timescale effect is established.

The [one-way thermodynamic boundary](../03_Theory/One-way%20sensor%20memory%20thermodynamic%20boundary.md) assigns energies and work to the resolved sensor and memory transitions without requiring sensor back-action. It also accounts for signal work omitted from the interaction-only boundary. The signal and actuators remain external; a complete autonomous entropy-production calculation is not established.

The evolving-sensor note now includes a stationary-generator argument for both memory-speed limits. It distinguishes the slow positive-rate limit from setting the rate exactly to zero, where stationary distributions are not unique. The argument is specific to an autonomous irreducible input–sensor chain and the stated positive conditional memory rates.
