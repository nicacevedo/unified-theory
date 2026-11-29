# Lan et al. (2012): energy–speed–accuracy trade-off in sensory adaptation

**Source:** Ganhui Lan, Pablo Sartori, Silke Neumann, Victor Sourjik and Yuhai Tu, "The energy–speed–accuracy trade-off in sensory adaptation," *Nature Physics* **8**, 422–428 (2012). [doi:10.1038/nphys2276](https://doi.org/10.1038/nphys2276); open copy [PMC3378065](https://pmc.ncbi.nlm.nih.gov/articles/PMC3378065/).

**Reading status (29 November 2026).** Main text read through a text extraction of the PMC copy (sections "Breakdown of detailed balance", "The energy cost of adaptation", "The energy–speed–accuracy tradeoff in E. coli chemotaxis"). Equations are images in that copy; equation forms below are as transcribed by the extraction and were not checked symbol by symbol against the PDF. Supplementary derivations were not read.

## Model

- Coarse-grained feedback loop (Eqs. 1–3): fast output activity a, slow control (methylation-like) variable m, input signal s. Two Langevin equations with noise strengths 2Δ_a, 2Δ_m and timescale separation ω_a ≫ ω_m.
- A parameter β in the m-dynamics (Eq. 3) interpolates between an equilibrium model (β = 0) and the fully adaptive linearised feedback F_m = −ω_m(a − a₀) (β = 1). Stability of the adapted state needs β > β_c (Eq. 4).
- Microscopic E. coli model: γ ≤ 1 suppresses reverse methylation/demethylation rates relative to equilibrium; γ = 1 is equilibrium.

## Results

- **Eq. 7 (main relation):** Ẇ ≈ c₀ σ_a² ω_m ln(ε₀/ε), with σ_a² = Δ_a/ω_a. Dissipation rate grows with adaptation speed ω_m and with the logarithm of adaptation accuracy 1/ε (ε = |1 − ⟨a⟩/a₀|).
- **Eq. 8 (E. coli):** ε ≈ ε₀ e^{−αΔW}: adaptation error falls exponentially in the dissipated energy per methylation cycle.
- **Statement:** for this negative-feedback architecture, "adaptation is necessarily a nonequilibrium process and it always costs (dissipates) energy"; "stable adaptation can only be achieved in a nonequilibrium system."
- Experiment: energy-starved cells adapt more slowly without losing accuracy.

## Assumptions and scope

Timescale separation; linearised coarse-grained feedback; an effective temperature for the coarse-grained energy unit; the cost is a *maintenance* cost of holding the adapted state against noise (a housekeeping-type cost), not a cost per bit about the stimulus. The task is returning activity to a stimulus-independent level after a step, not estimating a change in a stationary random signal. The paper does not describe adaptation as computing a derivative, and has no mutual-information measure.

## Relation to this repository

- **Temporal comparison (H2).** The a/m architecture is a two-timescale comparator: m stores a slow estimate of past input and a responds to the mismatch. This is the biological template for "two components with different timescales plus a comparison". It is close to, but not, an unsigned change detector for a telegraph input.
- **Cost (H1).** The no-go is architecture-specific: *feedback* adaptation cannot work at detailed balance. Sartori et al. 2014 show a *feedforward* equilibrium design that adapts, with the work supplied by the signal. So Lan et al. do not establish that temporal comparison needs device dissipation in the repo's setting, where signal flips can do the work. Their ln(1/ε) cost is a housekeeping term; in the repo's accounting such O(1) housekeeping would make capacity per unit dissipation vanish at weak coupling (cf. [Weak-coupling retention](../03_Theory/Weak-coupling%20retention.md)).
- No statement about weak coupling, second-order response or sign-invariant targets.

## Unresolved

The exact form of the β-term in Eq. 3 and the derivation of Eq. 7 (SI) were not checked. Follow-up analytic work (Wang, Lan and Tang, [arXiv:1505.07526](https://arxiv.org/abs/1505.07526)) was not read.
