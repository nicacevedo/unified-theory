# What an additional observation contributes

**Question:** When does adding a memory or other observation improve a specified estimation task? The following are standard projection identities, collected here to compare the RC and molecular models; no novelty is claimed.

## Optimal linear decoding

Let Z, S and M be square-integrable scalar variables with Var(Z) > 0 and Var(S) > 0. Allow an intercept and define the residual E = M − E[M] − Cov(S,M)(S−E[S])/Var(S), with v = Var(E). For v > 0, the reduction in minimum normalized mean-square error from adding M to S is

    ΔC_linear = Cov(Z,E)² / [Var(Z) v]
              = [Cov(Z,M)−Cov(Z,S)Cov(S,M)/Var(S)]²
                / {Var(Z)[Var(M)−Cov(S,M)²/Var(S)]}.

The residual E is orthogonal to the intercept and S, so the extra squared projection onto its span is Cov(Z,E)²/v. When v = 0, M is already affine in S almost surely and the gain is zero. For vector observations or targets, see the [capability matrix note](Computational%20capability%20operators.md).

## Unrestricted squared-error decoding

Let f = E[Z | S] and g = E[Z | S,M], with Var(Z) > 0. Conditional expectation is an orthogonal projection in L², and the two observation spaces are nested. Hence

    ΔC_Bayes = E[(g−f)²]/Var(Z) ≥ 0.

Equality holds exactly when the additional observation leaves the conditional mean unchanged almost surely. This does not require full conditional independence. For a binary target with two distinct values, the conditional mean determines the conditional distribution; for general targets it does not. Extra observations cannot worsen the optimum if the old observation remains available and the admissible decoder can ignore the new one. This is a statement about accuracy at fixed joint law, not about net value when observation, storage or decoding costs change.

Linear and unrestricted gains need not coincide. For independent fair signs S and M and target Z = SM, both single-variable covariances with Z vanish; the best affine estimate from (S,M) has zero capacity, while a nonlinear decoder recovers Z exactly. The input distribution and allowed readouts are therefore part of the task specification.

## Existing examples

In the [thermal RC example](RC%20observation%20history.md), take Z = uₙ₋₁, S = yₙ and M = yₙ₋₁. With the note's independent innovations, the residual formula gives C_two − C_one = (1−a²)C_two. Accessing M requires retention. In the [evolving sensor](Evolving%20sensor%20and%20driven%20memory.md), the reported 0.016666667 and 0.018127547 are **unrestricted current-state** capacities, computed by conditional means, not merely linear estimates. Their difference is about 0.001460880; the relative reduction in normalized error is approximately 0.1486%, not an 8.76% error reduction. The latter is the relative increase in capacity.

These are ideal-information comparisons. A resource-matched decision must specify the alternative uses of the resources, the protocols, and their physical boundaries.
