# Becker, Mugler and ten Wolde 2013 — a dissipative, delay-tuned receptor predicts oscillating signals best

Nils B. Becker, Andrew Mugler and Pieter Rein ten Wolde, *Prediction and Dissipation in Biochemical Sensing*, [arXiv:1312.5625v1](https://arxiv.org/abs/1312.5625), 19 December 2013 (only version; no journal reference is listed on arXiv). It is distinct from their 2015 PRL, which has its own [note](Becker%20et%20al%202015.md).

**Reading scope (29 November 2026).** The arXiv PDF text (9 pages) was read for: the main text (setup, dissipated heat Eqs. 3–6, predictive information Eq. 7, high-copy limit Eqs. 8–9, Figs. 2–4, discussion) and the appendix section "Dissipative prediction and Markovian driving" (Eqs. A24–A26). The remaining appendix derivations and simulation details were not read. No result was reproduced.

## Setting and results

- **Module (Eq. 1).** Ligand is inserted at rate α(t) and removed at rate β, and binds N receptors with rates γ and μ.
  - Each reaction is elementary, so at constant α the system is in detailed balance (Eq. 3). It is passive in this repository's sense.
  - For β ≫ γν₀ the ligand is unperturbed by binding, so the input is effectively autonomous.
- **Dissipation (Eqs. 4–6).** In the periodic state, the work done by the varying input equals the heat dissipated by binding, W = Q_bind. This is the same accounting boundary as this repository's signal work.
- **Signal.** Mainly a sinusoid α(t) = α₀[1 + ρ cos ωt] with random phase. Fig. 4 also uses two-state signals with Gamma-distributed waiting times and a noisy damped oscillator.
- **Task (Eq. 7).** I[n(t); α(t+τ)], the information about the **future** input.
- **High-copy limit (Eqs. 8–9).**
  - The mean response is a first-order filter with lag Λ = tan⁻¹(ω/μ)/ω. The heat per cycle (Eq. 8) is maximal at μ = ω.
  - To leading order in ρ, I = (ρ²ν₀/4)[((μ/ω)²cos ωτ − (μ/ω)sin ωτ)/(1 + (μ/ω)²)]² (Eq. 9).
  - Eq. 9 has a local maximum at μ*/ω = sin ωτ/(1 + cos ωτ), which becomes global beyond τ_c = T cos⁻¹(1/3)/(2π) ≈ 0.2T.
  - So the information-optimal relaxation rate is **tuned to the forecast interval**, and at long horizons the optimal receptor is the maximally dissipating one.
- **Markovian inputs (Fig. 4A; appendix Eqs. A24–A26).** For a Markov input without feedback, n ↔ α ↔ α_τ is a Markov chain. Then I[n; α_τ] ≤ I[n; α], and only p(n | α) matters for prediction. For the random telegraph (k = 1) the effect is absent. The authors state that memory "has no intrinsic value" for predicting Markov inputs.

## Relationship to the conjectures

- **Prediction.** Their Markov-input argument is the information-theoretic counterpart of the repository's device-by-device prediction identity C_future(u) = e^{−2ru}C₀. Retention (h > 0) is different, and the paper does not treat past targets.
- **Delay-tuned single mode.** Their oscillating-signal effect works through memory. The receptor tracks α(t − Λ), and for a periodic signal the past mirrors the future. The optimal rate then depends on the target time, much as in G(rh), where a single relaxation mode is tuned to the delay. The setting differs: the signal is non-Markov, the target is future, and nothing is held fixed in dissipation. Heat is a by-product, not a constraint, and information per unit heat is not optimized.
- **No bound.** The paper gives no inequality relating information to dissipation. It neither implies nor contradicts A, B or C.

## Research implication

This is related prior art for "the relaxation rate tuned to the target time is information-optimal" in a passive receptor, with the accounting boundary set at signal work. It is not a dissipation-constrained or class-wide result.
