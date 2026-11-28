# Binary estimation and instantaneous mutual information

**Question:** Can an information measure be compared with the normalized estimation score used in the sensor examples? For a fair binary target there is a simple relationship, but it concerns instantaneous mutual information, not Hartich et al.'s sensory-capacity ratio.

## Exact expressions

Let Z ∈ {−1,+1} be a fair target and O any observation. Define m(O) = E[Z | O]. With an unrestricted decoder and squared-error loss, Var(Z) = 1 and the normalized reconstruction capacity is

    C_MSE = E[m(O)²].

Using natural logarithms, instantaneous mutual information is

    I(Z;O) = E[f(m(O))],
    f(m) = [(1+m)log(1+m) + (1−m)log(1−m)]/2,

where 0 log 0 = 0. This follows from the posterior probabilities P(Z=±1 | O) = (1±m)/2 and the fair prior.

For |m| ≤ 1,

    m²/2 ≤ f(m) ≤ (log 2)m²,
    C_MSE/2 ≤ I(Z;O) ≤ (log 2) C_MSE.

To see this, expand f(m) = Σ_{n≥1} m^{2n}/[2n(2n−1)] for |m| < 1 and extend by continuity to the endpoints. The first term gives the lower bound; all coefficients are nonnegative and sum to log 2, giving the upper bound. These two-sided bounds require a fair binary target and optimal unrestricted squared-error decoding. Since optimal linear capacity cannot exceed unrestricted capacity, the lower bound I ≥ C_linear/2 also holds. The corresponding upper bound in terms of C_linear need not hold for arbitrary observations.

## Different rankings are possible

For a binary symmetric channel that flips Z with probability 0.1, m = ±0.8, so C_MSE = 0.64 and I = log 2 − H_b(0.1) ≈ 0.3681 nats. For a channel that reveals Z with probability 0.6 and otherwise outputs a distinct erasure symbol, m is ±1 or 0, so C_MSE = 0.6 and I = 0.6 log 2 ≈ 0.4159 nats. The first has better squared-error capacity while the second has larger mutual information. The channels, decoders and prior are fully specified; neither ranking implies a physical resource comparison.

This standard probability example demonstrates that a scalar MSE score does not determine instantaneous mutual information or its ranking across arbitrary channels. It does **not** establish any ranking of Hartich et al.'s sensory capacity, which is a ratio of information rates involving a trajectory. Their rate quantities require additional definitions and calculations; see the [literature note](../01_Literature/Hartich%20et%20al%202016.md).

As a check on the existing sensor–memory example at λ = 2, `python3 04_Experiments/coupled_sensor_memory.py` computes I(U;P,M) ≈ 0.009100386 nats and unrestricted C_MSE ≈ 0.018127547. The information lies between C_MSE/2 and (log 2)C_MSE as expected. State probabilities are exact rational solutions; logarithms are evaluated in floating point. This is instantaneous mutual information, not an evaluation of sensory capacity.

Special channels can have stronger relations: [Guo, Shamai and Verdú (2005)](https://arxiv.org/abs/cs/0412108) derive an information–MMSE identity for additive Gaussian noise channels under their assumptions. That result does not turn the two scores above into interchangeable measures for arbitrary physical models.

## A task-specific bound from statistical distinguishability

Let P₊ and P₋ be the observation laws conditional on Z = +1 and Z = −1, with densities p₊ and p₋ relative to a common dominating measure. Define their triangular discrimination and Jeffreys divergence using natural logarithms:

    Δ = ∫ (p₊−p₋)²/(p₊+p₋),
    J = D(P₊ || P₋) + D(P₋ || P₊).

Use zero for a zero-over-zero integrand; J may be infinite. For the fair target, m = (p₊−p₋)/(p₊+p₋), so C_MSE = Δ/2. If J is finite, direct substitution gives J = 4 E[m atanh(m)]. With F(v) = √v atanh(√v), the nonnegative power series of F is strictly convex and Jensen's inequality yields the tight bound

    J ≥ 4 F(C_MSE) = 4√C_MSE atanh(√C_MSE).

The inequality is also valid in the extended sense when J is infinite. For every prescribed 0 ≤ C_MSE < 1, a binary symmetric channel with posterior means ±√C_MSE attains equality. This converts a bound on statistical distinguishability into a bound on a specific estimation task; it does not make MSE and divergence interchangeable or identify J with thermodynamic entropy production or physical work. Related tight bounds between symmetric divergences and triangular discrimination have been studied by [Nishiyama (2022)](https://arxiv.org/abs/2210.09571); the calculation here makes the target prior and normalization explicit and claims no novelty.

The [RC–memory comparison](Restricted%20cross-substrate%20work%20comparison.md#a-nonlinear-bound-over-all-response-rates) applies this standard form after deriving a model-specific J bound from coupled input histories and Gaussian thermal noise. The physical assumptions enter that J bound; the inequality itself is substrate-independent.
