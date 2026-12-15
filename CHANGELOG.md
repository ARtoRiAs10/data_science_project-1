# Changelog

## 1.1.0
- Added `notebooks/`: one executed Jupyter notebook per project (01–15), outputs embedded, generated from the same tested `run()` functions the dashboard uses. Presence/validity covered by `tests/unit/test_notebooks.py`.

## 1.0.0
- Created the repo from its name: 15 beginner→professional data-science projects (EDA → evaluation gates), each as a tested UI-free module plus a Streamlit dashboard view (`app.py`, sidebar per project).
- Benchmarks vs dummy/naive baselines (BENCHMARKS.md): RF +40.50pp, TS MAE −79.73%, LinReg MAE −94.9%.
- Tests: 10 (unit incl. per-project thresholds, dashboard AppTest, BDD Gherkin) — 100% coverage of `src/ds_projects`.
- Deploy: Streamlit Community Cloud (`requirements.txt` + `app.py`) or Docker (port 8501, non-root).
