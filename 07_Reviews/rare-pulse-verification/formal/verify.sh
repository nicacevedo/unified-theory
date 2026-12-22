#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lean --version
lake --version
python -I -S independent_certificate.py
# Verify generated inputs are precisely the independently derived fractions.
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp independent_certificate.py "$tmp/"
mkdir "$tmp/RarePulse"
python -I -S "$tmp/independent_certificate.py" --emit
diff -u RarePulse/WitnessData.lean "$tmp/RarePulse/WitnessData.lean"
lake build
# Re-elaborate modules to produce their explicit transitive axiom reports.
modules=(Bridges Arithmetic WitnessData CellBridge LogBridge EnvelopeBridge SeparationBridge TwoLabelModel SourceLoss)
for file in "${modules[@]}"; do
  lake env lean "RarePulse/$file.lean" 2>&1 | tee "$tmp/$file.log"
done
python - "$tmp" <<'PY'
import sys,re,pathlib
p=pathlib.Path(sys.argv[1]); found=set()
for log in p.glob("*.log"):
    s=log.read_text()
    if re.search(r"\b(sorryAx|ofReduceBool|_native|native_decide)\b", s):
        raise SystemExit("forbidden proof dependency in "+str(log))
    for name,body in re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]",s,re.S):
        found.add(name)
        unexpected=set(x.strip() for x in body.split(",") if x.strip())-{"propext","Classical.choice","Quot.sound"}
        if unexpected: raise SystemExit(f"{name}: unexpected axioms {unexpected}")
    found.update(re.findall(r"'([^']+)' does not depend on any axioms",s))
required={"RarePulse."+n for n in (
  "endpoint_gap","horizon_gap","partition_deficit","zero_end_deficit","partition_cauchy",
  "logSeriesBounds","log_dyadic","log_reciprocal","log_two_bound","cellsR","cellsC",
  "witness0_certificate","witness1_certificate","witness2_certificate","closed_cells",
  "psiR_mono","psiC_mono","ratio_upper","rational_series_sound",
  "dyadic_interval_sound","rational_log_sound","flux_bound",
  "pstar_anti","tzero_mono","quadratic_cell","ratio0_mono","two_branch_envelope",
  "envelope_bounds","score_le_env","two_label_converse","phi_lower","phi_upper",
  "twoLabelInfo_le","realCost_le","infoG_ge","separation","separation_reciprocal",
  "separation_collision","separation_collision_noisy",
  "postLaw_source","bias_lt_one","entrance_bound","resolvent_bound","model_figures",
  "model_info","model_converse","model_separation","reset_model","reset_attains",
  "occupied_pos","labelLoss_eq","sourceLoss_nonneg","sourceLoss_ge","sourceLoss_closed",
  "powerBound_of_pulse","model_separation_of_pulse")}
if required-found: raise SystemExit(f"Missing axiom reports: {required-found}")
print("PASS: all required axiom reports present; only allowed axioms")
PY
# Replay one module at a time: replaying the whole prefix in one process
# exceeded 13 GB and was killed on a 16 GB machine.
for file in "${modules[@]}"; do
  lake env leanchecker "RarePulse.$file"
  echo "PASS: leanchecker RarePulse.$file"
done
