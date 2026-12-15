# AUDIT — data_science_project-1 (SKILL.md Phase 0; Modules C + F)

Detected: **empty repo** on GitHub (no commits/branches) named *data science project* — built from the name: a beginner→professional portfolio of ≥15 essential DS topics, each with a Streamlit dashboard view.

## Design decisions
- **UI-free core** (`src/ds_projects/projects.py`): every project is a pure `run() -> dict` function; `app.py` only renders. This is what makes TDD/BDD + benchmarks possible headlessly (Streamlit AppTest covers rendering).
- **Seeded synthetic data only** (`data.py`): deterministic, downloadable-nothing, no PII/licence issues; the same generators back tests, dashboard, and bench so numbers agree everywhere.
- **Baselines everywhere**: every supervised project reports a dummy/naive baseline next to the production model — improvement claims are measured deltas, not vibes.
- Leakage hygiene demonstrated in methodology: scalers inside Pipelines/fit on train only (projects 06/15, 10), stratified seeded splits.

## 15 projects (beginner → professional)
01 EDA · 02 cleaning/imputation · 03 visualization · 04 correlation/outliers · 05 linear regression · 06 logistic regression · 07 decision trees · 08 random forest + importance · 09 K-Means · 10 PCA · 11 time-series forecasting · 12 NLP sentiment (TF-IDF) · 13 recommender (item-item CF) · 14 A/B testing · 15 evaluation (ROC-AUC, CV, gates)

Gates: ruff ✓ | pytest 10 ✓ (100% coverage of `src/ds_projects`) | bench ✓ | dashboard AppTest ✓ | docker build — see README deployment
Needs human: none for the synthetic portfolio. To use real data: swap generators in `data.py`, keep seeds/splits, re-run bench (numbers will drop to realistic levels — that's expected and honest).
