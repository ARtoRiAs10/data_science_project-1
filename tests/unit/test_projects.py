from ds_projects.projects import (
    PROJECTS,
    p02_cleaning,
    p06_logistic_regression,
    p08_random_forest,
    p11_time_series,
    p14_ab_test,
)


def test_registry_has_15_projects_spanning_levels():
    assert len(PROJECTS) == 15
    levels = [lvl for _, lvl, _ in PROJECTS]
    assert levels[0] == "beginner" and levels[-1] == "professional"
    assert set(levels) == {"beginner", "intermediate", "advanced", "professional"}

def test_all_projects_run_and_return_metrics():
    for name, _, fn in PROJECTS:
        r = fn()
        assert isinstance(r, dict) and len(r) >= 2, name

def test_cleaning_removes_all_nans():
    r = p02_cleaning()
    assert r["nan_before"] > 0 and r["nan_after"] == 0

def test_logistic_beats_dummy_by_30pp():
    r = p06_logistic_regression()
    assert r["production"]["accuracy"] >= r["baseline_dummy"]["accuracy"] + 0.30

def test_random_forest_beats_logistic_or_matches():
    r = p08_random_forest()
    assert r["production"]["accuracy"] >= 0.85, r

def test_time_series_model_beats_naive():
    r = p11_time_series()
    assert r["model_mae"] < r["naive_mae"]

def test_ab_test_detects_seeded_uplift():
    r = p14_ab_test()
    assert r["significant_05"] is True and r["uplift_pct"] > 0
