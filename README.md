# data_science_project-1 — 15 data-science projects, beginner → professional

A portfolio of **15 essential data-science topics**, each with a working implementation **and** a Streamlit dashboard view (one app, sidebar = project). All data is seeded synthetic — deterministic, no downloads, no PII — so every number below is reproducible offline.

## Quick start
```bash
pip install -r requirements.txt
streamlit run app.py            # dashboard: pick any of the 15 projects in the sidebar
# headless equivalents:
PYTHONPATH=src python benchmarks/bench.py
PYTHONPATH=src python -m pytest -q
```

## The 15 projects

Each project has **three faces**: the tested module (`src/ds_projects/projects.py`), an **executed Jupyter notebook** ([`notebooks/01-eda.ipynb` … `15-evaluation.ipynb`](notebooks/README.md)), and a Streamlit dashboard view.

| # | Project | Level | Headline skill |
|---|---|---|---|
| 01 | EDA & descriptive statistics | beginner | shape/detect, describe() |
| 02 | Data cleaning & imputation | beginner | NaN handling, IQR clipping |
| 03 | Visualization essentials | beginner | distributions, class balance |
| 04 | Correlation & outliers | beginner | corr matrix, IQR fences |
| 05 | Linear regression | intermediate | R²/MAE vs dummy |
| 06 | Logistic regression | intermediate | scaled pipeline, accuracy/F1 |
| 07 | Decision trees | intermediate | depth/leaves trade-off |
| 08 | Random forest + importance | intermediate | ensembles, feature importance |
| 09 | K-Means clustering | intermediate | inertia, cluster sizes |
| 10 | PCA | advanced | variance explained, −40% dims @90% |
| 11 | Time-series forecasting | advanced | trend+seasonality vs naive |
| 12 | NLP sentiment (TF-IDF) | advanced | text vectorisation + classifier |
| 13 | Recommender (item-item CF) | advanced | cosine similarity |
| 14 | A/B testing | advanced | Welch's t-test, p-values |
| 15 | Evaluation: ROC-AUC, CV | professional | AUC, 5-fold CV, quality gates |

## Benchmark results (measured — [BENCHMARKS.md](BENCHMARKS.md))
| Project | Baseline | Production | Improvement |
|---|---|---|---|
| 08 Random forest | 50.25% acc | **90.75%** | **+40.50 pp** |
| 06 Logistic regression | 50.25% | **88.50%** | **+38.25 pp** |
| 11 Time-series | MAE 1.9266 | **0.3905** | **−79.73% MAE** |
| 05 Linear regression | MAE 152.07 | **7.73** | **−94.9% MAE** |
| 02 Cleaning | 100 NaNs | **0** | eliminated |
| 10 PCA | 20 features | **12 @ 90.5% var** | −40% dims |

Tests: **10 passing, 100% coverage** of `src/ds_projects` (unit + Streamlit AppTest dashboard smoke + BDD Gherkin).

## What improved — X improved Y by doing Z
| X (before) | Improved Y (after) | By doing Z |
|---|---|---|
| Empty repo (name only) | 15 working, tested DS projects | Built UI-free `ds_projects` modules (one `run()` per project) + seeded synthetic datasets |
| No dashboard | Per-project Streamlit views | Single `app.py` sidebar dashboard rendering the same tested computations |
| Accuracy claims would be vibes | Measured deltas vs dummy/naive | Baseline-next-to-production in every supervised project + `benchmarks/bench.py` |
| Notebook-style leakage risk (scale-before-split) | Leakage-safe pipelines | Scalers inside sklearn Pipelines, fitted on train splits only (projects 06/10/15) |
| 0 tests | 10 tests, 100% core coverage | TDD threshold tests (e.g. logistic ≥ dummy+30pp), AppTest rendering, BDD portfolio scenarios |

## Architecture
```mermaid
flowchart LR
  APP["app.py (Streamlit)<br/>sidebar = project"] --> CORE["src/ds_projects/projects.py<br/>01…15 run() -> metrics/dicts"]
  CORE --> DATA["data.py<br/>seeded synthetic sets + splits"]
  CORE --> MET["metrics.py<br/>dummy baselines + scores"]
  APP -.-> TEST["pytest + AppTest + BDD"]
```

## Deployment (best fit: Streamlit)
- **Streamlit Community Cloud (simplest):** push → app.py + `requirements.txt` are already shaped for it (main file `app.py`).
- **Docker (anywhere):** `docker build -t ds . && docker run -p 8501:8501 ds` (non-root, healthcheck on `/_stcore/health`).
- **Render/Railway/Fly:** deploy the Dockerfile as a web service on port 8501.

## Docs & license
[AUDIT.md](AUDIT.md) · [BENCHMARKS.md](BENCHMARKS.md) · [SECURITY.md](SECURITY.md) (OWASP) · [CONTRIBUTING.md](CONTRIBUTING.md) · [CHANGELOG.md](CHANGELOG.md)
License: **GPL-3.0-or-later** (see [LICENSE](LICENSE)).
