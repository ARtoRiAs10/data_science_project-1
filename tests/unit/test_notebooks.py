"""Notebook presence/format tests (execution outputs are embedded; re-execution is manual)."""
from pathlib import Path

import nbformat

NB_DIR = Path(__file__).resolve().parents[2] / "notebooks"


def test_fifteen_notebooks_exist_and_are_valid():
    files = sorted(NB_DIR.glob("[0-9][0-9]-*.ipynb"))
    assert len(files) == 15
    for f in files:
        nb = nbformat.read(f, as_version=4)
        nbformat.validate(nb)
        # at least one code cell produced output when executed
        assert any(c.get("outputs") for c in nb.cells if c.cell_type == "code"), f.name
