# Kawai, Parrondo and Van den Broeck (2007): dissipation as relative entropy

**Source:** R. Kawai, J. M. R. Parrondo and C. Van den Broeck, "Dissipation: The Phase-Space Perspective," *Phys. Rev. Lett.* **98**, 080602 (2007). [doi:10.1103/PhysRevLett.98.080602](https://doi.org/10.1103/PhysRevLett.98.080602); preprint [arXiv:cond-mat/0701397](https://arxiv.org/abs/cond-mat/0701397) (15 January 2007). Bibliographic details checked against search results (journal, volume, article number, DOI) and the arXiv page (authors); the journal version itself was not opened.

**Reading status (29 November 2026).** Main text of the arXiv version read through text extraction (Eqs. 2–8 and the Brownian examples). Not audited line by line.

## Content

- **Setting:** deterministic, time-reversible Hamiltonian dynamics of an isolated system driven by a protocol λ_A → λ_B. The forward process starts in canonical equilibrium at λ_A; the backward process starts in canonical equilibrium at λ_B and runs the reversed protocol.
- **Eq. 5:** ⟨W⟩ − ΔF = kT D(ρ(q,p,t) ‖ ρ̃(q,−p,t)), at any intermediate time t, where ρ̃ is the backward-process density.
- **Eq. 8a/8b:** for any coarse-graining of phase space into cells, ⟨W⟩ − ΔF ≥ kT D(ρ_j ‖ ρ̃_j): relative entropy is a lower bound on dissipation (data processing).
- Stochastic dynamics appear only in numerical examples (overdamped Langevin particle). Discrete-state jump processes and nonequilibrium steady states are **not** treated.

## Relation to this repository

- The repo's [temporal change bound](../03_Theory/Temporal%20change%20detection.md) (§4a) uses the stationary-path version: for a stationary Markov jump process, KL(forward path law ‖ reversed path law) over a window h equals h·σ. Kawai et al. give the *driven-Hamiltonian, transient* version of "dissipation = KL(forward ‖ backward)" plus the coarse-graining inequality. They are a correct conceptual citation for "KL between forward and backward ensembles = dissipation" and "coarse-graining gives a lower bound", but they do **not** state the stationary jump-process identity. For that, cite Roldán and Parrondo (see [Roldan and Parrondo 2010-2012](Roldan%20and%20Parrondo%202010-2012.md), 2012 Eqs. 8 and 13–15) or the path-integral entropy production of Lebowitz–Spohn / Gaspard (not read here).
- No information about any signal or sensor appears.
