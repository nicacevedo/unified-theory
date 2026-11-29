# Van Vu, Vo and Saito 2024 — entropy production bounds finite-lag correlation asymmetry with a factor τe^{−gτ}

Tan Van Vu, Van Tuan Vo and Keiji Saito, *Dissipation, quantum coherence, and asymmetry of finite-time cross-correlations*, Phys. Rev. Research **6**, 013273 (2024), [doi:10.1103/PhysRevResearch.6.013273](https://doi.org/10.1103/PhysRevResearch.6.013273). Preprint: [arXiv:2305.18000v3](https://arxiv.org/abs/2305.18000), 19 February 2024 (v1 29 May 2023). The journal reference was taken from the arXiv metadata.

**Reading scope (29 November 2026).** The arXiv v3 PDF text was read for: abstract, §I, §II (setup, Eqs. 1–6), §III A (the first main result, Eq. 7, and the remarks after it) and the opening of the quantum extension (Eqs. 8–12). The proofs (Appendix A), the saturable bound (Appendix A 2), the multi-observable variant (Appendix B) and the finite-time versions of the short-time bounds (Eqs. 13–14) were **not read**.

## Result

- **Setting (§II).** A finite Markov jump process with local detailed balance in its stationary state π. The generator W is assumed to have a basis of left eigenvectors ⟨v^l_n|, each normalized to unit Euclidean length.
  - σ is the total entropy production rate (Eq. 2) and γ the dynamical activity (Eq. 3). The dynamical state mobility κ (Eq. 4) satisfies κ ≤ γ/2.
  - g = −Re λ₂ is the spectral gap.
  - For an observable z = Σ_n z̃_n v^l_n, the norm is ‖z‖* = Σ_{n≥2} |z̃_n|.
- **Asymmetry (Eqs. 5–6).** δC^τ_ba = ⟨b(τ)a(0)⟩ − ⟨a(τ)b(0)⟩. It vanishes in equilibrium.
- **Eq. 7 (first main result).**

      |δC^τ_ba| / (‖a‖*‖b‖*)  ≤  τ e^{−gτ} σ / Φ(σ/2γ)  ≤  2τ e^{−gτ} √(σκ),

  where Φ is the inverse of u ↦ u tanh u.
- **Precursors (short-time limit τ → 0).** The paper generalizes Shiraishi, Phys. Rev. E **108**, L042103 (2023) (not read), and Ohga, Ito and Kolchinsky, Phys. Rev. Lett. **131**, 077101 (2023), [arXiv:2303.13116](https://arxiv.org/abs/2303.13116).
  - Ohga et al. main text pp. 1–4 were read. Their Eq. 3 bounds a normalized short-time asymmetry χ_ba by max_c tanh(F_c/2n_c)/tan(π/n_c), where F_c is the cycle affinity.
  - Their Application 2 applies this to "directed information flow" in a four-state receptor–protein model, giving |χ_ba| ≤ tanh(Δμ/8k_BT) (Eq. 12).
  - These are short-time, affinity-based statements, with no delay.

## Relationship to the conjectures

This is the closest result found so far that bounds a *finite-delay* two-time quantity by entropy production with an explicit delay-dependent factor. The mapping below was **derived here and has not been independently checked**.

Let (X, Z) be the frozen specification's joint chain, a = X and b = m_h(Z). Because the signal is autonomous and Markov, E[X_{t+h} | X_t, Z_t] = e^{−rh}X_t. Hence

    ⟨b(h)a(0)⟩ = E[X_{t−h} m_h(Z_t)] = C_h,    ⟨a(h)b(0)⟩ = e^{−rh} E[m₀ m_h] ≤ e^{−rh} √(C₀C_h).

Writing σ = r·b for the total entropy production rate, Eq. 7 gives

    C_h  ≤  e^{−rh} √(C₀ C_h)  +  2h e^{−gh} √(r b κ) · ‖X‖* ‖m_h‖*.

What this does and does not give:
- **The structure resembles the conjecture, but the inequality is device-dependent.**
  - X is a left eigenvector of the joint generator with eigenvalue −r. If that eigenvalue is simple, ‖X‖* = √(2n_Z), which grows with the number n_Z of device states.
  - ‖m_h‖* depends on the device's eigenvectors and can be large for non-normal generators.
  - g ≤ r, because −r is an eigenvalue.
  - So no device-independent factor such as G(rh) follows. The bound does **not** imply A or B.
- **Wrong functional.** It controls a linear correlation, not J_h. Passing to J_h would need the posterior Jensen step in the unfavourable direction.
- **Weak coupling.** Both sides are O(ε²) when σ = O(ε²), so the scaling is consistent. The constant is still device-dependent.
- **No contradiction.** Nothing here conflicts with A, B or C. The result covers passive and driven devices alike, so it says nothing about C.
- **A possible proof ingredient.** The split "delayed correlation = e^{−rh} × current correlation + EP-bounded asymmetry" is exact for autonomous Markov signals. A device-independent bound on the asymmetry term, normalized by C_h rather than by spectral norms, would be a route to A. The [failed routes](../03_Theory/Nonlinear%20retention%20conjecture.md#a-stronger-candidate-the-jeffreys-retention-conjecture-numerical-28-november-evening) in the conjecture module do not include this one. It remains untested.

## Research implication

Record this as related prior art: a delay-dependent factor τe^{−gτ} times √(σκ), with spectral normalizations. Before treating the asymmetry route as new, read Appendices A–B, in particular the saturable bound in A 2, and the finite-time Eqs. 13–14.
