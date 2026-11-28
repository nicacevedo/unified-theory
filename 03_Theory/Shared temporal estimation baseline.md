# A shared temporal estimation baseline

**Question:** Which comparison can be made across an electrical circuit and a chemical sensor without assuming that their physical costs are equivalent? This note defines one abstract task and solves a simple model. It is a proposed comparison baseline, not yet a derivation of either complete physical device.

## Common task and model

Let U(t) be a centered stationary Ornstein–Uhlenbeck input with variance S > 0 and correlation time τᵤ > 0:

    Cov(U(t),U(t−s)) = S exp(−|s|/τᵤ).

At time t, estimate the *current* U(t) using only the current scalar observation X(t), with a population-optimal linear readout. Define normalized mean-square error as E[(U−Û)²]/S and capacity as one minus that error. Both candidate devices must face the same input law, target, observation time and loss. Input history and other observations are unavailable to the decoder unless explicitly included in a different comparison.

Consider the idealized stationary filter

    dX = (U−X) dt/τ + √(2D) dW/τ,

where τ > 0, D ≥ 0, and W is independent of the input's driving noise. Here U and X share units and D has units of U² × time. The additive white-noise input and its independence are assumptions; they are not automatic properties of real circuits or chemical networks. A nonzero input mean can be subtracted or restored by an intercept.

## Result

Put A = S τᵤ/(τᵤ+τ). Stationary covariance equations give

    Cov(X,U) = A,
    Var(X) = A + D/τ,
    capacity = A² / [S(A + D/τ)].

To check the first identity, stationarity gives 0 = −Cov(X,U)/τᵤ + (S−Cov(X,U))/τ. For the second, apply the variance equation 0 = 2(Cov(X,U)−Var(X))/τ + 2D/τ². The optimal coefficient is Cov(X,U)/Var(X). Since S > 0 and τ is finite, Var(X) > 0 even if D = 0.

Long integration suppresses the additive white-noise contribution D/τ but reduces the correlation with the present input. When D = 0, capacity is τᵤ/(τᵤ+τ); when D > 0, it tends to zero as τ approaches either zero or infinity. Therefore a finite interior optimum exists for D > 0. This describes a specific current-input estimation task, not the delayed-input task in the existing RC note. At fixed D, differentiating the reciprocal of capacity yields the unique optimum

    τ* = τᵤ √[D/(S τᵤ + D)].

Indeed, the reciprocal equals (1 + τ/τᵤ) + (D/S)(1/τ + 2/τᵤ + τ/τᵤ²), whose second derivative is 2D/(Sτ³) > 0. This optimum varies τ while holding S, τᵤ and D fixed; a physical design may impose dependencies among these quantities, parameter bounds or additional costs.

## What a physical comparison requires

