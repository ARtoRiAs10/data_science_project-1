# Security & OWASP checklist

Report via GitHub Security Advisories. This app uses seeded synthetic data only — no user data, no credentials, no network calls.

| OWASP 2021 | Assessment |
|---|---|
| A01/A07 Access control/auth | N/A public demo; if you add real data, put the dashboard behind your platform's auth. |
| A03 Injection | No SQL/shell/eval. If you add uploads, validate CSV size/schema (see `load_csv` pattern in sister repo ML_OPS_practice) — never `eval` uploaded code. |
| A05 Misconfiguration | Streamlit headless config committed (`.streamlit/config.toml`); Docker runs non-root; CI `permissions: contents: read`. |
| A06 Vulnerable components | Current-major pins in `requirements.txt`/`pyproject.toml`, Dependabot pip weekly. |
| A09 Error leakage | Project exceptions surface in Streamlit normally; no stack traces with secrets (none exist). |
| Data/privacy | Synthetic data only (statements in AUDIT.md); do not paste real datasets into this portfolio app without review. |
