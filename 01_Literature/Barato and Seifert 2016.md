# Barato and Seifert (2016): cost and precision of Brownian clocks

**Source:** Andre C. Barato and Udo Seifert, "Cost and Precision of Brownian Clocks," *Phys. Rev. X* **6**, 041053 (2016), [doi:10.1103/PhysRevX.6.041053](https://doi.org/10.1103/PhysRevX.6.041053); [arXiv:1610.07960](https://arxiv.org/abs/1610.07960) (v2, January 2017).

**Reading status (29 November 2026).**
- *Read in full* (arXiv v2 LaTeX source): the main text (Secs. I–IV), Appendix A on stochastic protocols (the two-state model and the general theory) and the statement of Appendix B.
- *Not checked:* the derivations in Appendix C and the numerical minimizations. Equation labels below are the source labels, because the arXiv numbering was not rendered.

## Model and results

**Fuel-driven clock (Sec. II).**
- *Model.* A ring of N states with arbitrary rates k_i^±. The clock reads X, the net number of N→1 transitions.
- *Cost and precision.* Affinity A = ln(Γ₊/Γ₋). The cost is C = ⟨X⟩A (Eq. "cost"), and the uncertainty is ε² = Var X/⟨X⟩² = 2D/(J²𝒯).
- *Uncertainty relation (Eq. "ineq").* C·ε² ≥ (A/N)·coth(A/2N) ≥ max(2, A/N). It is cited from Barato–Seifert 2015, and uniform rates are optimal at fixed A.
- *State-count floor.* The A/N branch gives ε² ≥ 1/(N⟨X⟩) at any affinity. A precise clock needs many elementary steps N⟨X⟩, whatever the fuel.
- *Minimum affinity.* A_min = 2N·arccoth(⟨X⟩Nε²).
- *Scope.* C·ε² ≥ 2 holds for any multicyclic network (Sec. IV). The N-dependent form is stated for the ring.

**Protocol-driven clock (Sec. III).**
- *Model.* The same ring, with energies E_i(t) and barriers B_i(t) varied periodically, or by stochastic jumps at rate γ in the analysed version.
- *Detailed balance at each protocol value.* At each fixed protocol value the rates satisfy detailed balance ("For fixed t the rates fulfill detailed balance"). Work enters only when the protocol changes (Eq. "Slim": σ = γ Z⁻¹ Σ_α e^{−E_α}(E_{α−1} − E_α)).
- *Same as our passive class.* This is exactly the repository's **passive** class. It matches Appendix A's general theory with 𝒜ⁿ = 0 in Eq. "gendet".
- *Results.*
  - The minimum of C·ε² at N = 3 is ≈ 1.3365, below the fuel-driven floor of 2.
  - Simple profile (Eq. "prodfor1"): C·ε² = [1 + e^{−E}(N−1)]E / [(N−1)(1−e^{−E})] ≈ E/N when e^E ≫ N ≫ E. It tends to 0.
  - Optimal profile: C·ε² ∼ N⁻²; at N = 64, C·ε² ≈ 0.0047.
- *Mechanism.* Internal relaxation is fast compared with the protocol, and one barrier is effectively infinite. The particle is carried along by the protocol, so current and dispersion are those of the protocol's own unidirectional random walk.
- *Protocol cost (Discussion).* If the entropy production of generating the protocol is counted, the full bipartite process is again fixed-force driven and C·ε² ≥ 2 is restored. The authors argue that the protocol's cost is irrelevant when it is "truly external" (daylight, an applied field).

**Hourglass or relaxation timers.** These are not analysed. The paper's protocol-driven clock follows an external timer; it does not generate time internally.

## Comparison grid

| Item | This paper |
| --- | --- |
| Input dynamics | None (Sec. II), or a unidirectional periodic/stochastic protocol (Sec. III) |
| Feedback onto signal | None |
| Performance measure | Clock uncertainty ε² of a counted current |
| Resource | Free energy consumed (fuel), or work done by the protocol |
| Device class | Ring of N states; passive (detailed balance at each protocol value) versus fixed affinity |
| Operating conditions | Steady state or periodic steady state; long-time limit |
| Optimality type | Proved bound for fixed force; explicit constructions plus numerical minimization for the protocol case |

## Relationship to this project

**The ordering is the opposite of our numerics.** At fixed N and fixed cost, passive (protocol-driven) clocks beat fuel-driven clocks in C·ε². The paper establishes this by explicit construction, not by a bound. This is a published passive-versus-driven comparison in which **passive wins**.

**Why it need not transfer.** The protocol is unidirectional: it carries its own arrow of time and timing information, and the passive device only follows it. In our setting the input is the symmetric telegraph, which is reversible (σ_X = 0) and carries no timing between flips. Timing over the window h must then be generated inside the device between flips.

**What a separation theorem should use.** A theorem that driven devices strictly beat passive ones must therefore use the reversibility of the input. It cannot hold for general inputs, and this paper is the counterexample class.

**State count versus fuel.** For fuel-driven unicyclic clocks, fuel cannot replace states: ε² ≥ 1/(N⟨X⟩) holds even at infinite affinity. Fuel buys directionality, while N limits the number of elementary steps.
