# Privacy Meets Personalization

CSCI 49395 final project, Hunter College, December 2026.

Shernice Chetty, Mufliha Chowdhury, Desmond Lin.

We measured what differential privacy costs a recommender system, then tested
whether a federated model with per-user personalization handles that cost
better. It does not.

## Papers

| | Paper | Role |
|---|---|---|
| 1 | McSherry & Mironov, KDD 2009. *Differentially Private Recommender Systems* | Background, not reproduced |
| 2 | Müllner, Lex, Schedl & Kowald, ECIR 2024. *The Impact of Differential Privacy on Recommendation Accuracy and Popularity Bias* | Reproduced |
| 3 | Li, Long & Zhou, ICLR 2024. *Federated Recommendation with Additive Personalization* | Extended |

## Experiments

**Experiment 1 — accuracy under differential privacy.** MovieLens-1M, 6,035
users, 3,430 items. 1-bit randomized response at eps = 1, 0.1, 0.01, plus a
no-DP baseline. MultiVAE (centralized) and FedRAP (federated) trained on
byte-identical splits and scored by the same code, against Popularity and
Random reference models.

**Experiment 2 — computational cost at scale.** Anime Recommendations
Database, 45,529 filtered users, cut into nested tiers of 2,000 / 6,000 /
10,000. Peak memory and wall-clock runtime for both models at a fixed
five-round budget, no DP.

## Headline results

Full-catalogue Recall@10 on MovieLens-1M:

| Model | No DP | eps=1 | eps=0.1 | eps=0.01 | Kept |
|---|---|---|---|---|---|
| MultVAE, centralized | 0.1714 | 0.1270 | 0.0982 | 0.0924 | 54% |
| Popularity, baseline | 0.0828 | 0.0770 | 0.0717 | 0.0712 | 86% |
| FedRAP, federated | 0.0493 | 0.0447 | 0.0386 | 0.0384 | 78% |
| Random, floor | 0.0028 | 0.0027 | 0.0030 | 0.0028 | - |

- FedRAP keeps a larger share of its own score than MultVAE, but sits below a
  non-personalized Popularity baseline at every budget, including with no
  privacy applied at all. Popularity keeps more of its score than FedRAP does.
- Every user's top-10 changed at every budget in both models, except one
  user for MultVAE at eps = 1 (6,034 of 6,035).
- The niche-to-mainstream Recall gap widens under privacy: 2.03x to 2.73x for
  MultVAE, 4.48x to 5.04x for FedRAP. Random's ratio stays near 1.0, so the
  gap comes from the models, not the measurement.
- At 10,000 users FedRAP needs 14.6x the memory and 14.9x the runtime of
  MultiVAE, and both ratios widen with scale.

## Layout

| Path | Contents |
|---|---|
| `experiments/dp/` | Experiment 1 method, differential privacy on ML-1M |
| `experiments/fedrap/` | FedRAP ML-100K baseline, and the extension pointer |
| `experiments/scaling/` | Experiment 2 method, Anime tiers |
| `summaries/` | Written results |
| `summaries/data/` | Raw metric CSVs |
| `notebooks/` | The authors' preprocessing notebook, run as-is |
| `ImpactOfDP_backup/` | Paper 2 reproduction code and the splits it produced |

## Where the code lives

The FedRAP extension is not in this repo. It is a fork of the authors'
repository, on its own branch:

https://github.com/sher-prog/FedRAP/tree/paper2-pipeline

15 commits against upstream `d6ee2ac`: 18 code and result files, 1,564
insertions, 39 deletions, plus 36 saved top-10 prediction files and 42
training logs.
See [`experiments/fedrap/EXTENSION.md`](experiments/fedrap/EXTENSION.md).

Datasets are not committed, under the MovieLens and Kaggle licenses. Each
experiment README says where to get its data.

## Contributions

**Shernice Chetty** — FedRAP extension on the fork: loader for Paper 2's
splits, shared scorer, Popularity and Random baselines, full-catalogue
evaluation, CPU port. Ran the eight-run privacy grid and the lambda sweep.
Built the Anime tiers and ran the FedRAP scaling measurements. Baseline,
popularity-bias, taste-group and stability analyses.

**Mufliha Chowdhury** — Paper 2 reproduction. Adapted the ImpactOfDP codebase
to MultiVAE and to eps in {1, 0.1, 0.01}, generated the splits, trained twenty
MultiVAE models with RecBole 1.1.1, and compared against the published
figures. Prepared the Anime dataset and ran the MultiVAE scaling measurements.

**Desmond Lin** — Preprocessing notebook. LightGCN baseline as an additional
non-private reference, Recall@10 0.1613 against 0.1669 published.