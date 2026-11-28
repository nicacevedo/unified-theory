# Exact chemical comparison with a bounded input

**Question:** Can the chemical model and the ideal RC model face an identical, physically admissible time-varying input without relying on a Gaussian approximation for reaction rates? A two-state input gives an exact benchmark for one molecule. This is a restricted comparison of current-input estimation, not a complete resource comparison.

## Common input and information access

Let U(t) switch symmetrically between −u and +u at rate r > 0, with u > 0. In stationarity, E[U] = 0, S = Var(U) = u² and Cov(U(t),U(t−s)) = S exp(−2r|s|). Thus τᵤ = 1/(2r). This input is bounded and non-Gaussian. Its covariance is the same as that of the Ornstein–Uhlenbeck process in the [shared baseline](Shared%20temporal%20estimation%20baseline.md), but its full distribution is different.

Both systems estimate current U from their current scalar observation, using the optimal affine estimator and loss E[(U−Û)²]/S. The input's switching mechanism and the means of coupling it to the two substrates are external; no input-history access or readout cost is included.

## Exact chemical model

Let P ∈ {0,1} indicate one inactive or active molecule. The rates are A → B: α₀ + gU and B → A: β, with α₀ > |g|u, β > 0 and g ≠ 0. The strict inequality makes both input-dependent rates positive. Input switching is autonomous; molecule switching does not alter U. The joint four-state continuous-time Markov chain is irreducible and has a unique stationary distribution.

Set λ = α₀+β, p₀ = α₀/λ, m = E[P] and q = E[PU]. Applying its generator to P and PU gives

    0 = α₀ − λm − gq,
    0 = gS(1−m) − (λ+2r)q.

Hence

    q = gS(1−p₀)/(λ+2r−g²S/λ),
    m = (α₀−gq)/λ.

The denominator is positive because g²S < α₀² < λ². Since P² = P, Var(P) = m(1−m). The exact optimal affine estimator and capacity are

    Û = q(P−m)/[m(1−m)],
    capacity_chemical = q²/[S m(1−m)].

For a binary observation any function of P is affine, so this is also the minimum mean-square error among all functions of the *current* P. It does not cover using the molecule's full observation history.

## RC comparison and example

The ideal RC filter in the shared baseline can instead be driven by this same telegraph input. Its covariance calculation uses only the input's exponential autocovariance and independent zero-mean thermal noise; Gaussian input is not needed for the stated optimal **linear** estimator. Therefore its linear capacity remains A²/[S(A+D/τ)], with A = S τᵤ/(τᵤ+τ), τ = RC and D = k_B T R. Its conditional input–output distribution is not generally Gaussian, and nonlinear decoding might improve upon its linear readout.

For an arithmetic check, take u = r = α₀ = β = 1 and g = 1/2, in consistent units. Then S = 1, τᵤ = 1/2, m = 15/31, q = 2/31, and the exact chemical capacity is 1/60. The local approximation from the [two-state note](Two-state%20chemical%20sensing%20baseline.md), formally evaluated at N = 1, gives τ = 1/2, K = 1/8 and D = 8; inserting those into the linear filter gives 1/66. N = 1 is outside the usual large-population rationale for the diffusion approximation, so this comparison is a check of two distinct models, not an error bound or an assessment of general approximation accuracy.

## What this establishes

This example gives both substrates the same bounded signal, task and loss and yields exact capacity for the single-molecule system and exact linear capacity for the ideal RC model. It does not make their decoders or external observation costs physically equivalent; a full RC trajectory or molecular history would define a different task. Neither the input generation, molecular switching work, circuit source work, measurement nor reset is matched or fully accounted for. No device superiority follows from matching a relaxation time or a noise parameter.

This setting has close prior art: [Hu, Kessler, Rappel and Levine (2011), “Effects of input noise on a simple biochemical switch”](https://pmc.ncbi.nlm.nih.gov/articles/PMC4465233/) studies stochastic input and a two-state biochemical switch. We checked its model description, not every derivation or its complete relationship to this example. No originality is claimed.

## Extension: N molecules with a shared input

Let N ≥ 1 be an integer and let P now denote the active fraction. Molecules have the same rates above and switch independently **conditional on the entire input trajectory**. They are generally correlated without that conditioning because they share the same fluctuating signal. The previously derived m and q remain valid for the fraction. Define z = E[P²] and t = E[UP²]. The finite-state Markov generator gives the exact stationary equations

    0 = 2α₀m − 2λz + 2g(q−t)
        + [α₀ + (β−α₀)m − gq]/N,

    0 = 2α₀q − 2(λ+r)t + 2gS(m−z)
        + [(β−α₀)q + gS(1−m)]/N.

The terms divided by N are the squared jump contributions: each event changes the fraction by 1/N. Solving these two linear equations gives the exact stationary variance z−m² and the current-observation linear capacity q²/[S(z−m²)]. The chain is finite and irreducible under the positive-rate assumptions. For N = 1, P² = P, so z = m and t = q, recovering the preceding formula. Unlike the binary case, an arbitrary nonlinear function of P need not be affine when N > 1.

For the numerical parameters above, N = 2 gives z = 259/713, t = 45/713, Var(P) = 2854/22103 and capacity 46/1427. These values follow by direct substitution in the two equations. Increasing the number of molecules reduces conditional counting noise, but not the temporal filtering of the shared input. More precisely, if H is the full input history and h(H) is the conditional probability that one molecule is active, then

    Var(P) = Var(h(H)) + E[h(H)(1−h(H))]/N.

This is the law of total variance and conditional independence; it is not a claim that the first term is always measurement error. For these example parameters, the limiting variance is 188/22103 and the limiting current-observation linear capacity is 23/47. Even infinitely many molecules do not give perfect reconstruction here because the current active fraction averages a history of input values. These are exact model predictions, not a general bound on all molecular sensors or observation protocols.
