# Thermodynamic boundary for the one-way sensor–memory model

**Question:** Can the existing eight-state model be given a consistent *externally driven* energy interpretation without introducing sensor back-action? Yes, if the work maintaining one-way coupling is explicitly assigned. This is one realization of the rates, not a proof of an autonomous chemical implementation or a complete device cost.

## States, channels and conventions

Use U ∈ {−1,+1}, P,M ∈ {0,1}, and the rates in the [evolving-sensor note](Evolving%20sensor%20and%20driven%20memory.md). Let θ = k_B T > 0, α(U) = 1+U/2, β = 1, Δ = θ log 9, and choose the energy

    E(U,P,M) = −θ P log[α(U)/β] + Δ·1{P ≠ M}.

Assume one bath at T for resolved P and M transitions, and use positive work supplied to the P–M system. For each resolved bath-assisted transition i → j, impose

    log(k_ij/k_ji) = [w_ij − (E_j−E_i)]/θ,

where w_ij is work supplied during that transition. The opposite heat convention would change signs. This relation requires a declared channel and reservoirs; it is not automatically determined by an aggregated generator. See [Seifert (2012), sections 6.1–6.2](https://arxiv.org/abs/1205.4176) for the general stochastic-thermodynamic setting.

## A consistent assignment

- For an M flip at fixed U,P, choose w = 0. Its forward/reverse rate ratio is 9 for a mismatch-to-match transition and 1/9 in reverse, matching the interaction-energy change.
- For a P flip at fixed U,M, assign the work w = Δ[1{P_new ≠ M}−1{P_old ≠ M}]. The remaining energy change is that of the first term, and the P transition rate ratio is α(U)/β. The assigned work has the opposite sign for the reverse channel. Thus the existing sensor rates can remain independent of M in this **controlled** representation.
- Treat U flips as an externally imposed signal protocol, rather than declaring them thermal transitions of the P–M bath. When U changes at fixed P,M, assign signal work w_U = E(U_new,P,M)−E(U_old,P,M). The work and entropy cost of generating and maintaining the signal, and of implementing either actuator, are external.

This assignment is algebraically compatible with local detailed balance for the two specified P and M channels. It does not show how an autonomous biochemical network implements the required state-dependent P-transition work. One-way reduced dynamics can be physically realized by driven or catalytic mechanisms without requiring observable back-action; proving any particular realization requires its channels, reservoirs and energy bookkeeping. Other physical implementations can yield the same observed rates and different hidden dissipation.

## Mean work in the existing example

At λ = 2, the previous exact calculation gives mean interaction work rate P_int ≈ 0.854716630 θ per unit time. With the stationary q = E[PU] = 2/31 and symmetric U-flip rate 1, the mean signal work is

    P_U = (2/31) θ log 3 ≈ 0.070878212 θ per unit time.

Thus the two explicitly assigned work rates sum to approximately 0.925594842 θ per unit time. In the stationary model, mean E is constant, and if these are the only work and heat channels inside the P–M energy boundary, mean heat delivered to its bath equals this sum. These quantities are expectations, not pathwise equality. They omit signal generation, actuator operation, observation and decoding. In particular P_int alone was never the full source work of this expanded boundary.

One may compute entropy production for a fully specified stationary Markov network using resolved forward and reverse channels, with reservoir entropy changes defined for each. The U process here is external and its reservoirs are not specified, so the generator alone does not provide a complete total entropy-production rate. Do not infer a complete thermodynamic efficiency from these two work terms.
