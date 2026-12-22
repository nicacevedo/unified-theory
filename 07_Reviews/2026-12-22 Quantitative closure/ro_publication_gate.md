# RO1/RO2 publication gate and reproducibility map

22 December 2026. The private manuscript "Cap-independent thermodynamic bounds on prediction from rare observations" was prepared separately for review; no manuscript text is uploaded to this repository, consistent with keeping unpublished writing separate. No submission, author contact or priority claim is authorized by this audit.

## Theorem crosswalk
- Antecedent: Andrey V. Dobrynin and Anastasia Stroujkova, arXiv:2611.20248v1, 15 November 2026, https://arxiv.org/abs/2611.20248, especially supplement S1, S4–S11. Verified S11: two-state cap removal at all accuracy, and general cap removal at perfect accuracy, are explicitly left open. Imperfect-accuracy cap-free general bound already available.
- RO1: scalar pathwise occupancy barrier replaces the earlier cap. Memory-only readout. At most two retained states; stationary law need not be unique. Supremum over rates at fixed f is leading-order sharp without a fixed power cap. The low-budget quadratic result concerns the optimized capacity over models with P<=B.
- RO2: coarse paired flux inequality, clipped logarithm, bias budget, frozen stochastic resolvents and tail comparison yield C_(Z,M)<=eta(7f+4P_m/theta)/(r ln(r/f)), L>=10, no uniform bound on rates or finite order. Perfect accuracy is the salient unresolved antecedent case. Check entropy signs and unit conventions explicitly.
- Lower orders: original antecedent two-state copy and three-state record constructed with fixed forward rates and reverse affinity; prior file rederives stationary leading orders. Do not claim these topology/threshold results as new.
- Prediction: C_O=E[E(Y|O)^2]; for fixed finite tau, q=e^(-r tau), (q²/2) C_O<=I(Y_future;O)<=Phi(q) C_O, Phi(s)=((1+s)ln(1+s)+(1-s)ln(1-s))/2. State both metrics and fixed parameters. r=2 gamma (environment flip at gamma); fixed r,theta,eta,E_s>0, finite tau. Power conversion uses P_m>=0; no acquisition-free theorem.
- No result automatically covers pulse access, timestamps, feedback, infinite/explosive generators, or free switching/preparation. Multiple physical channels may be log-summed for the inequality, not for a claim of exact physical power.

## Proof checkpoints for an independent reviewer
1. Recheck input-support lemma even eta=1 and stationary reducible memory.
2. Derive both signed/ordinary block stationary identities and auxiliary resolvent contraction.
3. Confirm barrier m<=2p_i(1+ft) even when memory rates diverge across f, and the absolute difference bound uses g, not 2g.
4. Check partial entropy production signs and coarse input flux expression, no need for input reversibility.
5. Check clipped negative remainder <=2 max(a,b)/e per pair; constants 3,4,7 and L>=10.
6. Establish frozen resolvent remainder O(x²) and tail bound uniform in state count, rates and graph.
7. Verify fixed-rate two-state and S9 perturbation lower orders with positive acquisition cost, distinguish asymptotic order vs optimal prefactors.
8. Search all subsequent work for same cap-free claims and compare exactly defined hypotheses; targeted query on 22 Dec located v1 and S11 but does not establish priority.

## Executable evidence
The preceding claim-completion directory contains rare_observations.md, check_priority_claims.py, verification_log.txt and source_snapshot.json. In the source snapshot, 11 is the main branch RO note, 12 its JS verification script. Both the inherited exact-stationary JS tests and separate 24 finite-model Fraction/SymPy solves with interval logs passed in that phase. The new workflow exercises the preceding checker and new strengthening checker. Numerics are consistency tests, not universal proof. No Lean or independent human proof certification has been completed.

Recommendation: submit only following expert review, final author metadata/approval, full priority comparison and exact journal requirements. No general unified-theory material or pulse-access paper included.
