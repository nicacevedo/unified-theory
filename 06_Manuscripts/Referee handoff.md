# Referee handoff — task-dependent physical resource theory

**Final author-side review packet, 30 November 2026 UTC.** Baseline e33a827975eb67d3e9a7c46cc070119e3ef42d67, plus the commit containing this handoff and S21–S22. Pin that commit for independent review; do not infer independent validation from the author's self-checks. This packet is not a submission or a claim of established originality.

## 1. Read the paper as one argument

Main manuscript: [Task-dependent resource frontiers](Task-dependent%20resource%20frontiers.md). Detailed proofs and computer certificates are in the linked theory notes. The central claim is deliberately restricted: for stationary finite devices, certain one-time tasks admit an exact posterior-resource design theory; explicit physical constraints change those designs; and a class of serial physical interfaces admits a richer exact resource-preserving representation. The new tagged-flow realization and binary co-design theorem close the logical loop with a solvable joint design example.

| Main claim | Required proof dependencies | Main evidence |
| --- | --- | --- |
| Exact posterior-resource minimum and finite realization | K8, S8a; local detailed balance, input autonomy, mean budgets, free rate/energy assignment | Transport proof, finite-support argument |
| Task-dependent architecture | S1–S3, S6–S7' | Exact frontier formulations and polynomial certificates, finite witness |
| Mechanism rather than substrate | S11–S12 | Additive energy and positive kinetic leakage, no necessary four-body stable-state term |
| Observation changes optimal design | S14–S15 | Common readout, exact lower/upper witness, only J0/P0 |
| Composition | S16–S19 | Exact joint/pair transform transfer, operational probes, approximation, counterexamples |
| Joint realization and co-design | S20–S22 | Necessary tagged flows, exact fully observed factorization, fixed-posterior binary optimum |

Other results (retention bounds, fuel restrictions, RC models, temporal parity, chemical examples, finite flag example) are supporting research, not required to be asserted as original contributions of this paper. Consider splitting the manuscript into a short core paper and a separate interface extension after the referee identifies its strongest original theorem; do not inflate the claim to universal computation.

## 2. Reproducibility checked in this revision

- GitHub main at start: e33a827. Source fetched through the GitHub connector. Direct container GitHub clone failed due to DNS; no full repository checkout was available.
- Reconstructed the exact two committed Python scripts and confirmed git hash-object equals the retrieved blob hashes: check_dynamical_interface.py c9f7302d01479e05faea125b7d24106722707685 (4556 bytes), check_temporal_transport.py 659b7c0f22ca825b1ebc808574ac416402d5314e (1141 bytes). Both ran successfully: 24 rational resolvent comparisons, work coefficients and activity, three counterexamples, and conditional transport checks.
- Reran the earlier local reconstruction of the common-readout polynomial certificate; 691 leaves, depth 19. This file was a reconstruction, not a byte-for-byte run of the full committed certify_interfaces.py.
- Executed the new check_joint_design.py: 60 rational binary generator cases, explicit strict work reduction by rational log enclosure, exact derivative identity, tagged-flow stationary balance and rate-cap strengthening. Script content was transferred to GitHub; verify its committed blob against the local tested Git hash 15cea62356f15b5a9349bb607d893922502982cd.
- Python/SymPy 1.14.0/NumPy 2.3.5 and Node v22.16.0 available. Lean, Lake and elan not found on PATH; no Lean verification. These exact finite checks are complementary to proofs, not proof of every universal quantifier. Earlier historical scripts were not all rerun in this revision. No experimental hardware validation.

Run from repository root with Python 3.9+ and SymPy/NumPy installed. See the full manuscript for the previous JS and certificate script list. The three newest scripts can be run directly:

    python 04_Experiments/check_dynamical_interface.py
    python 04_Experiments/check_temporal_transport.py
    python 04_Experiments/check_joint_design.py

For formal verification, if a Lean/Mathlib environment becomes available, prioritize finite algebra/measure-free lemmas (stationary flow balance, log-free resolvent identities, Bernstein coefficient checking), then convexity and compactness. Do not treat uncompiled Lean text or exact numeric assertions as a formal proof.

