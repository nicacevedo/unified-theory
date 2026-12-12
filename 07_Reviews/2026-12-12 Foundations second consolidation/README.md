# Second foundations consolidation: exact snapshot and execution audit

12 December 2026. Baseline A 62de6c8. [Current operational synthesis](../../00_Research_Vision/Operational%20foundations%20and%20research%20road%202026-12-12.md). This is an author-side selective proof and reproducibility pass, not human peer review or an exhaustive audit. Earlier nine AI reports and their snapshots remain separate evidence. No branch merges.

| Snapshot | Commit | Tracked files | Theory files | Experiment scripts (.py/.js/.sbatch) |
| --- | --- | ---: | ---: | ---: |
| A | `62de6c824c614bdefb19c7084bbaad89d677c0c9` | 315 | 68 | 62 |
| B | `c7360d04527341b86acf4e2c89397b50106f5044` | 307 | 64 | 60 |
| main | `b51591f041d7b36c500c6ec5fd89fcfb29b10a35` | 276 | 56 | 47 |
| interface | `4297651e97fd1d16d901fa054b6b9196c32ddfa5` | 302 | 64 | 59 |

[Complete TSV baseline blob inventory](Repository%20snapshot%20inventory.tsv), 346 distinct paths. This records metadata for all tracked files, not full reading or proof validation. Baseline precedes the present revision.

## Fresh execution matrix

Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0, mpmath 1.3.0. Local copies from earlier turns compared to baseline Git blob hashes before interpreting results. Run OPENBLAS_NUM_THREADS=1 python script.py. First parallel round used 15 s per script; second round 25 s. Older scripts may be absent locally or differ from the current remote. A time cap is not a failed mathematical assertion.

| Script | Baseline A blob | Local match | Fresh status |
| --- | --- | --- | --- |
| check_chemical_weighted_sum.py | ffced4406f9b566577c597c574bfb7ffe7b7fd34 | same | exit 0, stdout identical to committed log |
| check_compensated_weighted_sum.py | 7dc2c58cd6f583267d277c5dd7319ff77f177a04 | same | exit 0, stdout identical to committed log |
| check_weighted_sum_robustness.py | 14c344a5354a68661d2f856ba0e75f5f19506853 | same | exit 0, stdout identical to committed log |
| check_weighted_sum.py | e8d87f7387606ed6979e8505bd52892f25d01e04 | same | exit 0, stdout identical to committed log |
| check_marked_response.py | ec3f58285082a523cd577eb6e31a3f8666676e13 | same | exit 0, stdout identical to committed log |
| check_resource_frontier.py | 38a50dd0d3b3d702a2097e62b73eeda7ba257bef | same | exit 0, stdout identical to committed log |
| check_physical_response.py | 64f9f331bb47b3eabd1e6bfc56aca47ef3134971 | same | exit 0 |
| check_interaction_laws.py | 3168e09ade515630bb30efa459b7ba45eb1514e0 | same | exit 0 |
| check_stationary_recharge.py | 891ffb84fd399bc76b53db6cd62a9e5aaca1306b | same | exit 0 |
| check_minimal_reusable_control.py | 0615d733102c4b54c49eedf77c7d530009e27b99 | same | 25 s cap (124), buffered stdout empty; not a fresh complete pass |
| check_contextual_realization.py | 710f98235f2c000ebe6beb98765d0f7eaf94d380 | 34106180fe1aa6a1bd20fffb88adc98b22ef5d9e | local variant exit 0 |
| check_finite_reservoir.py | 04c1e098b3662fbdb168b034a23a47dd5ac4c823 | 739117ea0ce38a761271e9f85bcd4f639c5dd0dd | local variant exit 0 |
| check_stationary_efficiency.py | a57b32d4dc56b6953dd95f797134ad1012907d4a | 73d7917174cbaf4dac316b39c14081c6367bfccf | local variant exit 0 on 25 s retry; old convergence caveat unchanged |

The previous full minimum-control rerun log is still present locally (audit_runs/check_minimal_reusable_control_full.log, exit 0; symbolic reduction, 5000 prefixes, 3 unloaded, 2 loaded and 3 gated cases). It is earlier evidence, not today's fresh execution. The first consolidation's text records a shorter partial attempt; the new audit does not erase that record.

New check_effort_ordering.py and effort_ordering_results.txt: exact rational enclosure of negative chemical two-pulse coarse-minus-fine work, independent augmented-matrix-exponential means and integrated source work, 200 switched nonlinear-work comparisons. All passed. Exact sign certified by rational Taylor/atanh bounds; other comparisons floating. Previous chemical constant-input ordering explicitly limited to that domain, new theorem applies to arbitrary prescribed waveforms under its stated assumptions. No physical measurements.

Reopened prior review README and B publication claim register. Selective corrections: explicit nontrivial finite Gaussian boundary delta=r in older identifiability note; later waveform restriction in chemical note; author-side review label in tracking note; positivity assertions in certify_interfaces.py (strict positivity for 0<t,q<1 via homogenization with positive-variable substitution; exact isolated symbolic check gave positive coefficients, not a complete new run of that script); version-pinned requirements.txt and working-directory instructions. Prior fixes remain recorded. Did not resolve all review H bibliography, certificate, review vocabulary, reservoir D4/D7, or branch propagation issues. Older full searches, many proof modules and non-local scripts not freshly run. B publication decisions unchanged.

## Evidence hierarchy

Definition/established theorem from literature, author proof, exact symbolic/rational model check, floating consistency check, empirical physical test, independent scientific review are distinct categories. No new result has empirical or human referee validation; originality clearance remains pending. In particular this inventory does not establish correctness of all 68 foundation theory files or all 62 baseline experiment scripts.
