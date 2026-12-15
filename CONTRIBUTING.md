# Contributing

```bash
pip install -e . -r requirements-dev.txt
ruff check .
PYTHONPATH=src python -m pytest -q --cov=src/ds_projects
PYTHONPATH=src python benchmarks/bench.py
streamlit run app.py
```

Rules: new projects go in `projects.py` as a pure `run()` returning metrics (register in `PROJECTS`), must beat/report a dummy baseline, keep seeds fixed, add a threshold test. GPL-3.0-or-later.
