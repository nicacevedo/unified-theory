# Pietzonka and Coghi (2024): thermodynamic cost for precision of general counting observables

**Source:** Patrick Pietzonka and Francesco Coghi, "Thermodynamic cost for precision of general counting observables," *Phys. Rev. E* **109**, 064128 (2024); [arXiv:2305.15392](https://arxiv.org/abs/2305.15392) (latest source dated June 2024). [doi:10.1103/PhysRevE.109.064128](https://doi.org/10.1103/PhysRevE.109.064128) (confirmed through Crossref, 29 November 2026).

**Reading status (29 November 2026).**
- *Read* (arXiv LaTeX source): abstract, Secs. I–IV (setup, main results, applications, illustration), the statements of the local bounds in Sec. VI, the optimal-network construction in Sec. VIII, and the Conclusions.
- *Not checked:* the derivations from level-2.5 large deviations (Secs. V–VII) and Appendices B onward.

## Setting and results

**Setting.**
- An autonomous stationary Markov jump process with no external input.
- *Ticks.* A "tick" is a transition along a visible edge (b_ij = 1). A tick observable is "traffic-like" if it is time-symmetric (both directions count) and "flow-like" if it is directed.
- *Precision and cost.* Precision is measured by the long-time Fano factor F (Eq. "fanodef") or by the waiting-time coefficient of variation ε² (Eq. "cv_wt"). Cost is measured by σ̄ = σ/⟨Ṅ⟩, the entropy produced per tick (Eq. "sigmabar").

**Main bounds (Table I).**
- Traffic: F ≥ min_x[1 − x² + x⁴/(σ̄/2 − x·artanh x + x²)] (Eq. "localbound_fano").
- Flow: F ≥ min_y[1 − 1/(2 − y + 2y²/(σ̄ + y ln(1−y)))] (Eq. "localbound_flow").
- Waiting times: analogous bounds (Eq. "localbound_wtd"). For flow-like observables there is a phase transition at σ̄_c ≈ 7.2.

**Zero-cost floor.** At σ̄ = 0 the bounds reach F = ε² = 1 for traffic and F = ε² = 1/2 for flow. Both are attained by the equilibrium two-state system (Sec. III). Precision beyond these values costs entropy. For small F the cost grows as σ̄ ≈ 2/F, the same leading term as the TUR.

**No state-count dependence.**
- The bounds contain no N. They are saturated only as M → ∞, by unicyclic networks with uniform bulk affinity and a tuned visible edge (Sec. VIII, Eqs. "optrate1"–"optrate3"; σ = A + (M−1)B, Eq. "sigmabar_uc").
- The authors conjecture that the finite-M networks of Sec. VIII are optimal at fixed M (Conclusions). They leave this unproved.

**Further remarks.**
- *Neuron data.* For neuron spike trains driven by Poisson input, the authors note that "the input signal hence carries no timing information that would go beyond that of an equilibrium bath" (Sec. IV.A). This is an analogue of our symmetric-telegraph setting. The bound is then applied to the neuron as an autonomous system.
- *Underdamped systems.* The bounds fail for underdamped dynamics, where pendulum clocks produce precise ticks at zero cost.
- *Coherence conjecture.* The coherence conjecture of Barato and Seifert (2017) is said to be "recently proven" by Kolchinsky, Ohga and Ito, Phys. Rev. Research 6, 013082 (2024). That claim was not checked here.

## Comparison grid

| Item | This paper |
| --- | --- |
| Input dynamics | None (autonomous) |
| Feedback onto signal | Not applicable |
| Performance measure | Fano factor or waiting-time CV of a tick sequence |
| Resource | Entropy production per tick |
| Device class | Arbitrary finite Markov jump processes |
| Operating conditions | Nonequilibrium steady state, long-time limit |
| Optimality type | Proved bounds (level-2.5 large deviations); asymptotically tight as the state count M → ∞ |

## Relationship to this project

- **Gives a cost for internal timing, but not for state count.**
  - The paper bounds the cost of autonomously generated timing. An equilibrium (σ = 0) tick generator cannot have F < 1/2.
  - It does not address relaxation transients, signal-driven devices or fixed state count. Its bounds are tight only as M → ∞.
  - It therefore does not settle whether fuel can replace states at fixed N.
- **Does not apply to passive devices directly.** Between input flips a passive device is in a relaxation transient, not a stationary state, so the bounds do not apply there. Taken over the joint process, a passive device is an autonomous NESS whose ticks are paid for by input flips. The bound then applies to the joint chain, with σ = b.
