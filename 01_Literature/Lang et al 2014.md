# Lang et al. 2014 — thermodynamics of statistical inference by cells

Alex H. Lang, Charles K. Fisher, Thierry Mora and Pankaj Mehta, *Thermodynamics of Statistical Inference by Cells*, Phys. Rev. Lett. **113**, 148103 (2014), published 3 October 2014, [doi:10.1103/PhysRevLett.113.148103](https://doi.org/10.1103/PhysRevLett.113.148103) (metadata checked through Crossref). Preprint: [arXiv:1405.4001v3](https://arxiv.org/abs/1405.4001), 6 October 2014.

**Reading scope (29 November 2026).** The main text of arXiv v3, pp. 1–3 (Eqs. 1–6 and the start of the results on the three-state receptor), was read from extracted PDF text. The remaining figures, the L-state results and the supplement were not read.

## Model and results

**Model.**
- *Task.* A receptor senses a **constant** ligand concentration c over a long window T. The cell estimates c from the time series of signalling and non-signalling intervals.
- *Accuracy.* Measured by the uncertainty ⟨(δc)²⟩/c² = (1/N)[1 + ⟨(δτ_S)²⟩/τ_S²] ≡ E/N (Eqs. 1 and 4). E = 2 is the Berg–Purcell equilibrium limit and E = 1 is maximum likelihood.
- *Receptors.* Ring-shaped Markov receptors with L+1 states, driven around the ring by, for example, ATP hydrolysis.
- *Cost.* The steady-state entropy production e_p = Σ p_i k_ij ln(k_ij/k_ji) = J ln γ (Eqs. 5–6).
- *Optimization.* Over rates at fixed sampling rate and specificity, using an analytic ansatz checked by simulated annealing.
- *Result.* Lower uncertainty always requires more entropy production; the receptor approaches Berg–Purcell at low dissipation.

## Comparison grid

| Item | This paper |
| --- | --- |
| Input dynamics | Static concentration (no signal dynamics) |
| Feedback onto signal | Not applicable |
| Performance measure | Relative variance of a concentration estimator from a long trajectory |
| Resource | Steady-state entropy production rate of the receptor |
| Device class | Restricted: ring receptor architectures |
| Operating conditions | Nonequilibrium steady state |
| Optimality type | Numerical optimization within the architecture (analytic ansatz) |

**Specific questions.**
- (i) *A bound on information about a delayed input in terms of dissipation:* **no.** There is no time-varying input.
- (ii) *A delay-dependent factor:* **no.**
- (iii) *Driving cannot help retention near equilibrium:* **no.** Here driving *helps*: the estimator improves from Berg–Purcell towards maximum likelihood. But this concerns trajectory-based estimation of a static parameter, not single-state retention of a moving signal.
- (iv) *Prediction identity:* **no.**

## Relationship to this project

- **Related, but different task.** Related work on dissipation versus estimation accuracy, with a different task: static parameter estimation from a trajectory.
- **A boundary for our claims.** It shows that driving can improve trajectory-based estimation. Any claim in this repository that "driving does not help" must therefore stay restricted to its setting: single-state readout, autonomous telegraph signal, equilibrium base, and the weak-coupling limit.

## Research implication

- Cite it as background only.
- It does not bear on the retention frontier or the current-target bound beyond the qualitative message that "accuracy costs dissipation".
