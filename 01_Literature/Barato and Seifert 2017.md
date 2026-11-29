# Barato and Seifert (2017): coherence of biochemical oscillations is bounded by driving force and network topology

**Source:** Andre C. Barato and Udo Seifert, "Coherence of biochemical oscillations is bounded by driving force and network topology," *Phys. Rev. E* **95**, 062409 (2017), [doi:10.1103/PhysRevE.95.062409](https://doi.org/10.1103/PhysRevE.95.062409); [arXiv:1701.05848](https://arxiv.org/abs/1701.05848) (v2, June 2017).

**Reading status (29 November 2026).**
- *Read* (arXiv LaTeX source): abstract, Secs. II–III with their main equations, and the Conclusion.
- *Not read:* the case studies (Sec. IV) and the numerical-evidence appendices.

## Results

- **Coherence measure.** The first nontrivial eigenvalue of the generator is λ = −X_R ± iX_I. The coherence ratio is ℛ = X_I/X_R, and the number of coherent oscillations is ℛ/2π.
- **Unicyclic networks (Eq. "firstmain").** ℛ ≤ cot(π/N)·tanh[A/(2N)] for a ring of N states with affinity A.
  - Uniform rates are optimal. This is shown analytically for N = 3 and numerically up to N = 8.
- **Multicyclic conjecture (Eq. "secondmain").** ℛ ≤ f(A*, N*) ≤ A*/(2π), where the cycle (A*, N*) maximizes f.
  - The authors present it as a conjecture supported by numerics. [Pietzonka and Coghi (2024)](Pietzonka%20and%20Coghi%202024.md) cite a later proof (Kolchinsky, Ohga and Ito, PRR 6, 013082, 2024), which was not checked here.
- **Consequences.**
  - At equilibrium (A = 0) the spectrum is real, so ℛ = 0.
  - At infinite affinity, ℛ ≤ cot(π/N) ≈ N/π. Coherence is then limited by the number of states, not by fuel.
- **Scope.** The results are stated for autonomous oscillators. Oscillators coupled to an external periodic signal are left as future work (Conclusion).

## Comparison grid

| Item | This paper |
| --- | --- |
| Input dynamics | None (autonomous) |
| Performance measure | Spectral coherence ratio ℛ (number of coherent oscillations) |
| Resource | Cycle affinity and cycle length, not the entropy-production rate |
| Device class | Arbitrary finite Markov chains (multicyclic case conjectured) |
| Optimality type | Bound proved for N = 3, numerical evidence otherwise; conjecture |

## Relationship to this project

- **Bounds both fuel and states, autonomously.**
  - Sustained oscillations need nonzero affinity: detailed-balance generators have real spectra.
  - Their coherence is capped by state count even at infinite affinity. This is the cleanest published statement of the form "fuel cannot replace state count", but only for autonomous oscillation.
- **Passive devices still have real spectra between flips.**
  - At fixed input a passive device's generator satisfies detailed balance, so its relaxation modes are real. This does not forbid timing: conditional means after a flip are sums of real exponentials with coefficients of either sign, so a passive device can still act as an "hourglass".
  - The paper therefore does not give a passive-versus-driven separation for timing a single interval.
- **Joint process.** The joint (input, device) chain of a passive device has cycle affinities only on cycles that contain input flips. The bound applies to that joint chain.
