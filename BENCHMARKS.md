# Benchmarks — data_science_project-1

Reproduce: `PYTHONPATH=src python benchmarks/bench.py` (seeded synthetic data, held-out splits, no downloads).

## What was done and what improved (measured 2026-12-15)

| Project | Baseline (dummy/naive) | Production | Improvement |
|---|---|---|---|
| 05 Linear regression | R² −0.0001, MAE 152.07 | **R² 0.9973, MAE 7.73** | **MAE −94.9%** |
| 06 Logistic regression | acc 50.25% | **acc 88.50%** | **+38.25 pp** |
| 07 Decision tree | acc 50.25% | **acc 83.00%** | **+32.75 pp** |
| 08 Random forest | acc 50.25% | **acc 90.75%** | **+40.50 pp** |
| 11 Time-series forecast | naive MAE 1.9266 | **model MAE 0.3905** | **−79.73% MAE** |
| 02 Cleaning | 100 NaNs in 1000 rows | **0 NaNs** (median imputation) | NaNs eliminated, tested |
| 10 PCA | 20 features | **12 components = 90.5% variance** | **−40% features** at 90% variance |

Other measured outputs: ROC-AUC 0.9345 (project 15), 5-fold CV accuracy 84.69%±1.62pp,
NLP sentiment train accuracy 100% on the 12-doc toy corpus (examples: positive phrase
p=0.578 vs negative p=0.437 — directionally correct, tiny corpus), A/B uplift +3.53%
(p=0.000182, significant). Runtimes: all 15 projects together <1 s locally (bench prints per-project).
Honesty: synthetic separable data inflates absolute accuracies vs real data; the
*relative* gaps vs dummy baselines are the meaningful comparison.
