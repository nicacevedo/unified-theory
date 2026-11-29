# Numerical experiment: recheck of the passive-versus-driven gaps

**Question.** Are the driven-over-passive gaps reported for change detection (register D5) and for retention (question C, R6) real, or artefacts of the search?

**Answer.** They are mostly artefacts. The theory, results table and interpretation are in [passive versus driven](../03_Theory/Passive%20versus%20driven%20separation.md#5-correction-the-numerical-fuel-substitutes-for-state-count-gaps). This note records how the runs were done.

**Status.** Floating-point optimization evidence. The key passive values are certified by interval arithmetic. Runs were made on 29 November 2026 (late) on the MIT Engaging cluster (`mit_normal`, `mit_preemptable`, `mit_quicktest`), one CPU per task. Model, units (r = θ = 1) and accounting are the frozen specification.

## Trigger

A 4-state *chain*, which is passive by the forest lemma, reached the best "driven" 4-state change-detection value (0.4095 at h = 0.5, b ≤ 10). The energy-parameterized passive families had stalled at 0.362. Their parameterization (`retention_falsification.Family`, LOGCAP = 10) caps the energy span at 20 k_BT.

## Phases

| phase | script | what it does | size |
| --- | --- | --- | --- |
| A | [`passive_driven_recheck.py`](passive_driven_recheck.py) `cfgs` | tree families (chain, comb); cyclic passive families through the overflow-safe `TreePassive`; driven ring and ladder at log-rate caps 10 and 30. n = 4–12; change detection (h ∈ {0.5, 1}, b ≤ 10, 30) and retention ratio (rh ∈ {0.5, 1}, b ≥ 3); 3 seeds, 900 s | 864 tasks |
| A′ | same | the first version used energy-parameterized passive families with cap 30. Their rates overflow (D ≈ 10⁹⁰ appeared), so those records are discarded and rerun with `TreePassive` | 234 tasks rerun |
| B | same, `cfgsB` | 3-state sweep over b ∈ [0.1, 30] and h ∈ {0.5, 1, 2}; activity-capped recheck (A ∈ {1, 10}, b ≤ 10) of [phase 3](Change%20detection%20search.md#phase-3-joint-workactivity-budgets-405-runs) | 630 tasks |
| C | [`passive_projection.py`](passive_projection.py) | project each top driven optimum onto the passive set by least squares in log-rates, then optimize locally | 86 tasks |
| D | [`forest_pruning.py`](forest_pruning.py) | prune each driven optimum to a maximum-traffic spanning forest at each x (hence passive); evaluate, then re-optimize | 86 tasks |
| E | [`passive_repolish.py`](passive_repolish.py) | remove marginal budget violations under a 10⁻⁵-tightened budget; for n = 8, h = 0.5, b ≤ 10, a separate budget continuation | 41 + 4 tasks |
| F | `passive_driven_recheck.py` (ret16 configuration) | retention at n = 14, 16, passive and driven, exact floor b ≥ 3, 1500 s | 104 tasks |
| cert | [`certify_capacity.py`](certify_capacity.py) | rigorous enclosures of D, R (with G(h)), b and A; exact passivity | 23 + 2 records |

## Data

All files are in `data/passive_driven/`.
- *Compact summaries*, without rate tensors: `recheck_summary.jsonl`, `projection_summary.jsonl`, `pruning_summary.jsonl` (includes the forests) and `repolish_summary.jsonl`.
- *Certificates*, with exact rational rates as "p/q" so they can be reproduced: `certified_passive_records.json` and `certified_witnesses.json`.
- *Full records* with rate tensors are in the run directories (`~/orcd/scratch/sep_20261129/`). They are not committed, because of the file quota.

## Checks and caveats

- *Feasibility.* Every reported value is feasible (b ≤ B, or b ≥ b_min). For certified records this is guaranteed by interval arithmetic after the rates are rationalized.
- *Optimizer quality.* Results are not monotone in n within a family (for example, a chain of 8 below a chain of 6), so large-n values are lower bounds that depend on the optimizer. The comparison therefore uses the best value over all methods (A, C, D, E) in each cell.
- *Possible artefact in the driven families.* The driven families cap each log-rate at 10. Raising the cap to 30 changed the driven values by at most a few percent and did not restore a gap.
