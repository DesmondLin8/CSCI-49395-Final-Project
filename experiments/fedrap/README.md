# FedRAP baseline

Instructions for reproducing FedRAP as the baseline for our project. This folder has no FedRAP code and no data.

## Source

- Paper: Li, Long, Zhou. *Federated Recommendation with Additive Personalization*. ICLR 2024.
- Code: https://github.com/mtics/FedRAP
- Commit used: `d6ee2ac97d0257be8f07ad123114ae6df0eb3d99`
- The upstream repo has no license, so we do not copy its code here. Clone it into `fedrap/` (git-ignored). Our changes will live in our fork: https://github.com/sher-prog/FedRAP

## Setup

From the root of this repo:

```bash
git clone https://github.com/mtics/FedRAP.git fedrap
cd fedrap
git checkout d6ee2ac97d0257be8f07ad123114ae6df0eb3d99
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Data

Never commit data files. The MovieLens license forbids redistribution. `datasets/` is git-ignored.

From the root of this repo:

```bash
mkdir -p datasets/movielens
cd datasets/movielens
curl -O https://files.grouplens.org/datasets/movielens/ml-100k.zip
unzip ml-100k.zip
tr '\t' ',' < ml-100k/u.data > ml-100k.dat
cd ../..
```

`ml-100k.dat` should start with `196,242,3,881250949`. FedRAP reads it from `../datasets/movielens/` when run from `fedrap/`.

## Run the baseline

From `fedrap/` with the venv active:

```bash
OMP_NUM_THREADS=2 python train.py --alias FedRAP --dataset movielens --data_file ml-100k.dat \
  --mu 1e-3 --l2_regularization 1e-6 --lr_network 1e-4 --lr_args 1e3 \
  --lambda 1e-3 --num_round 100 --seed 0 --comment base_s0
```

Repeat with `--seed 1 --comment base_s1` and `--seed 2 --comment base_s2`.

The only change from the upstream README command is `--lambda 1e-3`.

**Why not the default lambda = 0.1:** the loss contains `- lambda * MSE(personal embedding, shared embedding)`, which has no lower bound. With lambda = 0.1, our seed-0 run went from loss -300 and validation HR@10 0.43 (round 10) to loss -97,228 and validation HR@10 0.26 (round 17), so we stopped it. 20-round pilots with lambda in {1e-2, 1e-3, 0} were all stable. We chose 1e-3 by validation HR@10. This was one run on one machine.

## Authors' work vs. ours

**Original authors (Li, Long, Zhou):**
- The FedRAP method and all code in the cloned repo.
- The evaluation protocol: leave-one-out split, 99 sampled negatives, HR@10 / NDCG@10.
- The default hyperparameters and the results in the paper.
- Their own DP variant, which uses a different protocol. We do not reuse it.

**Ours:**
- Set up and ran their code on ML-100K. Source changes to their code: TODO (list modified files, or "none").
- Found the lambda = 0.1 divergence, ran the pilots, chose lambda = 1e-3.
- Reporting: main result is test HR@10 / NDCG@10 at the final round (100), with no round selection. Validation HR@10 saturates at 1.0 on this setup, so "best-validation round" picks an arbitrary early round. The upstream script picks its best round using the test set, which we do not do.

- -3-seed baseline on ML-100K.
- Planned: port Paper 2's (Muellner et al.) randomized-response noise, preprocessing, split and metrics into FedRAP, then run epsilon in {5, 1, 0.1} plus no noise on ML-1M.

## Results

See [`summaries/`](../../summaries/). Raw logs and `.npz` files stay local.