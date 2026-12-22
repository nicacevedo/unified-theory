# Claim completion handoff — 22 December 2026

The research phase requested after the final critical assessment. This directory collects actual proof reconstruction, new restricted results, executable exact checks and a shared register rather than another strategic reassessment. It is isolated on a new branch based on Conversation A; main, Conversation A and Conversation B are not modified.

## Start here
- [Claim register](claim_register.md): closure stages and precise outstanding obligations.
- [Rare observations](rare_observations.md): two cap-free proofs, model boundaries and independently reconstructed S9 lower asymptotics (credited to prior work).
- [Controlled toggle](controlled_toggle.md): rechecked no-go, rational finite four-state point and independently gated comparison, new gate-contrast and joint hold/rate/field necessary inequalities.
- [Constitutive ordering](constitutive_ordering.md): exact ordering proof, new finite dwell/gap criterion, finite-slew negative witness.
- [Substitution and pulse](substitution_and_pulse.md): scoped transcript composition certificate, scalar finite-memory reconstruction and outstanding gaps.
- [Source snapshot](source_snapshot.json): retrieved source refs, paths and Git blob hashes across branches (local scratch paths identify the verification session, not repo paths).
- [Verification log](verification_log.txt), [checker](check_priority_claims.py), and [numerical candidate](search_candidate.json). The checker requires Python 3 and SymPy. Run from this directory: python check_priority_claims.py. It uses exact rational probability and log enclosures; decimal outputs are rounded. Historical scripts in snapshot can also be recovered by their blob hashes. Seven inherited check runs exited zero. The numerical optimizer is optional, not proof of optimality; the checker independently verifies the rounded candidate.

## Scientific judgment
The strongest immediately defensible publication target is RO1/RO2, because of the explicit S11 open questions. Reconstructed proofs and finite checks are not independent human review, nor do they establish no later paper has solved them. The new toggle point lowers the earlier isolated example's rate-duration requirement by >349 times at common error thresholds, but is still extraordinarily expensive kinetically; the gate-contrast and hold-rate-field bounds specify why speed and control matter. The constitutive result now predicts the sign of work ordering at finite dwell and gaps and gives a bounded-slew witness, within the matched model; complete physical cost remains open. Pulse frontiers and full joint physical substitution are only partially audited. No result is labeled peer-reviewed or scientifically closed, and no publication or merge is attempted. Lean was not available and no formal Lean verification was performed.
