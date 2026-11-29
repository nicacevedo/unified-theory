# Lahiri, Sohl-Dickstein and Ganguli 2016 — precision × speed ≤ power for slowly driven reversible channels

Subhaneil Lahiri, Jascha Sohl-Dickstein and Surya Ganguli, *A universal tradeoff between power, precision and speed in physical communication*, [arXiv:1603.07758v1](https://arxiv.org/abs/1603.07758), 24 March 2016 (only version; no journal reference is listed on arXiv, and none was found in this search).

**Reading scope (29 November 2026).** The arXiv v1 PDF text (15 pages) was read for: §§I–V (setup, friction tensor, friction–Fisher inequality, main inequality), §VI.1 (overdamped oscillator), §VII (discussion), and Appendices E (non-equilibrium steady-state channels, opening only) and F (finite-speed corrections). Appendices B–D, G and H were not read. No derivation was re-checked beyond following the main-text steps.

## Setting and result

- **Channel (Eqs. 1–2).** A finite Markov chain with rates K(λ) obeying detailed balance with respect to π(λ) ∝ e^{−βE(λ)}. The signal λ(t) modulates the energies. This is the passive class of this repository, with work done by the signal.
- **Signal.** A deterministic, slowly varying trajectory. Results hold to leading order in a derivative expansion (the slow-signal regime, Appendix C). There is no stationary random-signal ensemble.
- **Power (Eqs. 3–4).** In the slow regime the excess power is P_ex = g(λ)λ̇². The friction is g = k_BT ∫₀^∞ ⟨δφ(0)δφ(t)⟩ dt, the integrated force autocorrelation.
- **Friction ≥ Fisher (Eq. 6).** In the eigenbasis, g = k_BT Σ_a τ_a(η_a·δφ)² ≥ k_BT τ_min F. Here τ_min is the fastest relaxation time that couples to the signal, and F is the Fisher information of π(λ).
- **Main inequality (Eq. 9).** Prec(λ̂)·λ̇² ≤ P_ex/(k_BT τ_min) for any unbiased estimator λ̂ of the **current** signal from one sample of the channel state.
  - Equality holds for a single coupled mode, for example the overdamped oscillator (Eq. 13).
  - Appendix F shows that finite-speed corrections to the Fisher information are higher order in λ̇.
- **Non-reversible channels (Appendix E).** An extension with a modified friction tensor, not read in detail.
- **Explicitly open (§VII).** The authors list "estimating … the temporal history of a signal from the instantaneous channel state" as a future extension.

## Relationship to the conjectures

- **Same structure, different target.** Dissipation is written as a mode sum weighted by relaxation times, and a single mode saturates the bound. This parallels the repository's [weak-coupling retention proposition](../03_Theory/Weak-coupling%20retention.md) and [Chen and Limmer (2026)](Chen%20and%20Limmer%202026.md). But the target is the current signal (h = 0) in the slow-signal limit, not X_{t−h}.
- **Not device-independent.** The bound contains the device time τ_min. It is therefore not of the form J_h/4 ≤ G(rh)·b. In our stationary telegraph setting, the h = 0 bound J₀/4 ≤ b is already device-independent and holds at all couplings.
- **Different accuracy measure.** Unbiased-estimator precision for a continuous parameter is not the Bayes MSE for a ±1 target. A telegraph signal also violates the slow-signal assumption, because it jumps.
- **No implication** for A at h > 0, for B, or for C. Appendix E's non-equilibrium extension was not read closely enough to assess C.

## Research implication

Cite this paper as related prior art for mode-weighted dissipation and single-mode saturation in current-signal estimation. The authors leave delayed-target estimation explicitly open, as of v1.
