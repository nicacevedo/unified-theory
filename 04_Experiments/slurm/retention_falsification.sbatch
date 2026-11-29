#!/bin/bash
# Slurm array for 04_Experiments/retention_falsification.py (one CPU per task).
# Submit from the repository root:
#   OUT=/path/to/results sbatch --array=0-95 04_Experiments/slurm/retention_falsification.sbatch
#SBATCH --job-name=retfals
#SBATCH --partition=mit_normal
#SBATCH --cpus-per-task=1
#SBATCH --mem=2G
#SBATCH --time=02:00:00
#SBATCH --output=%x_%A_%a.log
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
NT=${SLURM_ARRAY_TASK_COUNT:-96}
python3 04_Experiments/retention_falsification.py run "$SLURM_ARRAY_TASK_ID" "$NT" "$OUT/part_${SLURM_ARRAY_TASK_ID}.jsonl"
