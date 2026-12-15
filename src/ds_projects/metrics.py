"""Shared metric helpers (single source of truth for dashboard + tests + bench)."""
from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.metrics import accuracy_score, f1_score, mean_absolute_error, r2_score


def clf_scores(model, X, y):
    pred = model.predict(X)
    return {"accuracy": round(float(accuracy_score(y, pred)), 4),
            "f1": round(float(f1_score(y, pred, zero_division=0)), 4)}


def reg_scores(model, X, y):
    pred = model.predict(X)
    return {"r2": round(float(r2_score(y, pred)), 4),
            "mae": round(float(mean_absolute_error(y, pred)), 4)}


def dummy_clf_scores(Xtr, ytr, Xte, yte):
    return clf_scores(DummyClassifier(strategy="most_frequent").fit(Xtr, ytr), Xte, yte)


def dummy_reg_scores(Xtr, ytr, Xte, yte):
    return reg_scores(DummyRegressor(strategy="mean").fit(Xtr, ytr), Xte, yte)
