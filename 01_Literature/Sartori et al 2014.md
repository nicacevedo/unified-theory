# Sartori, Granger, Lee and Horowitz (2014): thermodynamic costs of information processing in sensory adaptation

**Source:** Pablo Sartori, Léo Granger, Chiu Fan Lee and Jordan M. Horowitz, "Thermodynamic costs of information processing in sensory adaptation," *PLoS Computational Biology* **10**(12), e1003974 (2014). [doi:10.1371/journal.pcbi.1003974](https://doi.org/10.1371/journal.pcbi.1003974); preprint [arXiv:1404.1027](https://arxiv.org/abs/1404.1027) (read via the ar5iv HTML rendering; differences between arXiv and journal versions not checked).

**Reading status (29 November 2026).** Results sections ("Minimal SAS", "Universal traits", "Information processing", "Thermodynamic costs to sensory adaptation") and Methods (kinetics of the four-state model) read through text extraction, two passes. The E. coli model and numerical details were skimmed only.

## Model

- Four-state equilibrium feedforward model: binary activity a (fast, rate ω), binary memory m (slow, rate k, ω ≫ k), binary signal e.
- **Eq. 1:** F(a,m;e) = |e−m|(Δm + |e−a|Δg). Rates satisfy detailed balance with respect to F (Methods: W = ω e^{F(a',m;e)/k_BT}-type forms).
- When memory matches the signal, F = 0 and activity is unbiased. On a mismatch, activity is pushed: Methods give p_a(1 | m=0, e=1) = 1 − ε_g and p_a(1 | m=1, e=0) = ε_g. After a step, a responds within ~1/ω, then m relaxes to e within ~1/k and a returns to its adapted value. Up and down steps are symmetric: Eq. 1 is invariant under (a,m,e) → (1−a,1−m,1−e).
- **Protocol:** a single abrupt random step at t = 0 (e_i drawn, then e_f from p(e_f | e_i)), system initially in the e_i-dependent steady state. Not a telegraph process; fluctuating environments are listed as future work.

## Results

- **Eqs. 4–6:** ΔS_tot = ΔS_meas + ΔS_eras, with ΔS_eras = k_B ΔI_eras ≥ 0 and ΔS_meas = k_B ΔH − Q/T − k_B ΔI_meas ≥ 0.
- **Eq. 7:** W − ΔF ≥ k_B T ΔI_meas: the work to acquire information about the new signal is at least k_BT per nat acquired. Erasure of information about the old signal is free energetically but irreversible (Eq. 8).
- **Eqs. 9–10:** extension to nonequilibrium steady states with excess heat; **Eq. 13** the E. coli version.
- Key qualitative statement: in the equilibrium model "the sudden change in E at t=0 does work on the system", so "the work to sense is supplied by the signal (the environment) itself and not the SAS." An equilibrium (detailed-balance) device can adapt; it is *feedback* adaptation (Lan et al. 2012) that needs sustained dissipation.
- E. coli numbers: ~0.3 bits measured and erased per large step; minimal cost ~0.2 k_BT versus ~0.5 k_BT dissipated; sensing ~10% of the ~6 k_BT maintenance cost.

## Relation to this repository

- **H2 (structure).** This is a published example of exactly "two components with different timescales plus a comparison": slow memory m, fast activity a driven by the mismatch e ≠ m. Our own observation (not in the paper): because of the stated symmetry, the activity alone reports the *sign* of a change (up → a≈1, down → a≈0, no change → a unbiased), so after averaging over up/down steps, a alone carries no information about the unsigned event "a change occurred". That information sits in the joint state (a, m), e.g. whether a ≠ m. This matches the repo's symmetry argument for flip-invariant targets, but it was derived here from the transcribed rates, not checked against the paper's figures.
- **H1 (cost).** The bound W − ΔF ≥ k_BT ΔI_meas is a learning/measurement bound for one step, in the same family as the repo's tracking bound. It is not specific to change information and says nothing about weak coupling or second-order response. Because the signal supplies the work, the paper supports the repo's accounting convention in which signal-driven work counts, and it shows that an equilibrium device can compare past and present.
- The step protocol differs from the stationary telegraph setting. A stationary-telegraph version of this four-state model is a natural concrete test case for the repo's change-detection question.

## Unresolved

Full Methods derivations, the definition of I_eras (= I(A_t,M_t;E_i | E_f) per the extraction) and its stationary analogue were not checked.
