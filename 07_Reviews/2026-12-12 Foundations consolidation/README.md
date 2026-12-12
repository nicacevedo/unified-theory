# Snapshot inventory and reproducibility audit

12 December 2026. [Consolidated operational theory](../../00_Research_Vision/Consolidated%20operational%20theory%202026-12-12.md) contains the argument and scope. This inventory covers every tracked blob of each snapshot; it is not a claim of having read or checked every file. The inventory is immutable baseline metadata, not the post-revision branch head.

| Snapshot | Commit | Tracked files | Theory files | Experiment scripts (.py/.js/.sbatch) |
| --- | --- | ---: | ---: | ---: |
| A | `8718ae7e579d18c46cd3b96261b007eecd58c9f2` | 298 | 64 | 57 |
| B | `c7360d04527341b86acf4e2c89397b50106f5044` | 307 | 64 | 60 |
| main | `b51591f041d7b36c500c6ec5fd89fcfb29b10a35` | 276 | 56 | 47 |
| interface | `4297651e97fd1d16d901fa054b6b9196c32ddfa5` | 302 | 64 | 59 |

[Full TSV manifest](Repository%20snapshot%20inventory.tsv), 329 distinct paths; columns give Git blob SHA, dash means absent in that snapshot. Existing December 2 reviews are separate evidence tied to their own earlier commits.

## Fresh execution matrix

Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0, mpmath 1.3.0. Local script copies already supplied by earlier conversation; compare Git blob hashes against exact A snapshot. Run `python /mnt/data/<script>.py` (with OPENBLAS_NUM_THREADS=1 for longer runs). No internet used by scripts. A timeout is not a failed mathematical assertion.

| Script | A blob hash | Local blob hash | Fresh run |
| --- | --- | --- | --- |
| check_interaction_laws.py | 3168e09ade515630bb30efa459b7ba45eb1514e0 | same | exit 0 |
| check_physical_response.py | 64f9f331bb47b3eabd1e6bfc56aca47ef3134971 | same | exit 0 |
| check_stationary_recharge.py | 891ffb84fd399bc76b53db6cd62a9e5aaca1306b | same | exit 0 |
| check_resource_frontier.py | 38a50dd0d3b3d702a2097e62b73eeda7ba257bef | same | exit 0; stdout identical to committed log (blob 1503193745532b3e30a7d20e7e0b0ab966753417) |
| check_minimal_reusable_control.py | 0615d733102c4b54c49eedf77c7d530009e27b99 | same | 15 s cap, symbolic and 5000 prefix checks plus 3 unloaded certificates completed; see continuation status |
| check_contextual_realization.py | 710f98235f2c000ebe6beb98765d0f7eaf94d380 | 34106180fe1aa6a1bd20fffb88adc98b22ef5d9e | local variant exit 0 (600 residual checks) |
| check_finite_reservoir.py | 04c1e098b3662fbdb168b034a23a47dd5ac4c823 | 739117ea0ce38a761271e9f85bcd4f639c5dd0dd | local variant exit 0 |
| check_stationary_efficiency.py | a57b32d4dc56b6953dd95f797134ad1012907d4a | 73d7917174cbaf4dac316b39c14081c6367bfccf | local variant exit 0, original schedule caveat remains |

The new marked-resource script and output are committed in 04_Experiments. All other scripts, model search files, and data have inventory coverage only in this pass; use historical reviews and registers for earlier evidence, not a fresh pass designation. No human review, experimental hardware validation, or exhaustive literature verification.
