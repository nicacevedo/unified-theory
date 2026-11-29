# Roldán, Neri, Dörpinghaus, Meyr and Jülicher (2015): decision making in the arrow of time

**Source:** Édgar Roldán, Izaak Neri, Meik Dörpinghaus, Heinrich Meyr and Frank Jülicher, "Decision Making in the Arrow of Time," *Phys. Rev. Lett.* **115**, 250602 (2015), published 16 December 2015; [arXiv:1508.02018](https://arxiv.org/abs/1508.02018). Details checked against search results (arXiv listing and the MPI-PKS highlight PDF).

**Reading status (29 November 2026).** Main text read through text extraction of the ar5iv rendering (Eqs. 1–13). Supplement not read.

## Content

- An observer of a stationary Markov trajectory decides between "forward" and "time-reversed" with Wald's sequential probability ratio test. The log-likelihood ratio equals the path entropy production, L(t) = ΔS_tot[X_t]/k (Eq. 3).
- **Eq. 4/6:** mean decision time in terms of thresholds, error probability α and the entropy production rate, with an excess (overshoot) term.
- **Eq. 8 (small α):** σ ≃ L(1−2α)/⟨τ_dec⟩ with L = ln[(1−α)/α]. **Eq. 9:** σ ≥ D[→‖←]/⟨τ⟩ for any test, using optimality of the SPRT. Decision time diverges near equilibrium.
- **Eqs. 10–13:** first-passage and decision-time fluctuation theorems (translational invariance needed for Eq. 10).
- No mutual information and no sensor coupled to a signal.

## Relation to this repository

- Close in spirit to §4a of the [temporal change note](../03_Theory/Temporal%20change%20detection.md): distinguishing time directions within a window costs entropy production, roughly σ·time ≳ the KL needed. The repo's bound applies this logic to a *sensor's* information about a temporal feature of an autonomous input. Here the observer has the full trajectory, the target is the time direction itself, and the quantities are decision times, not mutual information. Not the same result.
