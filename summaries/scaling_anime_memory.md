# Experiment 2: scaling on the Anime Recommendations Database

45,529 filtered users, shuffled once, nested tiers T1 (2,000) subset of
T2 (6,000) subset of T3 (10,000). Same fixed training budget for both
models. Measured with /usr/bin/time -l.

## Peak RAM (GiB)

| | T1 | T2 | T3 |
|---|---|---|---|
| MultiVAE | 2.39 | 2.45 | 2.51 |
| FedRAP | 6.18 | 21.00 | 36.77 |

## Wall-clock runtime

| | T1 | T2 | T3 |
|---|---|---|---|
| MultiVAE | 54 s | 1 min 51 s | 2 min 6 s |
| FedRAP | 5 min 46 s | 18 min 2 s | 31 min 15 s |

## Findings

- At T3, FedRAP uses 14.6x the memory and 14.9x the runtime.
- The ratio widens with scale: 6.5x at T1, 9.7x at T2, 14.9x at T3.
- FedRAP trains one item table per client every round, so users add models.
  MultiVAE trains one network, so users add only pass length.
- These are fixed-budget runs, not trained to convergence. The comparison
  is fair (same budget for both) but measures cost, not accuracy.

Round budget: 5 federated rounds for both models, no DP, seed 0.
