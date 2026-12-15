# Notebooks — one per project (executed, outputs embedded)

Each notebook runs the same tested `src/ds_projects/projects.py` function the
Streamlit dashboard renders, so notebook = dashboard = tests = benchmarks.

| # | Notebook | Level |
|---|---|---|
| 01 | `01-eda.ipynb` | beginner |
| 02 | `02-data-cleaning.ipynb` | beginner |
| 03 | `03-visualization.ipynb` | beginner |
| 04 | `04-correlation-outliers.ipynb` | beginner |
| 05 | `05-linear-regression.ipynb` | intermediate |
| 06 | `06-logistic-regression.ipynb` | intermediate |
| 07 | `07-decision-trees.ipynb` | intermediate |
| 08 | `08-random-forest.ipynb` | intermediate |
| 09 | `09-kmeans.ipynb` | intermediate |
| 10 | `10-pca.ipynb` | advanced |
| 11 | `11-time-series.ipynb` | advanced |
| 12 | `12-nlp-sentiment.ipynb` | advanced |
| 13 | `13-recommender.ipynb` | advanced |
| 14 | `14-ab-testing.ipynb` | advanced |
| 15 | `15-evaluation.ipynb` | professional |

Re-run any notebook: `cd notebooks && jupyter lab 01-eda.ipynb` (needs `pip install -e ..` or the built-in `../src` path insert; install deps from `../requirements.txt`).
