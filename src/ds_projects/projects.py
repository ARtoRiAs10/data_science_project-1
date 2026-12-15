"""Projects 01-15. Each run() returns plain dicts/frames (no Streamlit objects),
so every project is unit-testable and benchmarkable headlessly."""
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

from . import data as D
from .metrics import clf_scores, dummy_clf_scores, dummy_reg_scores, reg_scores

TEXTS = ["great product love it", "terrible experience waste of money", "good quality fast delivery",
         "awful broke on day one", "excellent would buy again", "bad service rude staff",
         "happy customer great value", "worst purchase ever disappointed", "nice one recommended",
         "horrible quality do not buy", "fantastic experience five stars", "poor packaging damaged item"]
LABELS = [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0]


def p01_eda():
    df, y = D.classification(1000)
    return {"shape": list(df.shape), "target_mean": round(float(y.mean()), 4),
            "describe": df.describe().round(3), "frame": df.head()}


def p02_cleaning():
    df = D.dirty_frame()
    before_na = int(df.isna().sum().sum())
    cleaned = df.copy()
    cleaned[["a", "b", "c"]] = SimpleImputer(strategy="median").fit_transform(cleaned[["a", "b", "c"]])
    q1, q3 = cleaned["c"].quantile([0.25, 0.75])
    iqr = q3 - q1
    lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    outliers_before = int(((cleaned["c"] < lo) | (cleaned["c"] > hi)).sum())
    cleaned["c"] = cleaned["c"].clip(lo, hi)
    return {"rows": len(df), "nan_before": before_na, "nan_after": int(cleaned.isna().sum().sum()),
            "outliers_c_before_clip": outliers_before, "frame": cleaned.head()}


def p03_visualization():
    df, _ = D.classification(1000)
    _, y = D.classification(1000)
    return {"frame": df.head(), "class_counts": {int(k): int(v) for k, v in y.value_counts().sort_index().items()},
            "means": df.mean().round(3).to_dict()}


def p04_correlation_outliers():
    df = D.dirty_frame()
    corr = df.corr(numeric_only=True).round(3)
    q1, q3 = df["a"].dropna().quantile([0.25, 0.75]); iqr = q3 - q1
    n_out = int(((df["a"] < q1 - 1.5 * iqr) | (df["a"] > q3 + 1.5 * iqr)).sum())
    return {"corr": corr, "a_outliers_iqr": n_out}


def p05_linear_regression():
    Xtr, Xte, ytr, yte = D.split_regression()
    m = LinearRegression().fit(Xtr, ytr)
    return {"production": reg_scores(m, Xte, yte), "baseline_dummy": dummy_reg_scores(Xtr, ytr, Xte, yte)}


def p06_logistic_regression():
    Xtr, Xte, ytr, yte = D.split_classification()
    m = Pipeline([("sc", StandardScaler()), ("lr", LogisticRegression(max_iter=1000, random_state=D.SEED))]).fit(Xtr, ytr)
    return {"production": clf_scores(m, Xte, yte), "baseline_dummy": dummy_clf_scores(Xtr, ytr, Xte, yte)}


def p07_decision_tree():
    Xtr, Xte, ytr, yte = D.split_classification()
    m = DecisionTreeClassifier(random_state=D.SEED).fit(Xtr, ytr)
    return {"production": clf_scores(m, Xte, yte), "baseline_dummy": dummy_clf_scores(Xtr, ytr, Xte, yte),
            "depth": int(m.get_depth()), "leaves": int(m.get_n_leaves())}


def p08_random_forest():
    Xtr, Xte, ytr, yte = D.split_classification()
    mc = RandomForestClassifier(n_estimators=100, random_state=D.SEED).fit(Xtr, ytr)
    importances = mc.feature_importances_
    top = int(np.argmax(importances))
    return {"production": clf_scores(mc, Xte, yte), "baseline_dummy": dummy_clf_scores(Xtr, ytr, Xte, yte),
            "top_feature": f"f{top}", "top_importance": round(float(importances[top]), 4)}


def p09_kmeans():
    X, _ = D.classification(2000)
    km = KMeans(n_clusters=3, n_init=10, random_state=D.SEED).fit(X)
    sizes = pd.Series(km.labels_).value_counts().sort_index().to_dict()
    return {"inertia": round(float(km.inertia_), 2), "cluster_sizes": {int(k): int(v) for k, v in sizes.items()}}


def p10_pca():
    X, _ = D.classification(2000)
    Xs = StandardScaler().fit_transform(X)
    pca = PCA(random_state=D.SEED).fit(Xs)
    cum = np.cumsum(pca.explained_variance_ratio_)
    k90 = int(np.argmax(cum >= 0.90) + 1)
    return {"components_for_90pct": k90, "cumulative_90pct": round(float(cum[k90 - 1]), 4),
            "explained_first5": [round(float(v), 4) for v in pca.explained_variance_ratio_[:5]]}


