# Finite-time conditional copy: a simple protocol

**Question:** How do copy accuracy, duration and work relate when the controller holds the source bit fixed? This calculation extends the [quasistatic copy](Ideal%20conditional%20memory%20copy.md) with one explicitly finite protocol. It does not solve the coupled sensing problem or optimize over all copying protocols.

## Model and protocol

The source value A ∈ {0,1} is externally supplied and held fixed. The memory M initially has two equal-energy states, is uniform and independent of A, and is in contact with one bath at T > 0. For a fixed energy gap Δ > 0 and duration t_c ≥ 0:

1. Instantly raise the energy of the incorrect state M ≠ A by Δ, without changing M.
2. Hold the energy gap constant for time t_c. The probability p of the incorrect state follows a two-state continuous-time Markov model with constant total relaxation rate λ > 0 and equilibrium error e = 1/[1+exp(Δ/(k_B T))]:

       dp/dt = λ(e−p),    p(0) = 1/2.

   Individual transition rates are λe toward the incorrect state and λ(1−e) toward the correct state; their ratio satisfies local detailed balance for the chosen energy gap.
3. Isolate the memory, instantly return the incorrect-state energy to zero without changing M, then make it available for the hold stage.

The model assumes λ remains fixed as Δ changes. This is a chosen rate law, not a generic physical relationship between energy and switching speed. Switching the bath connection and controlling the energy levels are idealized; the controller's own energy, memory, operation and source-bit access are excluded. The source is frozen or held externally throughout copying, which is not yet a model of a continuously evolving sensor.

## Error, work and limiting cases

Put a = exp(−λt_c). Solving the master equation gives

    p_c = e + (1/2−e)a.

The first quench costs mean work Δ/2; the final quench returns mean work Δp_c. There is no work while the energy levels are fixed, so the net work on the memory is

    W_c = Δ(1/2−p_c) = Δ(1/2−e)(1−a).

All expectations are conditional on A, and the same formulas hold after averaging over any source distribution. The energy-level switch can exchange heat with the bath during the hold at fixed gap; this is distinct from work at the quenches.

At t_c = 0, p_c = 1/2 and W_c = 0. At fixed finite Δ, increasing t_c reduces error toward e and increases the work of this particular abrupt-quench protocol toward Δ(1/2−e). This limit does **not** become the earlier quasistatic protocol: the two protocols change the energy gap differently. For fixed finite t_c, even Δ → ∞ gives the error floor a/2, while W_c diverges for t_c > 0. These limits describe this rate law and protocol, not a universal speed–accuracy bound.

After the final quench, if the memory is reconnected to an independent symmetric hold process with flip rate κ for time h, its error relative to the held A is p_c + (1−2p_c)[1−exp(−2κh)]/2. Additional assumptions are needed before identifying that A with a snapshot of the evolving molecule.

## Prior work and boundary

[Mulder, ten Wolde and Ouldridge (2025)](https://doi.org/10.1103/PhysRevResearch.7.L012026) study optimized finite-time copying with biased data and a two-state memory. Their abstract and supplementary section C were checked; their optimal protocol and complete results have not been independently reproduced. The present two-quench example is a restricted illustration, not an originality claim or an optimum. Preparing the initial uniform, independent memory for repeated use, obtaining and retaining A, readout, controller and possible feedback costs remain unresolved.
