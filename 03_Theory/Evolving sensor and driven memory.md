# An evolving sensor and a continuously driven memory

**Question:** Can a memory carry useful information about a changing molecular sensor without assuming the sensor is frozen during a slow copy? This model supplies a restricted answer while exposing the cost of the ideal one-way coupling.

## Joint model

The input U ∈ {−1,+1} switches symmetrically at rate 1. The sensor P ∈ {0,1} switches from 0 to 1 at rate 1 + U/2, and from 1 to 0 at rate 1. As in the [bounded-input comparison](Exact%20bounded-input%20chemical%20comparison.md), U is autonomous and sensor rates are unaffected by the memory.

Add a memory M ∈ {0,1}. While it differs from P it flips at rate 9/5; while it agrees it flips at rate 1/5. Its total relaxation rate for a frozen P is 2, with equilibrium mismatch probability 1/10. The input, sensor and memory jumps form an eight-state continuous-time Markov chain. M continuously tracks the *changing* sensor; it is not a stored snapshot taken at a specified time.

The estimation task is the same current U and normalized mean-square error as before. The decoder receives either P alone or the current pair (P,M), and may use any function of its observations. Observation and decoder costs are excluded. Although M is only a single bit, it reflects past sensor states through its finite relaxation time.

## A declared interaction-energy boundary

For one possible interpretation, take a single memory bath at T > 0 and an interaction energy E_int = Δ·1{P ≠ M}, with Δ = k_B T log 9. At frozen P, the memory's rate ratio 9 satisfies local detailed balance for this energy gap.

The sensor's stipulated flip rates, however, do **not** depend on M. Changing P changes E_int while leaving those rates unchanged. For accounting, explicitly assign the resulting interaction-energy change to an ideal external driver whenever P flips. This is an imposed one-way controller, not evidence of a self-contained passive chemical device. The driver must sense P and update the memory's energy landscape; its internal operation, input generation and sensor driving costs are outside the boundary. A fully autonomous interaction would need thermodynamically consistent sensor transition channels, energy sources and possible back-action.

One-way reduced dynamics do not by themselves require back-action to be physically consistent. The [explicit boundary note](One-way%20sensor%20memory%20thermodynamic%20boundary.md) gives a channel-wise externally driven assignment and includes the additional signal work; a catalytic or driven autonomous realization remains a separate question.

Under this stated boundary, if w_P(U,P) denotes the sensor's flip rate, the mean switching work rate assigned to the ideal driver is

    P_int = Δ E[w_P(U,P) (1 − 2·1{P ≠ M})].

This follows because a sensor flip changes matching into mismatching, or vice versa, while M stays fixed. At stationarity the mean interaction energy is constant; with only the stipulated thermal memory flips and driver-induced energy changes in this boundary, mean heat transferred to the memory bath equals this mean work rate. This says nothing about heat or work in the rest of the implementation.

## Exact stationary calculation

Run `python3 04_Experiments/coupled_sensor_memory.py`. It constructs and solves the full stationary master equation using exact rational arithmetic, checks all eight balance equations and then evaluates the stated estimators. The logarithm in the work expression is evaluated in floating point. For these parameters:

- Current sensor alone: capacity 0.016666667.
- Current sensor and driven memory: capacity 0.018127547.
- Sensor–memory mismatch probability: 0.294499151.
- Assigned interaction-driving work rate: approximately 0.854716630 k_B T per unit time.

The dynamic mismatch is not the frozen-sensor equilibrium error 0.1: the sensor changes while the memory relaxes. The extra observation improves accuracy in this example, but the assigned driver work, the memory itself, and the omitted observation and controller costs matter when comparing designs. The calculation does not show an optimal memory, a complete physical energy cost, or an advantage over the RC device.

## How the memory speed changes the result

Now let λ > 0 be the memory's total relaxation rate, with flip rates λ/10 when matching and 9λ/10 when mismatching. Keep the input, sensor, temperature and interaction gap fixed. The script evaluates several λ values with exact stationary probabilities; the reported work uses the same ideal-driver boundary.

| λ | Capacity gain from M | Assigned work rate / k_B T |
| ---: | ---: | ---: |
| 0.2 | 0.000087859 | 0.158714443 |
| 1 | 0.000862816 | 0.574073474 |
| 2 | 0.001460880 | 0.854716630 |
| 10 | 0.001082463 | 1.414043219 |
| 100 | 0.000038362 | 1.666713828 |

The table is a sample, not a determination of the maximizing λ or a claim that work is always monotonic. In the very slow limit λ → 0⁺, the memory becomes independent of the current input and sensor: between rare memory flips, the autonomous input–sensor chain mixes. In the fast limit λ → ∞, the memory reaches its conditional equilibrium given the current sensor; conditional on P it carries no further information about U. Thus the gain tends to zero at both ends. These limiting statements follow from the stationary equations of this finite chain: the slow-limit stationary equations make the input–sensor conditional distributions equal to their unique stationary distribution; the fast-limit equations enforce the unique memory equilibrium conditional on P. Continuity for λ > 0 and the positive gain at λ = 2 imply at least one finite positive maximizer. We have not established its location or uniqueness.

The distinction is operational: in this task the current sensor is also observed, so a very fast memory mostly duplicates it, whereas a very slow memory is stale. The result need not hold if the current sensor is unavailable, the task changes, or other memory dynamics are allowed. The observed intermediate optimum is not a general optimal-computing principle.

### Stationary-limit argument

Let s = (U,P), let Q₀ be the irreducible generator of s acting independently at each fixed M, and let Q₁ flip M conditional on P with rates 1/10 and 9/10. The full generator is Q(λ) = Q₀ + λQ₁. For every λ > 0 it has a unique stationary distribution π_λ, and its s-marginal is the unique stationary distribution μ of Q₀ because memory does not affect s.

As λ → 0⁺, every convergent subsequence of π_λ satisfies πQ₀ = 0. Irreducibility of Q₀ makes each memory block proportional to μ, so π(s,m) = μ(s)v(m). The stationary balance of memory flips, divided by λ before taking the limit, uniquely fixes v(1) = 1/10 + (4/5)μ(P=1). Thus all subsequences have the same limit: M is independent of the current s. At λ = 0 itself there are multiple stationary distributions, so this limit must not be replaced by an arbitrary stationary distribution of Q(0).

As λ → ∞, divide the stationary equation by λ. Every limit satisfies πQ₁ = 0: conditional on each fixed s, the unique memory equilibrium has probability 9/10 of matching P. Since the s-marginal is always μ, the limit is uniquely μ(s)ν(m | P). Consequently U and M are conditionally independent given P. In both limits the posterior E[U | P,M] equals E[U | P], so the incremental unrestricted squared-error capacity tends to zero. The limits use strictly positive transition rates in Q₁ and irreducibility of the autonomous input–sensor chain; changing those assumptions can invalidate them.

## Relationship to prior work

[Ouldridge, Govern and ten Wolde (2017)](https://doi.org/10.1103/PhysRevX.7.021004) analyze the thermodynamics of computational copying in biochemical systems, including persistent correlations and energy dissipation. We checked the abstract and source description, not the full derivations or exact relationship to this example. The present construction is a small illustrative Markov model, not a claimed new copying principle.