def p11_time_series():
    rng = np.random.default_rng(D.SEED)
    t = np.arange(200)
    series = 20 + 0.05 * t + 3 * np.sin(t / 10) + rng.normal(0, 0.5, len(t))
    train, test = series[:160], series[160:]
    feats = lambda idx: np.column_stack([idx, np.sin(idx / 10), np.cos(idx / 10), np.ones_like(idx, dtype=float)])
    m = LinearRegression().fit(feats(t[:160].astype(float)), train)
    pred = m.predict(feats(t[160:].astype(float)))
    naive_err = float(np.mean(np.abs(test - train[-1])))
    model_err = float(np.mean(np.abs(test - pred)))
    return {"naive_mae": round(naive_err, 4), "model_mae": round(model_err, 4),
            "improvement_pct": round(100 * (naive_err - model_err) / naive_err, 2) if naive_err else 0.0}


def p12_nlp_sentiment():
    vec = TfidfVectorizer(ngram_range=(1, 2))
    X = vec.fit_transform(TEXTS)
    m = LogisticRegression(random_state=D.SEED).fit(X, LABELS)
    proba = m.predict_proba(vec.transform(["great love excellent", "terrible awful worst"]))
    return {"train_accuracy": round(float(m.score(X, LABELS)), 4),
            "example_positive_prob": round(float(proba[0][1]), 4),
            "example_negative_prob": round(float(proba[1][1]), 4), "n_docs": len(TEXTS)}


def p13_recommender():
    rng = np.random.default_rng(D.SEED)
    users = [f"u{i}" for i in range(8)]; items = [f"i{j}" for j in range(6)]
    R = pd.DataFrame(rng.integers(1, 6, size=(8, 6)), index=users, columns=items).astype(float)
    # cosine item-item similarity
    from sklearn.metrics.pairwise import cosine_similarity
    sim = pd.DataFrame(cosine_similarity(R.T), index=items, columns=items)
    target_user = R.loc["u0"]
    recs = [i for i in sim.columns if target_user[i] <= 2]  # low-rated = candidates to improve
    return {"similarity_i0_i1": round(float(sim.loc["i0", "i1"]), 4),
            "top_unrated_for_u0": recs[:3], "ratings_shape": list(R.shape)}


def p14_ab_test():
    rng = np.random.default_rng(D.SEED)
    a = rng.normal(100, 15, 500); b = rng.normal(104, 15, 500)
    t, p = stats.ttest_ind(a, b, equal_var=False)
    return {"mean_a": round(float(a.mean()), 3), "mean_b": round(float(b.mean()), 3),
            "uplift_pct": round(float(100 * (b.mean() - a.mean()) / a.mean()), 2),
            "t_stat": round(float(t), 4), "p_value": round(float(p), 6),
            "significant_05": bool(p < 0.05)}


def p15_evaluation():
    Xtr, Xte, ytr, yte = D.split_classification()
    m = Pipeline([("sc", StandardScaler()), ("lr", LogisticRegression(max_iter=1000, random_state=D.SEED))]).fit(Xtr, ytr)
    proba = m.predict_proba(Xte)[:, 1]
    cv = cross_val_score(LogisticRegression(max_iter=1000, random_state=D.SEED),
                         StandardScaler().fit_transform(Xtr), ytr, cv=5, scoring="accuracy")
    return {"production": clf_scores(m, Xte, yte), "roc_auc": round(float(roc_auc_score(yte, proba)), 4),
            "cv_accuracy_mean": round(float(cv.mean()), 4), "cv_accuracy_std": round(float(cv.std()), 4)}


PROJECTS = [
    ("01 · EDA & descriptive statistics", "beginner", p01_eda),
    ("02 · Data cleaning & imputation", "beginner", p02_cleaning),
    ("03 · Data visualization essentials", "beginner", p03_visualization),
    ("04 · Correlation & outlier detection", "beginner", p04_correlation_outliers),
    ("05 · Linear regression", "intermediate", p05_linear_regression),
    ("06 · Logistic regression classification", "intermediate", p06_logistic_regression),
    ("07 · Decision trees", "intermediate", p07_decision_tree),
    ("08 · Random forest & feature importance", "intermediate", p08_random_forest),
    ("09 · K-Means clustering", "intermediate", p09_kmeans),
    ("10 · PCA dimensionality reduction", "advanced", p10_pca),
    ("11 · Time-series forecasting (trend+seasonality)", "advanced", p11_time_series),
    ("12 · NLP sentiment (TF-IDF)", "advanced", p12_nlp_sentiment),
    ("13 · Recommender systems (item-item CF)", "advanced", p13_recommender),
    ("14 · A/B testing & hypothesis tests", "advanced", p14_ab_test),
    ("15 · Model evaluation: ROC, CV, gates", "professional", p15_evaluation),
]
