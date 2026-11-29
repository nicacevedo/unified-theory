# Prior art: passive versus fuel-driven devices for temporal tasks

**Question (29 November 2026).** Is there an existing theorem that devices which satisfy detailed balance at each fixed input value ("passive": work enters only through input changes) are strictly worse than devices with fixed-input cycle affinities ("driven", fuelled) at a temporal inference or timing task with a fixed number of states?

**Search scope.**
- About eight web searches, plus full-text checks of the sources below.
- Existing notes were checked first: [Bo et al. 2015](Bo%20et%20al%202015.md), [Lan et al. 2012](Lan%20et%20al%202012.md), [Sartori et al. 2014](Sartori%20et%20al%202014.md), [Govern and ten Wolde 2014](Govern%20and%20ten%20Wolde%202014.md), [Lang et al. 2014](Lang%20et%20al%202014.md) and [Still et al. 2012](Still%20et%20al%202012.md).
- **No such theorem was found.** This is a limited search, so it is not evidence that none exists.

## What exists

**1. No-go results for *joint* equilibrium (a stricter class than passive).**
- *Bo et al. 2015* ("The equilibrium case", proved). If the whole sensor–memory chain is at equilibrium and there is no feedback, then I_n = 0. In the bipartite case the memory is also independent of the sensor.
- *Mehta and Schwab 2012* ("Energetic costs of cellular computation", PNAS 109, 17978; [arXiv:1203.5426](https://arxiv.org/abs/1203.5426)). The appendix "Energy consumption is required for signaling" proves that entropy production vanishes iff Δk₂ = 0. In that limit the downstream count is insensitive to the ligand, so the estimator's uncertainty diverges. Read: the discussion and the appendix (LaTeX source).
- *Why these are stricter than passive.* A passive device driven by a telegraph is generally *not* jointly at equilibrium. Input flips do work whenever the device's energies depend on the input (Bo et al.'s proof implies that a bipartite, no-feedback joint equilibrium needs an input-independent device law). These results therefore do not separate passive from driven devices.

**2. A published comparison in which passive wins.**
- *Source.* [Barato and Seifert 2016](Barato%20and%20Seifert%202016.md) compare clocks with detailed balance at each protocol value and work from protocol jumps against fixed-affinity clocks.
- *Result.* The protocol-driven clocks reach C·ε² → 0 at large N, and C·ε² ≈ 1.34 < 2 already at N = 3.
- *Mechanism.* The protocol is unidirectional and supplies the timing.

**3. Equivalence at the level of one-time statistics.**
- *Source.* Raz, Subaşı and Jarzynski, "Mimicking Nonequilibrium Steady States with Time-Periodic Driving," Phys. Rev. X 6, 021022 (2016) ([doi:10.1103/PhysRevX.6.021022](https://doi.org/10.1103/PhysRevX.6.021022), confirmed through Crossref; [arXiv:1509.06323](https://arxiv.org/abs/1509.06323)). Read: abstract, introduction, section outline and remarks in the LaTeX source. The construction was not checked.
- *Result.* For any NESS on a graph, a time-periodic detailed-balance rate matrix W(t) on the same graph reproduces the time-averaged occupation probabilities, edge currents and edge entropy-production rates.
- *What is not matched.* Fluctuations and relaxation are not matched; the authors only mention that the non-uniqueness "might be used" to match them.
- *Protocol.* The protocol is deterministic and periodic, so it is again time-asymmetric.
- *Follow-up (search summary only, not read).* Busiello, Jarzynski and Raz (NJP 2018) report for 1D diffusions that periodic driving always dissipates more than the matching NESS, with a gap that can be made arbitrarily small.

**4. Hourglass versus free-running clocks.**
- *Source.* Pittayakanchit, Lu, Chew, Rust and Murugan, "Biophysical clocks face a trade-off between internal and external noise resistance," eLife 7, e37624 (2018).
- *Result (abstract and search summary only).* Free-running oscillators resist external (input) noise better. Hourglass (point-attractor, signal-driven) clocks resist internal noise better.
- *Gap.* No thermodynamic accounting was seen. Not read in full.

**5. State-count limits on timing that do not involve detailed balance.**
- *Aldous–Shepp (cited from memory, not re-read).* For any phase-type distribution with n transient phases, CV² ≥ 1/n, with equality only for the Erlang distribution (Aldous and Shepp, "The least variable phase type distribution is Erlang," Stochastic Models 3, 467–473, 1987).
- *Erlang is passive-reachable.* The Erlang optimum is a unidirectional chain, which is a tree. A tree supports detailed balance for any rates, so a steep downhill energy staircase approaches it in the passive class. The cost is the staircase depth, paid as work when an input flip resets the landscape.
- *Not checked.* This consequence is our observation; its cost has not been checked.

**6. Leads not followed up (abstract level only).**
- *Zhao, Hartich and Godec*, "Emergence of Memory in Equilibrium versus Nonequilibrium Systems," PRL 132, 147101 (2024). Memory in coarse-grained observables appears under different timescale conditions in reversible and driven hidden dynamics.
- *Falk, Strupp, Scellier and Murugan*, [arXiv:2312.17723](https://arxiv.org/abs/2312.17723) (2023/2025). A search snippet claims that non-monotonic memory kernels require broken detailed balance; the abstract does not state this, so it is unverified.
- *No-pumping theorems* (Rahav, Horowitz and Jarzynski 2008; Chernyak and Sinitsyn 2008). They constrain which periodic protocols of detailed-balance systems generate currents. Not re-read.

**7. Quantum reservoirs (checked to exist).**
- *Source.* Cenedese, Manzano, Giorgi and Zambrini, "Energetic Cost of Temporal Information Processing in Quantum Reservoirs," [arXiv:2608.08279](https://arxiv.org/abs/2608.08279) (v1, 8 August 2026; quant-ph). Abstract only.
- *Claims.* In a weakly interacting spin reservoir, the average switching work for encoding inputs has an analytical form set by local unit responses. Interactions mostly redistribute the information (memory, nonlinearity) at little work cost, so cost and performance correlate oppositely for linear and nonlinear benchmarks.
- *Relevance.* The input-switching work it studies is the analogue of our passive-device cost. It contains no fuel-driven comparison.

## Implications for a separation theorem

1. **Input reversibility is essential.** Any theorem that driven devices strictly beat passive ones must use the reversibility of the input (σ_X = 0 for the symmetric telegraph). With an irreversible input the opposite ordering is published (item 2).
2. **The passive class contains hourglass timers.** A line of states tilted in opposite directions by the two input values is one example. A separation must therefore be quantitative, at fixed N and fixed work, not a no-go statement. Item 5 suggests checking such tilted-line passive devices against the numerical passive frontier before conjecturing a strict gap. This is a suggestion and has not been tested.
3. **Fuel does not replace state count in the known autonomous results.** Barato–Seifert 2016 gives ε² ≥ 1/(N⟨X⟩); Barato–Seifert 2017 gives ℛ ≤ cot(π/N). [Pietzonka and Coghi 2024](Pietzonka%20and%20Coghi%202024.md) prove bounds that are tight only as M → ∞. None of these addresses input-driven inference.
