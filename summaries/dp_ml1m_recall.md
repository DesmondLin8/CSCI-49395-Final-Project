# Experiment 1: differential privacy on MovieLens-1M

Full-catalogue Recall@10, 6,035 users, 3,430 items, mean of seeds 0 and 1.
All models scored by the same code (`scripts/score_recommendations.py` in the
FedRAP fork), on byte-identical DP splits.

| Model | No DP | eps=1 | eps=0.1 | eps=0.01 | Kept |
|---|---|---|---|---|---|
| MultVAE, centralized | 0.1714 | 0.1270 | 0.0982 | 0.0924 | 54% |
| FedRAP, federated | 0.0493 | 0.0447 | 0.0386 | 0.0384 | 78% |
| Popularity, baseline | 0.0828 | 0.0770 | 0.0717 | 0.0712 | 86% |
| Random, floor | 0.0028 | 0.0027 | 0.0030 | 0.0028 | - |

## Findings

- MultVAE loses 46% of its accuracy at the strongest budget.
- FedRAP keeps more of its score but sits below the Popularity baseline at
  every budget, including with no privacy applied. Popularity keeps 86%,
  more than FedRAP does.
- Random lands on its analytic floor (10/3430 = 0.0029), which validates
  the scorer end to end.
- Every user's top-10 changed at every budget in both models, except one
  user for MultVAE at eps = 1 (6,034 of 6,035).
- Niche-to-mainstream Recall gap widens 2.03x -> 2.73x (MultVAE) and
  4.48x -> 5.04x (FedRAP). Random's ratio is 1.04x, so the gap is produced
  by the models, not the measurement.

Source: summaries/data/metrics.csv, summaries/data/metrics_by_group.csv
