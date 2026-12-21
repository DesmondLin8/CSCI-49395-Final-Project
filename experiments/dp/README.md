# Experiment 1: differential privacy on MovieLens-1M

Reproduction of Müllner, Lex, Schedl & Kowald (ECIR 2024), extended with
FedRAP. This folder is documentation; the code is in `ImpactOfDP_backup/` and
in the FedRAP fork.

## Source

- Authors' code: https://github.com/pmuellner/ImpactOfDP
- Our copy, with the privacy budgets narrowed: `ImpactOfDP_backup/ImpactOfDP/`
- FedRAP fork: https://github.com/sher-prog/FedRAP/tree/paper2-pipeline

## Data

MovieLens-1M. `data_splits_and_dp.py` does all preprocessing:

1. Keeps ratings at or above the dataset mean of ~3.58, turning explicit
   ratings into implicit positive feedback.
2. Drops users with fewer than 20 remaining positives, so a 60/20/20 split
   leaves every user at least one item per partition.
3. Drops ratings and timestamps, leaving a binary user-item matrix.

After preprocessing: **6,035 users, 3,430 items**.

## Privacy mechanism

1-bit randomized response, applied to the training split only. Noising
validation or test data would measure our own noise instead of the model.

A positive is kept with probability `e^eps / (e^eps + 1)`; a non-interaction
is flipped to a false positive with probability `1 / (e^eps + 1)`.

| eps | Chance a real like survives |
|---|---|
| 1 | 73.1% |
| 0.1 | 52.5% |
| 0.01 | 50.25% |

Row counts barely move between budgets, because the mechanism removes true
positives and adds false ones at rates that roughly balance. The accuracy loss
is therefore not explained by having less data.

## Models

| Model | Where it ran | Seeds |
|---|---|---|
| MultiVAE | RecBole 1.1.1, Colab T4 GPU | trained 0-4, scored 0 and 1 |
| FedRAP | the fork, Apple M1, CPU | 0, 1 |
| Popularity | `scripts/baseline.py` in the fork | - |
| Random | `scripts/baseline.py` in the fork | - |

Both models were scored on seeds 0 and 1, so the comparison is matched.
MultiVAE seeds 2-4 were trained but not scored; their prediction files are
kept in the fork at `saved/ml1m/MultiVAE_extra_seeds/`. Popularity and Random
are deterministic given the privatized data, so each ran once at seed 0.

MultiVAE used the authors' hyperparameter configuration from their `hp/`
folder, without tuning, so it would not get an unfair advantage over FedRAP.

FedRAP ran at `lambda = 0`. The published default `lambda = 0.1` does not
train on this data: it used its full 100-round budget and reached validation
Recall@10 of 0.0176, against 0.0495 at `lambda = 0`.

## Evaluation

FedRAP's released protocol ranks one held-out item against 99 sampled
negatives. MultiVAE ranks every held-out item against the whole catalogue.
Those numbers are not comparable, so we replaced FedRAP's evaluation with
full-catalogue ranking over all 3,430 items, and scored every model with the
same code: `scripts/score_recommendations.py` in the fork.

Metrics: Recall@10, ARP, PopLift, Jaccard distance, plus HR@10 and NDCG@10
for FedRAP.

## Results

[`summaries/dp_ml1m_recall.md`](../../summaries/dp_ml1m_recall.md), with raw
numbers in [`summaries/data/`](../../summaries/data/).