## 3. Specific independent review questions

1. Is the K8 work identity correct for autonomous nonreversible inputs with intrinsic source maintenance excluded? Verify exact equality, energy realization, graph support, irreducible approximation and extended-value endpoints.
2. Does finite-support compression retain exactly the required moments and prior? Check orbit-size bound, local/specialist mixtures, and all limits separately from finite-rate attainability.
3. Reproduce S7' certificate with negative control; distinguish near-equality H/P from exact equality. Check S11–S12 energy nonuniqueness, finite leakage and gross/net transfers. The separation does not require diagonal transitions or a stable-state four-body term.
4. Reproduce S15 using the same final four-state readout for J0/P0, include idle activity, distinguish the witness/lower bound from two global optima. Verify the nonuniform readout formulas and compensated energy boundary.
5. Check S16–S19 with nonreversible orientation, coincident rates, operational necessity at common labeled margins, TV constants and three-time counterexample. Ensure "minimal" refers only to the declared tests.
6. Check S20–S21 coupling orientation and tag reset term, visible-vs-total activity, rate caps, reciprocal support and exact common-rate factorization. In the hidden case the linear constraints are necessary only. Tag-conditioned entropy cannot be substituted for the base physical entropy.
7. Verify S22 stationarity, finite-rate domain, autocorrelation, log-ratio work, monotone derivative ratio and example. Its optimum is for a single bit, fixed posterior and fixed upstream mean activity, not arbitrary mixtures or hidden sensors. Readout is fixed and compensated.
8. Review the manuscript's logical organization and all citations. Decide which theorem merits central publication treatment and which examples belong in supplements.

## 4. Novelty and limits

Closest prior art already identified: Blackwell decision comparison; Censi co-design; Dechant fixed-activity transport; Boyd et al. modularity; cooperative sensing and downstream readout; kinetic facilitation; predictive-state/rational realization; biochemical copying. This revision added Matsumoto/Sagawa 2018 (thermodynamic sufficient statistics) and Govern/ten Wolde 2014 (sensing resource allocation). Relevant accessible descriptions/abstracts were checked, not exhaustive full-text review. The contribution to assess is the exact *combination and model-specific theorems*, not the general ideas of task dependence, copying costs, sufficiency or co-design. Separate independent proof review and primary-literature novelty search are required before submission.

The physical boundary remains intentionally explicit: chemostatted/autonomous sources and compensated readouts, stationary mean work/activity, ideal prepared labels, abstract finite configurations. No actual material technology, switching circuitry, observation implementation or complete lifecycle cost is derived. Source maintenance, fabrication and recovery cannot be universally inferred from the generator. Cross-substrate claims are not supported by the current paper.

## 5. Stop condition and next science

Freeze the author revision. The next evidence is an independent assessment of the proofs and originality. Correct its findings before adding more claims. If the core survives, the most valuable mathematical target is a genuinely sharp hidden-state posterior–temporal realization frontier or a tractable richer interface. S21 closes the fixed fully observed finite-state case as a constrained formulation; S22 solves one exact co-design optimization. The hard remaining part is a characterization with hidden states, variable order, actual admissible physical interactions and multiple time statistics, not the mere evaluation of a known generator. The next cross-substrate step must use justified component models and matched access/cost boundaries, not arbitrary numerical overheads. The current draft is adequate for an independent restricted-theory review; it is not yet an accepted or novelty-cleared paper.

## Updated reviewer gate

Pin fdcc216 for the completed second-agent review, and the commit containing this update for the author continuation. Include check_codesign_dominance.py and check_parallel_interfaces.py. Verify S22′ and S26 integral/optimal-rate arguments, S23–S25 mixed-law hierarchy and feedforward accounting, and the two previously unverified hidden-state K8/derivative claims. The new script passed locally with exact rational solves; expected Git blob hash 56ce4f5abfde8fd722cc3ba0d69d350f2023bf3b. Do not confuse mean resource and exact discrimination with practical fixed-tolerance complexity. The older handoff's baseline and review status refer to the historical snapshot.
