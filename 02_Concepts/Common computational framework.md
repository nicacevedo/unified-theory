# Common objects for the existing case studies

This is working notation for comparing declared models, not a new universal definition of physical computation. A model must specify a physical state space X, its evolution law K including the input coupling, an observation interface O, an admissible protocol set Π, and resource functionals R. The task τ separately specifies the input law, target and time horizon, permitted decoder and loss. These objects are interdependent: a protocol may alter K, O and R, and an observation may change the system. Initial conditions, stochastic assumptions and time or ensemble averaging must be stated.

For fixed model, task and accounting boundary, an achievable set is

    V = { (Lτ(π), Rτ(π)) : π ∈ Π }.

For a random resource, specify whether R is an expectation, worst case, or another risk measure. Pareto comparisons require common loss, resource units, time horizon and boundaries; unspecified costs cannot be treated as zero without labeling the idealization. This is familiar decision and co-design structure; the notation alone does not establish a new theory.

The [RC baseline](../03_Theory/Shared%20temporal%20estimation%20baseline.md) uses a continuous voltage, driven stochastic relaxation and ideal voltage observation. Its restricted resource is mean signed electrical source work. The [sensor–memory model](../03_Theory/Evolving%20sensor%20and%20driven%20memory.md) uses a finite jump state and ideal state readout; its separately modeled resource is mean work attributed to a one-way driver. Their reported work boundaries, observables and sometimes target tasks differ. A [restricted common-input comparison](../03_Theory/Restricted%20cross-substrate%20work%20comparison.md) exists, but is not a comparison of complete implementations.

An optimum is always relative to an admissible set: parameter selection within one fixed architecture; architectural choice within an explicitly stated family; or a cross-substrate comparison within a stated collection of mechanisms. These are scopes, not automatic global rankings. The feasible set can be empty, an infimum need not be attained, and adding an option does not guarantee its benefits exceed its resource cost. The current project has restricted parameter optima and examples of architectural comparisons, not a demonstrated optimum over physical paradigms.
