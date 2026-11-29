# Common objects for the existing case studies

This is working notation for comparing declared models, not a new universal definition of physical computation. A model must specify a physical state space X, its evolution law K including the input coupling, an observation interface O, an admissible protocol set Π, and resource functionals R. The task τ separately specifies the input law, target and time horizon, permitted decoder and loss. These objects are interdependent: a protocol may alter K, O and R, and an observation may change the system. Initial conditions, stochastic assumptions and time or ensemble averaging must be stated.

For fixed model, task and accounting boundary, an achievable set is

    V = { (Lτ(π), Rτ(π)) : π ∈ Π }.

For a random resource, specify whether R is an expectation, worst case, or another risk measure. Pareto comparisons require common loss, resource units, time horizon and boundaries; unspecified costs cannot be treated as zero without labeling the idealization. This is familiar decision and co-design structure; the notation alone does not establish a new theory.

The [RC baseline](../03_Theory/Shared%20temporal%20estimation%20baseline.md) uses a continuous voltage, driven stochastic relaxation and ideal voltage observation. Its restricted resource is mean signed electrical source work. The [sensor–memory model](../03_Theory/Evolving%20sensor%20and%20driven%20memory.md) uses a finite jump state and ideal state readout; its separately modeled resource is mean work attributed to a one-way driver. Their reported work boundaries, observables and sometimes target tasks differ. A [restricted common-input comparison](../03_Theory/Restricted%20cross-substrate%20work%20comparison.md) exists, but is not a comparison of complete implementations.

An optimum is always relative to an admissible set: parameter selection within one fixed architecture; architectural choice within an explicitly stated family; or a cross-substrate comparison within a stated collection of mechanisms. These are scopes, not automatic global rankings. The feasible set can be empty, an infimum need not be attained, and adding an option does not guarantee its benefits exceed its resource cost. The current project has restricted parameter optima and examples of architectural comparisons, not a demonstrated optimum over physical paradigms.

## Connecting the existing results

Three questions help organize the work without implying that research always proceeds in a single direction:

1. **Physical model:** What dynamics, fluctuations and resource transfers follow from a specified mechanism and boundary? The [delayed-input benchmark](../03_Theory/Shared%20temporal%20estimation%20baseline.md#common-delayed-binary-input-benchmark) derives responses and noise for two idealized mechanisms.
2. **Abstraction:** Which properties must a representation preserve for the intended downstream decision? The [one-step joint-law result](../03_Theory/Joint%20behavior%20resource%20abstraction.md) preserves bounded events under a specified interface; the [sequential result](../03_Theory/Sequential%20behavior%20resource%20abstraction.md) requires conditional history bounds. Neither gives physical error estimates automatically.
3. **Design decision:** Which admissible implementation best meets the task under declared resource constraints? The [restricted work comparison](../03_Theory/Restricted%20cross-substrate%20work%20comparison.md#delayed-binary-task-a-matched-ideal-work-comparison) derives two idealized fixed-rate frontiers and states what remains excluded. The [approximate-region result](../03_Theory/Approximate%20achievable%20regions.md) gives budget-slack guarantees only when its protocol correspondence and bounded-cost assumptions are verified.

The layers interact: a design task determines what an abstraction must retain, while a physical model determines whether its hypotheses hold. Similar conditional mean dynamics are not equivalent to matching full output laws, and comparable ideal work terms are not full implementation costs. The present benchmark does not yet establish the error or cost bounds needed to apply the general abstraction guarantee to these physical designs.

## Formal refinement (Track II)

The [unified computational theory](../03_Theory/Unified%20computational%20theory.md) is now the principal formal specification: joint transcript law, achievable/upper images, task-sufficient abstractions, composition versus mixtures, and resource-aware decision guarantees. This note remains a concise entry point. The [task structure and physical interaction benchmark](../03_Theory/Task%20structure%20and%20physical%20interaction.md) instantiates it for a multi-input nonlinear task and proves a strict architecture separation under common modeled work/activity.
