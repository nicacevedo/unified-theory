#!/bin/bash
#SBATCH --job-name=retint
#SBATCH --partition=mit_preemptable
#SBATCH --cpus-per-task=1
#SBATCH --mem=2G
#SBATCH --time=01:30:00
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
python3 04_Experiments/retention_falsification.py run2 /orcd/scratch/orcd/008/nacevedo/retfals_20261129_0012/phase2/intensive_cfgs.json $SLURM_ARRAY_TASK_ID 144 /orcd/scratch/orcd/008/nacevedo/retfals_20261129_0012/phase2/int_${SLURM_ARRAY_TASK_ID}.jsonl 8 1500
