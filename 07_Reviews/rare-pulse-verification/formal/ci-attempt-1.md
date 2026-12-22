# CI attempt 1 — FAIL

Commit b4a7cce5a32fba41cc1e17b193ff664f1e247892. GitHub Actions run https://github.com/nicacevedo/unified-theory/actions/runs/50988171194, job 157412087503. Setup and dependency/cache resolution succeeded; independent Python and witness input regeneration passed. Lean build failed on a list Cauchy proof and rational computation tactics (elaboration/reduction), not a detected violation of an independently calculated inequality. The build did not produce a complete proof. The reported `sorryAx` in the failed declaration is Lean's error recovery, not a source placeholder, and is NOT acceptable evidence. Exact selected log lines:

```
2026-12-22T06:13:47.8598775Z Lean (version 4.34.0, x86_64-unknown-linux-gnu, commit 293d5d0c0c3f3dded4688b3ccd6a33939ac5102b, Release)
2026-12-22T06:13:47.9170125Z Lake version 5.0.0-src+293d5d0 (Lean version 4.34.0)
2026-12-22T06:15:16.8399982Z Lean (version 4.34.0, x86_64-unknown-linux-gnu, commit 293d5d0c0c3f3dded4688b3ccd6a33939ac5102b, Release)
2026-12-22T06:15:16.8847094Z Lake version 5.0.0-src+293d5d0 (Lean version 4.34.0)
2026-12-22T06:15:17.0051308Z PASS: independent exact arithmetic (conditional on analytical envelope/log bounds).
2026-12-22T06:15:17.1267618Z PASS: independent exact arithmetic (conditional on analytical envelope/log bounds).
2026-12-22T06:15:26.9723298Z error: RarePulse/Bridges.lean:82:55: Application type mismatch: The argument
2026-12-22T06:15:26.9726311Z error: RarePulse/Bridges.lean:86:28: Unknown constant `List.length_eq_zero.mp`
2026-12-22T06:15:26.9727500Z error: RarePulse/Bridges.lean:90:13: Unknown identifier `mul_le_mul_left₀`
2026-12-22T06:15:26.9727972Z error: RarePulse/Bridges.lean:91:6: No goals to be solved
2026-12-22T06:15:26.9730091Z info: RarePulse/Bridges.lean:129:0: 'RarePulse.endpoint_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-22T06:15:26.9730894Z info: RarePulse/Bridges.lean:130:0: 'RarePulse.horizon_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-22T06:15:26.9731696Z info: RarePulse/Bridges.lean:131:0: 'RarePulse.partition_deficit' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-22T06:15:26.9732516Z info: RarePulse/Bridges.lean:132:0: 'RarePulse.zero_end_deficit' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-22T06:15:26.9733589Z info: RarePulse/Bridges.lean:133:0: 'RarePulse.partition_cauchy' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
2026-12-22T06:15:26.9734435Z info: RarePulse/Bridges.lean:134:0: 'RarePulse.logSeriesBounds' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-22T06:15:26.9735223Z info: RarePulse/Bridges.lean:135:0: 'RarePulse.log_dyadic' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-22T06:15:26.9736002Z info: RarePulse/Bridges.lean:136:0: 'RarePulse.log_reciprocal' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-22T06:15:29.7756222Z error: RarePulse/Arithmetic.lean:15:53: failed to synthesize instance of type class
2026-12-22T06:15:29.7758259Z error: RarePulse/Arithmetic.lean:63:71: Tactic `decide` failed for proposition
2026-12-22T06:15:29.8197145Z error: RarePulse/Arithmetic.lean:67:18: maximum number of errors (100; from option `maxErrors`) reached, exiting
2026-12-22T06:15:29.8737693Z error: build failed
```
