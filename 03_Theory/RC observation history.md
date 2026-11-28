# RC memory: one observation versus two

**Question:** Does the one-sample readout restriction affect the thermal RC model's one-step memory result? Yes. The calculation below is a standard linear-estimation example, not a novelty claim or a physical measurement.

## Assumptions

Use the [stationary thermal RC model](RC%20thermal%20fluctuations.md): y_n = x_n + z_n, x_n = a x_{n−1} + (1−a)u_n, with 0 < a < 1. The inputs u_n are i.i.d., zero mean, variance σ² > 0. Thermal noise z_n is independent of inputs, has variance k_B T/C and lag-one covariance a k_B T/C. Define η = k_B T/(Cσ²). Observations are exact samples of the noisy capacitor voltage and do not load the circuit. No independent instrument noise is added.

The task is to estimate u_{n−1} by a linear readout and minimize population mean squared error, normalized by σ². Compare (i) one sample y_n and (ii) the pair (y_{n−1},y_n). The second observation is an additional resource: storing or reading it can have a cost that this model omits.

## One sample

From the previous calculation, the normalized improvement over the zero estimator is

    C_one = a²(1−a²) (1−a)/[(1−a)+η(1+a)].

## Two samples

Let V = Var(y_n) = σ²[(1−a)/(1+a)+η]. The lag-one covariance is Cov(y_n,y_{n−1}) = aV. For the target U = u_{n−1},

    Cov(U, y_{n−1}) = (1−a)σ²,
    Cov(U, y_n)     = a(1−a)σ².

Consequently, the covariance matrix and target covariance vector are

    Σ_y = V [[1,a],[a,1]],       c = (1−a)σ² [1,a]ᵀ,

where observations are ordered (y_{n−1}, y_n). Since |a| < 1 and V > 0, Σ_y is invertible. The least-squares coefficients are Σ_y⁻¹c = [(1−a)σ²/V, 0]ᵀ. Therefore

    C_two = (1−a²) (1−a)/[(1−a)+η(1+a)]
          = C_one/a².

Thus C_two > C_one for 0 < a < 1. The corresponding normalized errors are 1−C_two and 1−C_one.

## Interpretation

The improvement comes from having access to the earlier sample, taken immediately after u_{n−1} was applied. Once y_{n−1} is available, the later sample adds no further **linear** predictive value for this target under these assumptions: y_n = a y_{n−1} + (1−a)u_n + ε_n, where the new input and thermal innovation are uncorrelated with the target and previous sample. This does not say that later samples never help under different noise, input, readout or feedback models.

The two comparisons use different observation resources. The result is not a free improvement in physical efficiency: real sampling, analog memory, timing and readout may consume energy and add noise. To compare complete implementations, specify how the earlier sample is accessed and include the associated costs. Nor does the calculation imply that a causal system can access y_{n−1} without storing or delivering it.

## Next step

Specify an observation protocol and a concrete analytical cost model for acquiring or retaining samples before discussing a task–energy frontier. Check primary literature on measurement and information thermodynamics; avoid inventing a universal measurement-energy formula.

**Protocol clarification:** The zero coefficient on y_n means the optimal two-sample linear estimator is the same as an estimator using y_{n−1} alone. At time n, accessing that value requires an earlier observation and retention. The [protocol-cost note](RC%20observation%20protocol%20costs.md) compares those alternatives without asserting an inherent energy price per observation.
