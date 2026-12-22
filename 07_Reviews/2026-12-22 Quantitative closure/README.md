# Quantitative closure follow-through — 22 December 2026

This branch extends the December 22 claim-completion branch (base 59618e32f9616033fb16e9980a5de1aac95cd550) in response to the subsequent reviewer. It is not a scientific closure or merged release.

- [Controlled frontier](controlled_frontier.md): optimized common-reference KL bound (certified threshold at KT=20, error .005: 2.4923–2.4924), new singleton cross-rate concentration bound (KT>=6.916e6 for the earlier witness, not all four-state mechanisms), and earlier cyclic field/variation restrictions consolidated without claiming novelty.
- [Constitutive frontier](constitutive_frontier.md): exact all-dwell relaxation threshold; certified continuous finite-slew work reversal at slew 10, 20,000-fold lower than earlier witness at a longer horizon.
- [RO publication gate](ro_publication_gate.md): theorem-level attribution, review checklist and reproducibility map; private manuscript not committed.
- [Claim dependencies](claim_dependencies.json): additive machine-readable cross-branch ledger.
- [New exact checker](check_strengthening.py) and [recorded results](verification_log.txt): run python check_strengthening.py from this directory (Python 3.12, SymPy 1.14.0; imports preceding certified checker). Numerical search scripts search_slew.py and search_toggle.py require SciPy/NumPy; run independently, not proof of global optimality. Rounded witnesses are separately certified. Search output for slew is included.
- Existing prior checker and proof notes remain unchanged. No human expert, Lean certification, physical experiment, exhaustive novelty clearance, or general substitution completion claimed. The new inequalities are model-conditional necessary conditions, and the finite-slew witness is modeled net source work, not total expenditure.

The next mathematically discriminating problem is determining whether the concentration factor must grow with decreasing logical error for a four-state fixed-reactivity root, or whether a low-concentration construction can avoid it. The constitutive benchmark now permits much less extreme waveforms; impose common deadline and service precision before cross-mechanism comparisons. RO1/RO2 remain ready for independent human mathematical scrutiny, not final submission.
