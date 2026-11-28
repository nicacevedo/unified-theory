# Linear capability on a task space

**Question.** Can a small set of individual reconstruction scores describe performance on mixtures of tasks? The following standard projection calculation shows when a matrix gives a more complete answer. It is a restricted baseline, not a claim of originality or a general definition of computation.

## Model and assumptions

Let the centered, finite-variance random vectors F = (F₁, …, Fₘ) and X = (X₁, …, Xₙ) represent candidate targets and accessible observations under a fixed joint distribution. Initially suppose Cov(F) = I. A task is Z = wᵀF for a nonzero fixed vector w. The allowed readout is a population-optimal linear combination of X; means can be restored with an intercept. Define

    Σ = Cov(X),    G = Cov(X,F),    M = Gᵀ Σ† G,

where † is the Moore–Penrose pseudoinverse. Then

    capacity(w) = 1 − min_c E[(wᵀF − cᵀX)²] / E[(wᵀF)²]
                = wᵀ M w / (wᵀw).

The diagonal Mᵢᵢ is the capacity of Fᵢ. Off-diagonal terms affect mixed targets. The matrix depends on the input distribution, the chosen targets and the available observations; it does not characterize the physical system by itself.

## Why the formula and bounds hold

In the Hilbert space of centered square-integrable random variables, the optimal readout is the orthogonal projection onto the span of X. Its squared norm is wᵀGᵀΣ†Gw. The pseudoinverse also handles redundant or constant observations: any vector in the null space of Σ has zero covariance with F. Projection cannot increase squared norm, so

    0 ⪯ M ⪯ I,    trace(M) ≤ rank(Σ).

The trace bound follows by summing the squared projections of the orthonormal targets Fᵢ onto an orthonormal basis of the observation span, and applying Bessel's inequality. It does not assert equality. If the target covariance is a general positive semidefinite matrix Σ_F, the same numerator applies but the denominator is wᵀΣ_Fw, which must be positive. Thus the unwhitened eigenvalues or trace of M alone do not have the above normalized interpretation.

## Example: equal individual scores, different mixed tasks

Take independent centered unit-variance U and V. Consider the scalar observations X₊ = (U+V)/√2 and X₋ = (U−V)/√2, with F = (U,V). Then

    M₊ = ½ [[1,  1], [ 1, 1]],    M₋ = ½ [[1, −1], [−1, 1]].

Both individual capacities are ½ and both traces are 1. For the normalized sum, w = (1,1)/√2, their capacities are 1 and 0 respectively. The diagonal scores alone miss the direction of the accessible information.

## More observations

If the allowed readout span is enlarged, its projection error cannot increase for any fixed w; consequently M_new − M_old is positive semidefinite. This statement concerns prediction with a fixed joint distribution and unrestricted linear readout. Acquisition, retention and decoding may have additional costs, so it does not establish improved resource efficiency.

More specifically, append a centered scalar observation Y. Let E = Y − Cov(Y,X)Σ†X, v = Var(E), and h = Cov(E,F), a row vector. When v > 0,

    M_(X,Y) = M_X + hᵀh/v.

This follows because E is orthogonal to the old observation span. If v = 0, Y adds no new linear observation direction. A new observation improves a particular task strictly only when h w ≠ 0.

For the [RC observation comparison](RC%20observation%20protocol%20costs.md), set X = r = yₙ₋₁ + e, Y = yₙ, F = U = uₙ₋₁/σ, d = (1−a)σ², and Var(e) = ρ². Under that note's independent-noise and stationary assumptions, Cov(U, E) = a d ρ²/[σ(V+ρ²)], with V = Var(yₙ). For 0 < a < 1, σ² > 0, V > 0 and ρ² > 0, the residual variance is positive and the later voltage strictly improves the optimal combined linear estimate over r alone. If ρ² = 0, it does not. This is an accuracy statement, not a cost comparison.

## Relation to prior work and limits

[Dambre et al. (2012), Results and Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC3400147/) use linear reconstruction capacities for orthogonal target functions and prove a bound in terms of independent output variables. Their stronger equality statement requires additional conditions, including a complete target family and fading memory; it is not implied by the finite matrix above. The matrix is a standard expression of projection and covariance, and the limited search here does not establish novelty or a literature gap.

This matrix contains only second-order information for the specified target family and linear readouts. It does not determine nonlinear decoding, individual trajectories, physical cost, reliability outside the assumed distribution, or performance on targets outside the chosen span. Comparing matrices requires a common target basis and distribution. Estimating them from data would introduce sampling uncertainty; the present analysis is theoretical and uses population covariances.
