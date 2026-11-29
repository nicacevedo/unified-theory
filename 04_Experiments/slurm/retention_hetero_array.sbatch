#!/bin/bash
#SBATCH --job-name=rethet
#SBATCH --partition=mit_normal
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH --time=03:00:00
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
P=(0.5 1.0); NN=("4 4" "8 8" "4 16" "12 12" "6 30")
i=$SLURM_ARRAY_TASK_ID; h=${P[$((i/5))]}; n=${NN[$((i%5))]}
cd 04_Experiments && python3 retention_hetero_array.py $h 3.0 $n > /orcd/scratch/orcd/008/nacevedo/retfals_20261129_0012/phase3/het_$i.json
