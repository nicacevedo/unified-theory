# Pulse manuscript referee preparation — 12 December 2026

Baseline bd891b37ac113cabc4eb418da509a2f4f036b7b1. Author-side continuation, not independent review or submission. The central paper is the rare-pulse manuscript, not the full unified-theory project.

## Review package

- [Manuscript](../06_Manuscripts/Exact%20thermodynamic%20memory%20and%20kinetic%20limits.md): explicit Theorems 1–4, distinct reciprocal-jump and charged-collision boundaries, introduction, regularity hypotheses and separate asymptotic/finite-budget claims.
- [Technical supplement](../06_Manuscripts/Technical%20supplement%20-%20rare-pulse%20frontiers.md): Sections A–F give the common entropy balance, statistical approximation, attainment, fixed-order and kinetic converses, and the finite-power certificate.
- [Standalone all-horizon certificate](../04_Experiments/check_prediction_horizons.py): run from repository root with Python 3 and SymPy:
  `python 04_Experiments/check_prediction_horizons.py`
  Do not disable assertions. Executed local bytes match remote Git blob 273c93719e917898aa806e0287fdf6759b09b5fb. Reproduced 16,300 R cells and 16,000 C cells, exact stationary laws, feasible power, effective rate ceilings and two strict endpoint gaps for each of three reset witnesses. All decision comparisons rational; displayed decimals are not themselves certificates. No new optimization or horizon grid. The earlier 84-row sweep and other reproductions are documented in the preceding consolidation note, not rerun in this continuation.
- [Theorem register](../03_Theory/Theorem%20register.md): previous zero-horizon limitations superseded at this particular budget by a uniform finite-horizon corollary. Historical records preserved.

## New mathematical closure

For y=exp(-2rτ)>0, positive-series coefficients A_j=E[m^(2j)]/[2j(2j-1)] give G_τ/y<= (1-y)U_C/2+y U_G for every two-label memory. Three-label reset witness gives G_τ/y>=A_1^w+y A_2^w. The exact endpoint differences are positive. Thus the same witness strictly beats the entire two-label class for every finite horizon, and the certified gap is at least a fixed positive constant times exp(-2rτ). Min endpoint gaps, nats (decimal display): R 9.58593495925558e-11, C perfect 1.4022261561059383e-8, C noisy + overhead 1.9678002635271243e-9. B/(rθ)=10^-4, E_s/θ=20; no rate cap on converse, witness effective exit <2r. No negative-determinant pulse needed. Does not establish a uniform positive absolute gap as τ→∞, finite-deadline readiness, or minimum total hardware count.

## Literature refinement

Garner (2021), The fundamental thermodynamic bounds on finite models, doi:10.1063/5.0044741, arXiv:1912.03217v3: inspected primary §IV.1 Definition 4 and Eqs.21–25; PDF first-page screenshot. Perfect future-pattern forecasting for discrete-block finite models and tape/cryptic-information costs are direct antecedents, not the specified approximate rare-Poisson stationary optimization. Boyd–Mandal–Crutchfield (2017), arXiv:1609.05353, and (2018), doi:10.1103/PhysRevX.8.031036: abstract/record-level comparison only. Gorle–Weissman arXiv:2610.27737 §12.3.1 Eqs.214–219 primary text reconfirmed; Dobrynin–Stroujkova arXiv:2611.20248 abstract reconfirmed. Earlier supplementary and source-version checks remain in prior notes. No exhaustive priority clearance.

## Referee questions (not marked complete)

1. Thermodynamic boundary: reconstruct the conditional collision identity and Gibbs-relative no-credit charge; check source conditioning, stationary entropy signs and the difference between reversed-flow and arrival KL.
2. Uniform converse: verify constants independent of memory order/rates, matched-marginal O(f²) comparator, high-posterior/arrival decomposition and Hölder/flatness hypotheses.
3. Attainment: verify strict parameter selection order, Sylvester invertibility, all-budget continuity, shared weights and cost of reciprocal regularization.
4. Finite order and kinetics: check threshold cuts including ties/zero extrema, Abel sum and total label count, compact vector region without claiming convexity, uniformization and strict effective rate slack.
5. Finite power: verify the continuous-domain cell bounds (including omitted small-f tail), log interval direction, exact witness parameters and horizon endpoint interpolation. Run the script, independently examine its assumptions rather than treating an assertion pass as proof of the bound itself.
6. Originality and presentation: compare closest historical finite-memory and rare-observation literature theorem by theorem; check bibliographic versions, regularity, what is excluded from hardware cost, and ensure neither a global finite-power optimum nor a full physical implementation is implied.

Priority: independent qualified mathematical and literature review, then editorial polishing/typesetting and submission decisions. No external contact, author decisions, submission, merge, or review-status upgrade performed. Full joint K/Γ/affinity optimum, finite-duration implementation and lifecycle resource accounting remain open.
