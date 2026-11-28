# Numerical experiment: molecular stationary estimates

**Question:** Do the finite-population formulas agree with the full stationary master equation, and how much does the linear decoder miss when it sees only the current molecule count?

Run `python3 04_Experiments/molecular_stationary.py` from the repository root. The script uses only Python's standard library and exact rational arithmetic; the displayed decimals are rounded. It builds the full continuous-time Markov generator for input sign and active molecule count, solves πQ = 0 with sum π = 1, and checks every stationary equation, normalization and nonnegative probabilities. This is deterministic enumeration, not a trajectory simulation or hardware experiment.

For α₀ = β = r = u = 1 and g = 1/2, the solver independently checks the mean, input covariance and all four values of the linear capacity against the formulas in the [bounded-input note](../03_Theory/Exact%20bounded-input%20chemical%20comparison.md). It also computes the conditional mean E[U | active count], the optimal current-count estimator for squared loss. Its normalized capacity is Var(E[U | count])/Var(U). Results:

| Molecules | Linear capacity | Optimal current-count capacity |
| --- | ---: | ---: |
| 1 | 0.016666667 | 0.016666667 |
| 2 | 0.032235459 | 0.032247356 |
| 5 | 0.073341837 | 0.073644393 |
| 10 | 0.127565169 | 0.129255734 |

The two decoders coincide for N = 1 because a function of a binary state is affine. For these parameters and N > 1, the optimal nonlinear function of the current count does slightly better. The gap need not be this small: keeping N = 5, α₀ = β = u = 1, but using g = 0.9 and r = 0.1 gives linear capacity 0.604530 and optimal current-count capacity 0.657486, a difference of 0.052956. The script reports this second case as well. This is a selected example, not a bound or a systematic survey.

The reason the nonlinear decoder cannot do worse follows from projection: if L(P) is the optimal affine estimator and B(P) = E[U | P], then the difference in their normalized capacities is E[(B(P)−L(P))²]/S. Equality holds exactly when the conditional mean is affine on all count values with positive probability. Neither estimator uses the prior observation history. Relevant prior research includes [Endres and Wingreen (2009)](https://pubmed.ncbi.nlm.nih.gov/19905667/), which analyzes receptor-occupancy histories for a different, static concentration-estimation task.

This check verifies algebra and numerical consequences of the specified finite model, not its physical assumptions or generality. Computation cost grows rapidly with N because the solver uses exact rational arithmetic and dense elimination. Thermodynamic control, measurement and decoder costs remain outside the comparison.
