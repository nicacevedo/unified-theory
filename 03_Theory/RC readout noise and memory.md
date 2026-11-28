# RC memory with noisy readout

**Question:** How does a specified readout-noise model change the ideal circuit's task-specific memory? This note extends the [ideal RC calculation](RC%20dynamics%20capability%20and%20cost.md). It is a standard linear-estimation calculation, not a new physical law or a measured result. For the general least-squares method, see [MIT OpenCourseWare, Chapter 8](https://live.ocw.mit.edu/courses/6-011-introduction-to-communication-control-and-signal-processing-spring-2010/f3ed10bd2a49c9ec2baf3dddb5242862_MIT6_011S10_chap08.pdf), especially the additive-noise example.

## Model and accounting boundary

Keep the stationary ideal circuit and independent, zero-mean input voltages of variance σ² > 0 from the earlier note. The sampled state satisfies x_n = a x_{n−1} + (1−a)u_n, with 0 < a < 1. Suppose a non-loading readout produces one observation

    y_n = x_n + ξ_n,

where ξ_n has mean zero and variance ν² ≥ 0, is independent of the input history and circuit state, and does not feed back into the circuit. Let η = ν²/σ². The task is to estimate u_{n−k} for k ≥ 0 from **only y_n**, using a linear estimator w y_n. Minimize population expected squared error, normalized by σ².

The noise variance is a stipulated property of the readout, not a derivation of thermal noise. It is held fixed while a varies. No noise-generation, sampling, gain, readout or control energy is included. In particular, this model does not imply that physical noise stays fixed when circuit components or measurement bandwidth change.

## Derivation

The ideal state variance is σ²(1−a)/(1+a), and independence gives

    Var(y_n) = σ²[(1−a)/(1+a) + η],
    Cov(y_n,u_{n−k}) = (1−a)a^k σ².

Minimizing E[(w y_n − u_{n−k})²] over real w gives w* = Cov(y_n,u_{n−k})/Var(y_n). The normalized reduction in mean squared error, which we call C_k^noise, is therefore

    C_k^noise = (1−a)² a^(2k) / [(1−a)/(1+a) + η]
              = (1−a²)a^(2k) · (1−a)/[(1−a)+η(1+a)].

The second form separates the ideal capacity from a noise factor between 0 and 1. The minimum normalized error is 1 − C_k^noise. These are linear-estimator results; a nonlinear estimator can perform differently for non-Gaussian inputs.

When η = 0, the ideal result is recovered. For η > 0, summing over all k ≥ 0 yields

    Σ_k C_k^noise = (1−a)/[(1−a)+η(1+a)] < 1.

Thus the accessible linear memory, summed over this particular family of independent input-delay targets, is reduced by the specified readout noise. This sum is not a general measure of physical computation.

## One-step memory: the optimum shifts

For k = 1, write C_1^noise = f(a)g(a), where

    f(a) = (1−a²)a²,
    g(a) = (1−a)/[(1−a)+η(1+a)].

For η > 0, g is positive and strictly decreasing on (0,1). The ideal factor f strictly decreases for a > 1/√2 and has zero derivative at a = 1/√2. Consequently, the product is strictly decreasing at and beyond a = 1/√2. It is positive inside the interval and tends to zero at both ends, so a maximum exists in (0,1) and every maximizer lies strictly below 1/√2. When η = 0, the earlier ideal optimum a = 1/√2 is recovered.

**Intuition:** A long time constant leaves a weak sampled-state signal under these fixed input statistics. Fixed readout noise then makes that signal harder to use; the best one-step setting shifts toward less persistence in this model. This is not a universal noise–memory trade-off for all circuits or readouts.

## Energy and interpretation

Because ξ_n is introduced only after sampling and does not affect the circuit, the ideal model's expected resistor dissipation remains C σ²(1−a) joules per interval. It excludes measurement and signal-generation energy. Therefore it cannot rank complete physical implementations by energy efficiency, and changing a by varying R, C or Δ may have other physical consequences not represented here.

For a meaningful comparison, specify how each design changes time constant, readout noise, bandwidth, measurement effort and all energy costs; then justify those quantities with physical models or sources. The present formulas show a conditional relationship among dynamics, noise and task loss, not a validated hardware prediction or a claim of novelty.
