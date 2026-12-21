# Experiment 2: computational cost at scale

How training time and peak memory grow with the number of users, for a
centralized model and a federated one. Accuracy is not measured here.

## Data

Anime Recommendations Database, from Kaggle. Originally 73,515 users, 12,294
titles, ~7.8M ratings.

Preprocessing:

1. Binarize. Ratings 7-10 become positives; everything else, including
   unrated entries, is dropped. Leaves ~69,400 users and 5.2M positives.
2. Iterative filtering, two passes: drop users with under 20 interactions and
   titles with under 5.

Final filtered set: **45,529 users, ~5.0M positive interactions.**

Running FedRAP on all of it was beyond our hardware, so the users were
shuffled once and cut into three nested tiers, T1 inside T2 inside T3:

| Tier | Users | Titles | Interactions |
|---|---|---|---|
| T1 | 2,000 | 5,874 | 221,063 |
| T2 | 6,000 | 6,695 | 667,161 |
| T3 | 10,000 | 6,996 | 1,101,787 |

Built by `scripts/make_anime_tiers.py` in the FedRAP fork. Each tier has its
own `.inter`, `.train.inter`, `.val.inter` and `.test.inter` files. Data is
not committed.

## Method

Both models, same configurations as Experiment 1, on each tier. One run per
model per tier: **5 federated rounds, no DP, seed 0.** Privacy budgets were
left out because the question here is cost, not accuracy.

Measured with `/usr/bin/time -v`. Runtime is elapsed wall-clock; peak memory is
Maximum RSS, converted to GiB.

These are fixed-budget runs. The comparison is
fair, since both models get the same budget, but it measures cost only.

## Results

[`summaries/scaling_anime_memory.md`](../../summaries/scaling_anime_memory.md).

The notebook that produced them is
[`Experiment_2.ipynb`](Experiment_2.ipynb). The same notebook is in the fork
at `notebooks/Experiment_2.ipynb`.