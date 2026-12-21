# FedRAP extension (ML-1M, differential privacy)

Code lives in the fork, not in this repo (see /fedrap/ in .gitignore):

  https://github.com/sher-prog/FedRAP/tree/paper2-pipeline

15 commits against upstream d6ee2ac: 18 code and result files, 1,564
insertions, 39 deletions, plus 36 saved prediction files and 42 logs.
Written from scratch: utils/paper2_data.py, check_paper2_loader.py,
scripts/score_recommendations.py, scripts/baseline.py, scripts/run_grid.sh,
scripts/collect_results.py, scripts/make_anime_tiers.py.

Results: summaries/data/metrics.csv, metrics_by_group.csv, summary.csv
