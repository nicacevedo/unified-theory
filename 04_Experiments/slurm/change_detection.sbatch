#!/bin/bash
# Slurm array for 04_Experiments/change_detection_search.py (one CPU per task).
# Submit from the repository root, e.g.
#   OUT=/path/to/results CFG=$OUT/cfgs.jsonl NT=192 OFF=0  sbatch --array=0-95 -p mit_normal      04_Experiments/slurm/change_detection.sbatch
#   OUT=/path/to/results CFG=$OUT/cfgs.jsonl NT=192 OFF=96 sbatch --array=0-95 -p mit_preemptable 04_Experiments/slurm/change_detection.sbatch
#SBATCH --job-name=chgdet
#SBATCH --cpus-per-task=1
#SBATCH --mem=2G
#SBATCH --time=04:00:00
#SBATCH --output=%x_%A_%a.log
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
T=$((SLURM_ARRAY_TASK_ID + ${OFF:-0}))
cd 04_Experiments && python3 change_detection_search.py run "$CFG" "$T" "$NT" "$OUT/part_${T}.jsonl" "${BUDGET:-300}"
