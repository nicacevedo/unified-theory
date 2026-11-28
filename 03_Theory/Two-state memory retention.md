# A minimal physical retention model

**Question:** Can the stipulated binary retention noise in the [molecular observation note](Noisy%20molecular%20observation%20retention.md) arise from an explicit stochastic memory? A symmetric two-state memory gives a simple hold-stage model. It does not yet describe a complete measurement or reuse cycle.

## Hold dynamics and resulting error

Assume that at time t−h an idealized copy has already set a separate memory bit M to the sensor state A = P(t−h). After copying, the memory switches 0 ↔ 1 with equal constant rate κ ≥ 0 and is dynamically independent of the sensor and its input. The output at time t is R = M(t). For κ > 0 the probability e(s) that the memory has flipped relative to its initial state obeys

    de/ds = κ(1−e) − κe,    e(0) = 0,
    ε(h) = [1−exp(−2κh)]/2.

The same result holds by continuity for κ = 0, where ε = 0. The bit can flip more than once; ε is the probability of an odd number of transitions, not the probability that any transition occurred. Because the rates are symmetric and independent of the sensor, the final bit is exactly the independent binary-symmetric channel assumed in the earlier note.

This is an ideal coarse-grained model of a metastable bit. Equal state energies and a single equilibrium bath are consistent with equal forward and backward rates, but κ is a stipulated effective rate; it is not derived from a particular energy barrier or electronic circuit. [Freitas, Proesmans and Esposito (2022)](https://doi.org/10.1103/PhysRevE.105.034107) analyze error and thermodynamic effects in a specific nonequilibrium electronic memory. Their quantitative results do not follow from this simple model; only their abstract and model description have been checked here.

## Effect on the sensing task

For fixed h, increasing κ increases ε toward 1/2, so the noisy-retention ordering implies that achievable current-input estimation accuracy cannot increase. The same argument does not compare different h directly: changing h also changes how informative the earlier sensor state is about the current input.

For the numerical sensor example in the preceding note, setting κ = 0.2 per unit time yields the following values from `python3 04_Experiments/molecular_retention.py`:

| h | Memory flip probability | Capacity using retained and current states |
| --- | ---: | ---: |
| 0.1 | 0.019605280 | 0.020226710 |
| 0.5 | 0.090634623 | 0.019435568 |
| 1 | 0.164839977 | 0.017142398 |
| 2 | 0.275335518 | 0.016673401 |

The current-state-only capacity is 0.016666667. These are numerical predictions for one ideal model, not measured reliability, an optimal schedule, or a general physical bound.

## Boundary and next question

The assumed perfect copy creates sensor–memory correlation without specifying how it is established. The model also excludes initial preparation, switching or barrier control, memory readout, reset and any back-action. Equal energy levels do not determine the full cost of making and maintaining a reliable copy. No universal work per bit or per flip follows here. A meaningful resource frontier needs a declared physical copy and reuse protocol, including a joint distribution before copying; if a mechanism cannot be specified from available evidence, the uncertainty should stay explicit rather than be filled by a generic Landauer charge.
