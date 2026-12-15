"""BDD scenarios mirroring tests/bdd/data_science.feature."""
import pytest
from pytest_bdd import given, scenario, then, when

from ds_projects.projects import PROJECTS


@scenario("data_science.feature", "Portfolio spans beginner to professional")
def test_portfolio_scenario(): pass


@scenario("data_science.feature", "Every project produces measurable output")
def test_output_scenario(): pass


@pytest.fixture()
def state():
    return {}


@given("the project registry")
def registry(state):
    state["projects"] = PROJECTS


@then("it contains at least 15 projects")
def check_count():
    assert len(PROJECTS) >= 15


@then("the first project is beginner level")
def check_first():
    assert PROJECTS[0][1] == "beginner"


@then("the last project is professional level")
def check_last():
    assert PROJECTS[-1][1] == "professional"


@when("each project runs")
def run_all(state):
    state["results"] = [fn() for _, _, fn in PROJECTS]


@then("each returns at least two metrics or tables")
def check_outputs(state):
    assert all(isinstance(r, dict) and len(r) >= 2 for r in state["results"])
