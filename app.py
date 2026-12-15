"""Streamlit dashboard: one entry point, sidebar selects among 15 projects.
All computation lives in ds_projects.projects (UI-free, tested); this file only renders."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

import streamlit as st

from ds_projects.projects import PROJECTS

st.set_page_config(page_title="Data Science Projects 01-15", layout="wide")
st.title("Data Science Projects — Beginner to Professional")
st.caption("Seeded synthetic data (no downloads, no PII). Pick a project in the sidebar; every number is computed live by the tested `ds_projects` package.")

names = [n for n, _, _ in PROJECTS]
levels = {n: lvl for n, lvl, _ in PROJECTS}
choice = st.sidebar.selectbox("Project", names, index=5)
st.sidebar.markdown("**Level:** " + levels[choice])
fn = {n: f for n, _, f in PROJECTS}[choice]

with st.spinner(f"Running {choice}…"):
    result = fn()

st.subheader(choice)
for key, value in result.items():
    if key in ("frame", "describe", "corr"):
        st.write(f"**{key}**")
        st.dataframe(value)
    elif isinstance(value, dict):
        st.write(f"**{key}**")
        st.dataframe(value, use_container_width=True)
        try:
            st.bar_chart(value)
        except (TypeError, ValueError):
            pass  # non-numeric dicts render as tables only
    elif isinstance(value, list):
        st.write(f"**{key}**: {value}")
    else:
        st.metric(key, value)
