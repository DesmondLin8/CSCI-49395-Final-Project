# FedRAP baseline

Reproduction of FedRAP (Li, Long, Zhou, ICLR 2024) on MovieLens-100K, 3 seeds. This folder has no FedRAP code and no data.

## Source

- Authors' code: https://github.com/mtics/FedRAP (commit `d6ee2ac97d0257be8f07ad123114ae6df0eb3d99`)
- Our fork, used for all runs: https://github.com/sher-prog/FedRAP (commit `dc7efb3`)

## Setup

From the root of this repo:

```bash
git clone https://github.com/sher-prog/FedRAP.git fedrap
cd fedrap
git checkout dc7efb3
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Data

From the root of this repo:

```bash
mkdir -p datasets/movielens
cd datasets/movielens
curl -O https://files.grouplens.org/datasets/movielens/ml-100k.zip
unzip ml-100k.zip
tr '\t' ',' < ml-100k/u.data > ml-100k.dat
cd ../..
```

`ml-100k.dat` should start with `196,242,3,881250949`. Data is not committed (MovieLens license).

## Run

From `fedrap/` with the venv active:

```bash
OMP_NUM_THREADS=2 python train.py --alias FedRAP --dataset movielens --data_file ml-100k.dat \
  --mu 1e-3 --l2_regularization 1e-6 --lr_network 1e-4 --lr_args 1e3 \
  --lambda 1e-3 --num_round 100 --seed 0 --comment base_s0
```

Repeat with `--seed 1 --comment base_s1` and `--seed 2 --comment base_s2`.

This is the authors' README command with `--lambda 1e-3`. The default `--lambda 0.1` diverged in our seed-0 run, because the loss term `-lambda * MSE(...)` has no lower bound.

## Authors' work vs. ours

**Authors:** the FedRAP method, all code, the evaluation protocol (leave-one-out, 99 sampled negatives, HR@10 / NDCG@10), the default hyperparameters, and the paper's results.

**Ours:**
- Ran their code on ML-100K with 3 seeds.
- Three compatibility fixes, with no change to the algorithm: CUDA off by default, `random.sample(sorted(x), k)` instead of sampling from a set, `np.isin` instead of `np.in1d`. Diff: https://github.com/sher-prog/FedRAP/compare/d6ee2ac97d0257be8f07ad123114ae6df0eb3d99...dp-experiments
- Chose `--lambda 1e-3` using validation HR@10.
- Report test metrics at the final round (100), with no round selection.

## Results

See [`summaries/`](../../summaries/).