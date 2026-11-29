# Roldán and Parrondo (2010, 2012): dissipation from stationary trajectories via KL divergence

**Sources:**
- É. Roldán and J. M. R. Parrondo, "Estimating dissipation from single stationary trajectories," *Phys. Rev. Lett.* **105**, 150607 (2010); [arXiv:1004.2831](https://arxiv.org/abs/1004.2831). Journal reference taken from the citation in the 2012 paper (its ref. [9]) plus search metadata; the 2010 text itself was seen only through search snippets (abstract-level).
- É. Roldán and J. M. R. Parrondo, "Entropy production and Kullback–Leibler divergence between stationary trajectories of discrete systems," [arXiv:1201.5613](https://arxiv.org/abs/1201.5613) (January 2012). Published as Phys. Rev. E **85**, 031129 (2012) according to my recollection; **not verified** in this session (the arXiv page lists no journal reference).

**Reading status (29 November 2026).** 2012 paper: main text read through text extraction (Eqs. 2, 5–16; hidden-Markov and estimator sections skimmed). 2010 PRL: abstract-level only.

## Content (2012 paper)

- **Eq. 2 (data processing):** D[p(x,y)‖q(x,y)] ≥ D[p(x)‖q(x)].
- **Eq. 8:** for a nonequilibrium steady state, ⟨Ṡ⟩ = lim_{τ→∞} (k/τ) D(P[γ] ‖ P[γ̃]), the KL divergence between path probabilities and those of time-reversed paths.
- **Eq. 12:** ⟨Ṡ⟩ ≥ k d^X for any observed (coarse-grained) sequence X, where d^X is the KL rate between forward and reversed blocks (Eqs. 10–11). Equality when X determines the entropy production.
- **Eqs. 13–15:** for a Markov chain with local detailed balance and full state access, d^X = D₂^X equals the entropy production per step. The paper works with discrete-time sequences (the continuous-time ratchet is reduced to its embedded chain), so statements are per datum, not per unit time.
- Eq. 16: near equilibrium d ≈ Σ J²/(2p).

## Relation to this repository

- These are the closest checked sources for step 1 of the §4a bound (stationary path KL = entropy production, any coarse-graining gives a lower bound). The finite-window *equality* KL = h·σ for a continuous-time stationary jump process is the standard stationary path-weight identity; the 2012 paper states the long-time-limit form (Eq. 8) and the Markov per-step equality (Eqs. 13–15), not the continuous-time finite-window form verbatim.
- They do not consider mutual information, a bipartite sensor, or a statistic whose time-reversed law factorises. The §4a step — choosing the coarse-grained observable (X_tX_{t−h}, Z_t), whose reversed law is a product because the signal is autonomous, so that the KL becomes a mutual information — was not found here.