The RC case can have an exponential response, but matching this model requires deriving its actual noise intensity, input coupling, readout and any external measurement noise under the chosen boundary. A chemical push–pull network can exhibit an exponential response near a specified operating point, but its receptor and reaction noise need not be independent white noise; a linearization and a noise derivation are needed. [Malaguti and ten Wolde (2021)](https://doi.org/10.7554/eLife.62574), Results, analyze time-varying sensing and distinguish sampling error from dynamical error in a more detailed chemical model.

Even if both devices yield exactly the same S, τᵤ, τ and D, the calculation establishes only equal performance for this specified observation and linear task. It does not establish equal energy, molecular count, reliability, nonlinear performance or full protocol cost. Physical resource constraints must be derived separately and the family of admissible designs must be stated before any optimality comparison.

## Mapping one ideal RC circuit

For an ideal resistor R > 0 and capacitor C > 0 driven by the same voltage input U, with a resistor in equilibrium with a bath at temperature T, the standard overdamped voltage model is

    dX = (U−X) dt/(RC) + √[2 k_B T/(R C²)] dW.

If the input process is independent of the resistor's thermal noise and the voltage is observed without loading or measurement noise, the shared model applies with τ = RC and D = k_B T R. The stationary thermal voltage variance is D/τ = k_B T/C. This is a mathematical mapping of the ideal model, not a measurement of a device.

For an ideal voltage source supplying this stationary zero-mean input, the mean source power delivered into the modeled circuit is

    P_source = E[U(U−X)]/R = (S−A)/R = S C/(τᵤ + RC).

The expectation of the source's thermal-noise work is zero under the stated independence and standard stochastic convention. This is signed mean power at the source–circuit boundary; generating U, observing X, maintaining the source and operating any decoder are excluded. It is not total implementation power or a comparison with chemical fuel consumption. In particular, the abstract optimum above keeps D fixed: varying R at fixed C changes both τ and D, while varying C at fixed R leaves D fixed. Those are different design problems.

## Common delayed binary-input benchmark

The existing current-input comparison can be extended without assuming a Gaussian signal. Let X_t ∈ {−1,+1} be a stationary symmetric telegraph process, switching at rate λ > 0; set r = 2λ, so E[X_t X_{t−s}] = exp(−r|s|). The common target is Z_t = X_{t−h} for fixed h ≥ 0. Each decoder has one current state observation and minimizes normalized population MSE using an affine function of that observation. The original input history, extra observations and additional storage are not available to either decoder. Ideal observation and decoding costs are excluded in both models.

Take the electrical realization

    dV = −γ(V−A X)dt + √(2γθ/C)dW,    γ = 1/(RC), θ = k_B T,

where A,C,R,T > 0 and the resistor noise is independent of X. Take a separate binary state M ∈ {−1,+1}, with transition rates k_(m→−m)(x) = γ(1−ηmx)/2, 0 < η < 1. At γ and η fixed, conditional mean responses to an input history obey

    d E[V | X_history]/dt = −γ(E[V | X_history]−A X),
    d E[M | X_history]/dt = −γ(E[M | X_history]−η X).

Thus V/A and M/η have the same exponential conditional mean response. This does **not** identify their noise, full conditional distributions, resource costs or physical coupling. The binary model is a simpler direct driven memory, not the earlier eight-state sensor–memory architecture.

### What extends beyond the telegraph input

Consider instead any stationary, sign-symmetric binary input process X with finite expected jump activity per unit time, independent of the electrical and memory noise, and no feedback from either device. The full input law, including temporal correlations, may be non-Markovian. Keep the same matched response rate γ and define

    Y_t = γ∫₀∞ exp(−γs)X_{t−s}ds,    q_X = E[X_tY_t].

Stationarity of Y² and dY/dt = γ(X−Y) give q_X = E[Y²]; assume the nondegenerate case 0 < q_X < 1. The stationary conditional mean of the binary memory given the **whole input trajectory** is ηY_t, provided its transition randomness is independent of the input process and the initialization is taken from the stationary past. Thus for any finite-variance task target Z that is a function of that trajectory, with Var(Z) > 0,

    Cov(Z,M_t) = η Cov(Z,Y_t).

With a single current observation and an affine decoder, independent electrical thermal noise gives

    C_RC(Z) = Cov(Z,Y_t)²/[Var(Z)(q_X+1/s)],
    C_M(Z)  = η² Cov(Z,Y_t)²/Var(Z),

where s = A²C/θ. Sign symmetry gives E[Y] = E[M] = 0 and Var(M) = 1. These formulas remain valid for targets built from the input's past or future, provided the stipulated independence from device randomness holds. The memory's affine decoder is optimal among functions of its single binary state; the RC formula is an affine score only.

For fixed parameters and a fixed input law, all such tasks with nonzero Cov(Z,Y_t) inherit the same affine-score ordering; if the covariance vanishes, both affine scores vanish. This invariance is a limitation of this narrowly matched architecture and readout class, not a universal property of physical systems. Changing the response rate, nonlinear readout, input law or resource constraints can change the ordering. In particular, a broader theory of task-dependent design cannot be established from this one matched family alone.

Define q = γ/(γ+r) and

    f_h = γ∫₀∞ exp(−γs−r|h−s|)ds
        = γ[(exp(−rh)−exp(−γh))/(γ−r) + exp(−γh)/(γ+r)]   if γ ≠ r,
    f_h = exp(−γh)(γh+1/2)                                 if γ = r.

The target has mean zero and variance 1. Stationarity and the common response kernel give Cov(Z,V) = A f_h and Cov(Z,M) = η f_h. Moreover, Var(V) = A²q+θ/C and Var(M) = 1. Consequently, the optimal **affine** scores, defined as one minus normalized MSE, are

    C_RC(h) = f_h²/[q+θ/(A²C)],       C_M(h) = η² f_h².

The voltage variance follows by integrating the signal autocovariance through the exponential filter and adding independent thermal variance θ/C. The memory has zero mean by sign symmetry and M² = 1. Because M is binary, every function of its current value is affine; its formula is also the unrestricted single-observation MMSE score. The telegraph-driven voltage is generally non-Gaussian, so the RC result does not claim unrestricted optimality. Parameter-matched mean response can therefore coexist with unequal task performance.

If θ/(A²C) = η⁻²−q, the two affine scores agree for **every** h despite different state distributions. At T > 0, the voltage observation is continuous while M/η is binary, so their one-time output laws are mutually singular on a common real-valued output space. Equal affine scores thus do not imply a small total-variation distance or equivalence for arbitrary tasks. All these are theoretical model calculations, not hardware measurements. Related temporal filtering and memory models appear in [Hartich et al. (2016)](../01_Literature/Hartich%20et%20al%202016.md); no originality is claimed.

### A stronger relationship: the binary state is a randomized readout

Let H_t be the entire input history through t, and define the *noise-free* filtered signal

    Y_t = γ∫₀∞ exp(−γs) X_{t−s} ds,    −1 ≤ Y_t ≤ 1.

In the stationary binary-memory model, the conditional mean equation implies E[M_t | H_t] = ηY_t. Since M_t ∈ {−1,+1}, its whole conditional distribution is therefore

    Pr(M_t=m | H_t) = [1+mηY_t]/2.

Thus an observer given Y_t can generate a synthetic bit by drawing m with this probability. The synthetic bit has the same joint distribution with the entire input history as M_t. It follows directly that, for any specified decision problem whose target depends on that history, a decoder with unrestricted access to Y_t and independent randomization can reproduce every expected loss achievable from M_t. This is a standard randomized comparison of observations, related to [Blackwell's comparison of experiments](https://doi.org/10.1214/aoms/1177729032), not a claimed new principle.

For the delayed squared-error target, a stronger simple check holds. From Y_t alone an affine decoder achieves capacity f_h²/q; the binary memory has capacity η²f_h². Since 0 < η < 1 and 0 < q < 1, the former is strictly larger at every finite h ≥ 0. This comparison uses an ideal noiseless mathematical state Y_t. The physical RC observation is Y_t plus thermal noise; it cannot in general generate the same bit channel by the rule above. Implementing randomized postprocessing also has unspecified costs. Therefore this dominance is neither a finite-temperature hardware ranking nor a contradiction of the equal-ideal-work examples.

### Observation latency changes a temporal task

As a separate idealization, suppose the readout delivers the *analog* voltage V_{t−d} at time t, for a fixed known delay d ≥ 0, and no other observations. The target remains Z = X_{t−h}. Set q = γ/(γ+r). The covariance divided by A is

    G(h,d) = f_{h−d}                  if h ≥ d,
             q exp[−r(d−h)]           if h < d.

For h ≥ d the target is h−d into the past relative to the observed voltage, giving the earlier f formula. For h < d the target lies d−h in the future of that voltage; the telegraph Markov property gives the exponential factor. The optimal affine score is G(h,d)²/[q+θ/(A²C)]. An analogous formula for a delayed binary-memory state replaces the score by η²G(h,d)². Each statement assumes a perfectly delayed, costless, non-loading observation and excludes any other timing information.

Delay is not automatically harmful for a *past* target. For γ = r = h = 1, f₁ = 3/(2e), while a delay d = 1/2 yields f_{1/2} = exp(−1/2); the affine score is larger by a factor of approximately 1.208 under the same denominator. This is a consequence of observing an earlier state that happens to better match the target; it is not a claim that delay improves current-state estimation or that any specific hardware implements a fixed delay. Real comparator delay depends on overdrive, thresholds, supply and load, and its hysteresis makes the output history-dependent. The [datasheet example](../01_Literature/TLV3691%20comparator%20example.md) records these limitations.

### How the target horizon affects memory speed

For the binary memory, fix η ∈ (0,1) and r > 0, and vary γ > 0 without imposing a work constraint. At h = 0, f₀ = γ/(γ+r) increases strictly toward 1, so the capacity increases toward η² and has no finite maximizing γ. For any h > 0, f_h tends to 0 as γ → 0⁺ and to exp(−rh) as γ → ∞. Moreover, for large γ,

    f_h = exp(−rh)[1+r/γ+O(γ⁻²)] + O(exp(−γh)/γ),

so f_h is strictly larger than its infinite-speed limit for sufficiently large finite γ. Continuity then implies that at least one finite positive γ maximizes f_h, and hence C_M(h). No uniqueness is asserted. The result is specific to a **past** target and current memory observation under this model. Varying γ also changes the memory's signal-work rate, so this is not an optimum at fixed work.

### A task with an uncertain memory horizon

Fix γ,r > 0 and suppose the target horizon h lies in a known finite interval I = [h_min,h_max] ⊂ [0,∞), but the decoder must use **one fixed current-state affine rule** without being told which h will be scored. Minimize the worst population MSE over h ∈ I. Let f_min = min_{h∈I} f_h. Then the minimax scores for the two benchmark observations are

    C_RC,robust = f_min²/[q+θ/(A²C)],
    C_M,robust  = η² f_min².

For example, a binary-memory decoder aM has loss 1+a²−2aηf_h. Its worst loss for a ≥ 0 occurs at f_min, and a = ηf_min minimizes that worst loss. A negative coefficient cannot improve the worst loss because f_h > 0. An intercept only adds its square under the stationary sign symmetry. The voltage calculation is identical with its own observation variance and covariance. Thus these are single-decoder minimax results, not an assumption that the decoder is told h for free. They use the same single-state and affine-readout restrictions as the benchmark; the memory result is also minimax over all functions of its binary state.

For γ ≠ r, f_h has one peak at

    h_peak = log[2γ/(γ+r)]/(γ−r),

and when γ = r the peak is 1/(2γ). This follows by differentiating the displayed f_h formula; f_h increases before the peak and decreases afterward. Therefore its minimum on a closed interval occurs at an endpoint: f_min = min(f_{h_min},f_{h_max}). If all h ≥ 0 are allowed, f_h → 0 as h → ∞ and the best worst-case score is zero for either one-state affine decoder.

For γ = r = 1 s⁻¹, h ∈ [0,2] s gives f_min = f₂ = 2.5 exp(−2) ≈ 0.33834. Requiring robust memory capacity at least 0.04 needs η ≥ 0.2/f₂ ≈ 0.5911 and modeled work P_M/θ ≥ 0.2008 s⁻¹. For the single known horizon h = 1 s, the same accuracy needs only η ≈ 0.3624 and modeled work ≈ 0.06881θ per second. These are fixed-γ ideal-memory calculations; the source and readout boundaries remain incomplete and no general resource optimum is implied.

### When the horizon is randomly selected

Now let H ≥ 0 be a random scoring horizon independent of the entire signal and physical system, with known distribution. The target is X_{t−H}; the decoder receives the current physical state. Write f̄ = E[f_H]. Compare two explicitly different information protocols under average MSE:

- If H is **hidden**, one fixed affine decoder is used. Its scores are C_M,hidden = η² f̄² and C_RC,hidden = f̄²/[q+θ/(A²C)].
- If H is **revealed** to the decoder, it may choose a different affine coefficient for each horizon. Its average scores are C_M,revealed = η² E[f_H²] and C_RC,revealed = E[f_H²]/[q+θ/(A²C)].

For instance, the memory's loss for coefficient a is 1+a²−2aηf_h. Averaging over an independent hidden H gives optimum a = ηf̄. When H is revealed, the optimum is a(H) = ηf_H. Thus the exact score gain from revealing the horizon is η² Var(f_H) for memory, or Var(f_H)/[q+θ/(A²C)] for the RC affine decoder. The binary-memory formulas also optimize over all functions of its current bit; the RC comparison is limited to affine voltage decoders. Side-information generation, communication and decoder adaptation are ideal and costless here.

For γ = r = 1 s⁻¹, η = 0.5, and H equally likely to be 0 or 1 s, the memory score is approximately 0.069145 with hidden H and 0.069313 with revealed H. This is an illustrative average-risk comparison, not the preceding worst-case criterion. If H depends on the signal, device state, or a protocol decision, these formulas need not apply: its distribution and correlations must be modeled explicitly.

### Predicting a future telegraph signal

The same autonomous telegraph model also gives an exact limit for a different task: estimate X_{t+u}, u ≥ 0, from any observation O available by time t. Assume O is adapted to the past and present, the physical system does not affect X, and future telegraph jumps are conditionally independent of the device's past given X_t. The Markov property gives

    E[X_{t+u} | O] = exp(−ru) E[X_t | O].

Since each target is a fair sign with variance 1, unrestricted minimum-MSE capacity for the future target is therefore exactly

    C_future(u;O) = exp(−2ru) C_current(O) ≤ exp(−2ru).

The upper bound is attained if the observation reveals X_t exactly. The equality of scores also holds for a specified affine observation class: its future-target covariances are exp(−ru) times the current-target covariances. This is a conditional-expectation consequence of the specified Markov input, not a universal prediction bound for physical systems.

If the same protocols, resource budgets and allowed observations are available for all u, this common factor leaves their relative MSE rankings unchanged as u varies. That conclusion fails if the signal has additional predictive state, the device receives future side information, feedback changes the input, or the horizon changes observation, storage or decision costs. It also differs from reconstructing X_{t−h}: the past-target dependence need not be a common exponential factor.

[Becker, Mugler and ten Wolde (2015)](https://doi.org/10.1103/PhysRevLett.115.258103) study prediction in cellular signaling with noise suppression and temporal processing. The present simple Markov bound does not reproduce their general results or establish a novelty claim.

#### Why the input model matters

A binary-valued signal need not itself be Markov. For a simple counterexample, let an unobserved phase run through 0 → 1 → 2 → 3 → 0 with independent exponential holding times of rate k > 0. Reveal X = +1 in phases 0 and 1, and X = −1 in phases 2 and 3. The four-phase process is stationary, but the binary X has two-stage sojourns and is not a two-state telegraph process.

Suppose the current sign is +1 and its most recent change from −1 occurred a time a ≥ 0 ago. Immediately after that change the phase was 0. Conditional on remaining positive for age a, the probability that it has advanced to phase 1 is ka/(1+ka). Therefore, for small u > 0,

    E[X_{t+u} | X_t=+1, positive-run age a]
        = 1 − [2k²a/(1+ka)]u + O(u²).

The near-future prediction depends on the age of the current run even though X_t is the same. A causal observation retaining part of the sign history can therefore contain predictive information beyond the current sign. Access to that history or its age is idealized here; acquiring and storing it may have a cost. This example does not compute the performance of the RC or molecular devices and does not assert that either can extract the age exactly.

The distinction is related to established work on prediction with non-Markovian inputs. For example, [Becker et al.](https://arxiv.org/abs/1512.02124), main text pp. 1–3, discuss how past observations can add predictive information and how optimal response kernels depend on input statistics and forecast horizon. We checked those sections, not all supplementary derivations.

#### Quantifying the value of run age

The four-phase example also gives an exact benchmark for the value of that history. Let A_run be the time since the current binary run began, and let u ≥ 0 be the prediction horizon. In the stationary model, for a positive current sign,

    E[X_{t+u} | X_t=+1, A_run=a]
      = exp(−ku)[cos(ku) + (1−ka)/(1+ka) sin(ku)].

For a negative current sign, negate the expression. To derive it, the conditional phase probabilities given age are 1/(1+ka) and ka/(1+ka). Starting from phases 0 and 1, the future sign expectations are respectively exp(−ku)[cos(ku)+sin(ku)] and exp(−ku)[cos(ku)−sin(ku)].

Under the stationary age distribution, the score for estimating X_{t+u} from **current sign alone** is exp(−2ku)cos²(ku). If the decoder also knows the exact run age, its score is

    C_sign+age(u) = exp(−2ku)[cos²(ku) + v sin²(ku)],
    v = (1/2)∫₀∞ exp(−z)(1−z)²/(1+z) dz ≈ 0.192695.

Here the normalized MSE capacity again equals the variance of the optimal conditional mean because the target is a fair sign. The stationary run-age density, conditional on either sign, is (k/2) exp(−ka)(1+ka); integrating the conditional mean against it gives E[(1−kA_run)/(1+kA_run)] = 0 and the stated v. At ku = π/2, current sign alone has zero predictive capacity, while sign plus exact age has capacity v exp(−π) ≈ 0.008327.

This compares **ideal information access**, not physical architectures: the age-aware system is supplied with more information, with no cost for detecting transitions or storing time. It demonstrates that the telegraph signal's future-prediction factor is not a general property of binary signals. No novelty or experimentally observed advantage is claimed.

#### Applying the two matched devices to the four-phase input

The four-phase signal also makes a direct, though still idealized, physical-model comparison possible. Its stationary autocorrelation is R_X(v) = exp(−k|v|)cos(kv). Drive the same RC and direct binary-memory filters used above, with device noise independent of the full input path and matched response rate γ. Write D = (γ+k)²+k². Their common signal factor and future-target covariance are

    q_X = γ(γ+k)/D,
    g_u = Cov(X_{t+u},Y_t)
        = γ exp(−ku)[(γ+k)cos(ku)−k sin(ku)]/D.

This follows by inserting R_X(u+s) into the filter convolution. Consequently the RC affine future-prediction score is g_u²/(q_X+1/s), and the memory's optimal single-bit score is η²g_u². At ku = π/2, the current input X_t by itself has zero predictive correlation with X_{t+u}, but g_u is nonzero: the filtered state carries information about past input that helps predict the future. The best affine decoder uses a **negative** coefficient at that horizon. Neither filter has been shown to recover the exact run age from the previous example.

For γ = k = 1 s⁻¹, u = π/2 s, q_X = 0.4 and g_u = −exp(−π/2)/5. In the same ideal-work model as before, s = η atanh(η) matches mean source work. At η = 0.5, the work rate divided by θ is approximately 0.16479 s⁻¹, and the RC and memory scores are approximately 0.0004278 and 0.0004321. At η = 0.95, the matched work is approximately 1.0441θ per second and the scores are approximately 0.0017735 and 0.0015600. These are small scores for a specific oscillatory input and affine/current-bit task; they are not complete-device rankings, optimized over γ, or evidence of general superiority.

Run `python3 04_Experiments/four_phase_prediction.py` to check the binary-memory results against an eight-state stationary generator. Stationary probabilities and the current covariance are computed in exact rational arithmetic; the future exponential and work logarithm use floating point. This is a model calculation, not a physical simulation or measurement.

#### Changing input dynamics can change the comparison

The preceding task-invariance statement fixes the input law. To see why that qualification matters, consider current-input estimation at γ = 1 s⁻¹ and equal modeled work-rate budget W/θ = 0.14 s⁻¹ in each of two different signal environments. Within each environment choose the two devices' design parameters to saturate that budget, and use current-state affine decoders:

- For the symmetric telegraph signal with r = 1 s⁻¹, q_X = 1/2. The required s = 0.28 and η ≈ 0.50437 give RC capacity ≈ 0.06140 and memory capacity ≈ 0.06360.
- For the four-phase signal with k = 2 s⁻¹, q_X = 3/13. The required s = 0.182 and η ≈ 0.41364 give RC capacity ≈ 0.009302 and memory capacity ≈ 0.009112.

The opposite affine orderings arise because the signal laws and their temporal correlations differ. The absolute scores are also quite different; the two environments are not interchangeable despite both having fair binary current values. This compares two different input tasks at the same *idealized* work budget, not hardware under a common physical source. The memory bit's decoder is unrestricted, whereas the reported RC score is affine; in the first example an unrestricted RC decoder could change the ordering. Controller, source-generation and readout costs remain outside the comparison.
