# Das, Iyengar and Rao 2017 — receptor entropy production bounds current information; zero dissipation means no information about any time

Suman G. Das, Garud Iyengar and Madan Rao, *A universal lower bound on the free energy cost of molecular measurements*, Phys. Rev. E **95**, 062410 (2017), [doi:10.1103/PhysRevE.95.062410](https://doi.org/10.1103/PhysRevE.95.062410). Preprint: [arXiv:1608.07663](https://arxiv.org/abs/1608.07663), v1 27 August 2016, v4 17 May 2017. The journal reference was taken from the arXiv metadata and not checked against the journal page.

**Reading scope (29 November 2026).** The arXiv v4 PDF text (10 pages) was read for: §II (model), §III (Theorem III.1 and Lemmas III.1–III.3, statements and the proof of Lemma III.1), Corollary III.1, Theorem III.2, the statement of Theorem 3 (Eq. 18) in the appendix, and the discussion. The proofs of Lemmas III.2–III.4 and Theorem 3 were not checked.

## Model and results

- **Model (§II, Eq. 1).** A stationary bipartite Markov chain (X, Y). X is the signal and Y the receptor. Time is discrete, with a stated continuous-time limit.
  - **Unidirectional coupling:** signal transitions do not depend on Y, so the signal is autonomous.
  - The signal may be any finite Markov chain and need not be reversible.
- **Entropy split (Eq. 4).** σ = σ_x + σ_y. σ_x is the signal's own entropy production. σ_y = Σ P^α_i w^α_ij log(w^α_ij/w^α_ji) is the receptor (device) part.
- **Lemma III.1 (Eqs. 6–8).** The chain (8a)–(8c) gives σ_y ≥ l_Y = Σ_{α,β} P_α w_{αβ} D(P(·|α) ‖ P(·|β)). Step (8d) then gives σ_y ≥ P_min w_min Σ_{(α,β)} D(P(·|α) ‖ P(·|β)).
- **Theorem III.1 (Eq. 5).** I_ss = I(X_t; Y_t) ≤ c·σ_y/w_min, with c = 4Δ log 2 · N² (d_max w_max/w_min)^{2Δ}.
  - N is the number of signal states, Δ the diameter of the signal graph and d_max its largest out-degree.
  - The constant depends only on the signal, not on the receptor architecture.
- **Theorem III.2 (Eq. 17).** An additive variant, I_ss ≤ σ_y/w_min + log n_c.
- **Corollary III.1.** σ_y = 0 implies I_ss = 0. Moreover, σ_y = 0 if and only if P^α_i/P^α_j = w^α_ji/w^α_ij for every signal state α (conditional detailed balance, Eq. 16).
- **Theorem 3 (main-text Eq. 18; appendix statement read, proof not checked).** If σ_y = 0, then I(X_{t₁},…,X_{t_K}; Y_t) = 0 for every finite set of times, "past, present or future".

## Relationship to the conjectures

Use the frozen specification's symmetric telegraph signal, so σ_x = 0, σ_y = r·b, N = 2, P_min = 1/2 and w = r/2.
- **Lemma III.1 is the h = 0 case of conjecture A, with equality in step (8d).** For the telegraph, l_Y = (r/2)(1/2)[D(p₊‖p₋) + D(p₋‖p₊)] = r·J₀/4. Hence σ_y ≥ l_Y reads J₀/4 ≤ b. This identification was checked here; the paper does not state it in this form. It covers passive and driven devices alike, as does the repository's own proof.
- **Theorem 3 gives the b = 0 case of A at every delay, and more.** Zero device dissipation makes Y_t independent of the whole signal path at any finite set of times. The [conjecture module](../03_Theory/Nonlinear%20retention%20conjecture.md#a-stronger-candidate-the-jeffreys-retention-conjecture-numerical-28-november-evening) credits this case to [Bo et al. (2015)](Bo%20et%20al%202015.md). Das et al. state it explicitly for past, present and future times. Their hypothesis σ_y = 0 is weaker than total reversibility, because the signal itself may be out of equilibrium. Credit both.
- **Theorem III.1 is much weaker than A at h = 0.** For the telegraph, c = 16 log 2 and w_min = r/2, so I_ss ≤ 32 log 2·b ≈ 22·b. The repository's h = 0 bound is far tighter.
- **No delayed-target bound at b > 0.** The only statement about past values is the b = 0 one. There is no delay-dependent factor, no MMSE and no single-mode optimality.

## Research implication

Add this paper to the citations for the proved cases h = 0 (Lemma III.1, via the learning rate) and b = 0 (Theorem 3) of conjecture A. It does not address h > 0 with b > 0.
