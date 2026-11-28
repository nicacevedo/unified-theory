# Numerical experiment: retaining an earlier molecular observation

**Question:** Does an earlier observation help estimate the current input even when the current molecule state is known? The experiment uses the one-molecule bounded-input model, with u = r = α₀ = β = 1 and g = 1/2. The system is stationary. Compare two ideal observation protocols: current P(t) alone and the pair (P(t−1), P(t)). Both decode the current U(t) using the optimal conditional mean.

Run `python3 04_Experiments/molecular_history.py`. The script obtains the exact rational stationary distribution from `molecular_stationary.py` and calculates the joint distribution of the two observations and current input using a finite uniformization series for the four-state Markov generator. Arithmetic in the matrix exponential is floating point. It checks that the accumulated Poisson weights and transition rows differ from 1 by less than 10⁻¹²; this is a numerical consistency check, not a rigorous bound on every floating-point error.

| Information available | Normalized capacity |
| --- | ---: |
| Current molecule state | 0.016666667 |
| Current and previous state | 0.017739175 |
| Increase | 0.001072509 |

The improvement is for this lag and parameter choice. Observing both states never worsens the optimal mean-square estimate: the decoder can ignore the earlier one. Its actual improvement depends on input dynamics and the observation interval; the example does not optimize the lag or prove a general strict gain. The calculation records two snapshots, not the complete trajectory or the times of intervening jumps. Holding an observation, reading it and implementing a decoder may incur costs, which are excluded. This is a theoretical computation, not a physical experiment.

For the same parameters, the script also evaluates lags 0.1, 0.5, 2 and 5. Their gains are approximately 0.004487106, 0.004370403, 0.000033387 and 0.000000001 respectively. These few samples do not identify an optimal lag. In this finite irreducible continuous-time chain, the gain tends to zero as the lag tends to zero (the two states coincide with probability tending to one) and as it tends to infinity (the earlier state becomes independent of the current joint state). Since the gain is continuous in the lag and is positive at lag 1, at least one finite positive lag maximizes it for this model; uniqueness and its value have not been established.
