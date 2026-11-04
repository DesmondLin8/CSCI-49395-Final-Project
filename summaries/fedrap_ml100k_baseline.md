# FedRAP baseline, MovieLens-100K

This is our reproduction of FedRAP on MovieLens-100K, run with lambda = 1e-3 (the default 0.1 diverged; see the README), 100 rounds and 3 seeds. All numbers are test-set percentages under FedRAP's own evaluation protocol: each user's held-out item is ranked against 99 sampled items the user has not interacted with.

## Main result (final round, 100)

| Seed | HR@10 | NDCG@10 | Train loss, start to end |
|---|---|---|---|
| 0 | 99.89 | 96.95 | 0.2068 to 0.0195 |
| 1 | 99.89 | 96.97 | 0.1955 to 0.0189 |
| 2 | 99.89 | 96.90 | 0.2335 to 0.0252 |
| **Ours, mean +- std** | **99.89 +- 0.00** | **96.94 +- 0.04** | |
| Paper (ICLR 2024) | 97.09 +- 0.56 | 87.81 +- 2.00 | |

## Round chosen by best validation HR@10 (for reference)

| Seed | Best-val round | HR@10 | NDCG@10 |
|---|---|---|---|
| 0 | 69 | 99.36 | 94.17 |
| 1 | 100 | 99.89 | 96.97 |
| 2 | 73 | 99.89 | 94.52 |
| Mean +- std | | 99.72 +- 0.31 | 95.22 +- 1.53 |

## Notes

- Our results are higher than the paper reports (HR@10 99.89 vs 97.09, NDCG@10 96.94 vs 87.81). We have not determined why.
- HR@10 is at its maximum: on every seed, 942 of the 943 users have their held-out item ranked in the top 10 out of 100 candidates. A metric stuck at its ceiling cannot show an accuracy drop, so it cannot show a privacy-accuracy trade-off. Our DP experiments will use the team's evaluation protocol instead.
- We report the final round as the main result. Validation HR@10 reached 100% on seeds 0 and 2, so picking the best-validation round just picks the first round that reached 100%, which is arbitrary (rounds 69 and 73) and gave lower test scores than the final round.
- Training loss fell from roughly 0.2 to roughly 0.02 on all three seeds, so training was stable at lambda = 1e-3.
- Std is the sample standard deviation over the 3 seeds.
