# Bo, Del Giudice and Celani 2015 — thermodynamic limits to information harvesting by sensory systems

Stefano Bo, Marco Del Giudice and Antonio Celani, *Thermodynamic limits to information harvesting by sensory systems*, J. Stat. Mech. (2015) P01014, [doi:10.1088/1742-5468/2015/01/P01014](https://doi.org/10.1088/1742-5468/2015/01/P01014) (journal reference confirmed through Crossref, 29 November 2026). Preprint: [arXiv:1408.5128](https://arxiv.org/abs/1408.5128).

**Reading scope.**
- *Earlier reading.* An earlier partial reading of an HTML rendering is recorded in the [retention conjecture module](../03_Theory/Nonlinear%20retention%20conjecture.md#prior-work-on-past-information-and-retention-frontiers).
- *This check (29 November 2026).* The arXiv PDF text, pp. 1–7, was read: definitions, Eqs. 1–8 and the start of the biochemical example. The proofs section (pp. 12–14) was located but only skimmed.

## Results checked

- **Eq. 1.** I_n = i(x_n : {y_0,…,y_{n−1}} | y_n) is the memory's pointwise information about the sensory history beyond the current sensory state. Here y is the sensor (in our setting, the signal X) and x is the memory (our Z).
- **Eq. 2.** ⟨I_n⟩ is an average KL divergence between p(x_n | history) and p(x_n | y_n).
- **Eq. 5.** The fluctuation theorem ⟨e^{−S_n + S^Y_n + I_n}⟩ = 1.
- **Eq. 6.** Consequently ⟨S_n⟩ − ⟨S^Y_n⟩ ≥ ⟨I_n⟩ ≥ 0, where S_n is the entropy production of the whole sensor–memory chain and S^Y_n that of the sensor alone.
- **No feedback, equilibrium.** If the memory does not feed back, then at equilibrium I_n = 0. In the bipartite case the memory then holds no information even about the current sensor state (p. 6).
- **Eqs. 7–8.** At steady state σ ≥ ⟨I_1⟩, which recovers the learning-rate bounds.

## Comparison grid

| Item | This paper |
| --- | --- |
| Input dynamics | Markov sensory process, autonomous (no feedback) |
| Feedback onto signal | Excluded for the main conclusions |
| Performance measure | Information about the *past history* beyond the current sensory state (Eq. 1); learning rate |
| Resource | Total entropy production minus sensory-layer entropy production |
| Device class | General Markov chains, bipartite in the strongest statements; biochemical example |
| Operating conditions | Transient and steady state |
| Optimality type | Analytical inequality (fluctuation theorem) |

**Specific questions.**
- (i) *A bound on information about a delayed input in terms of dissipation:* **partly.** Eq. 6 bounds *conditional* past information by cumulative dissipation over the window. Applied to a window of length h in continuous time, and with data processing, it gives I(Z_t; X_{t−h} | X_t) ≤ h·σ_joint. Here σ_joint is the joint entropy-production rate, which equals r·b in our setting because symmetric telegraph flips produce no entropy. This is the "path-reversal" inequality recorded in our [conjecture module](../03_Theory/Nonlinear%20retention%20conjecture.md#a-stronger-candidate-the-jeffreys-retention-conjecture-numerical-28-november-evening). This continuous-time window application is our reading and has not been checked against the paper's continuous-time remarks.
  - The bound grows with h and concerns conditional, not unconditional, delayed information.
- (ii) *A delay-dependent factor like G(rh):* **no.**
- (iii) *Driving cannot help retention near equilibrium:* **no.**
- (iv) *Prediction identity:* **no.** The paper does use the related no-feedback fact I(x_k : {y_k,…,y_n}) = I(x_k : y_k) (p. 5).

## Relationship to this project

- **Two of our observations are already in the paper.** Our b = 0 case of the Jeffreys conjecture is contained in it: equilibrium plus bipartite structure means no information even about the present. Our path-reversal inequality is an instance of its Eq. 6.
- **What it does not contain:** delayed-target MSE, unconditional delayed information or a retention factor.

## Research implication

Credit Eq. 6 (and the equilibrium corollary on p. 6) wherever the repository uses the b = 0 case or the path-reversal bound.
