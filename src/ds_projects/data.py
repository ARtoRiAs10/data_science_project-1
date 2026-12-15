"""Seeded datasets shared by projects. Deterministic given SEED."""
import numpy as np
import pandas as pd
from sklearn.datasets import (
    make_classification,
    make_regression,
)
from sklearn.model_selection import train_test_split

SEED = 42


def classification(n=2000):
    X, y = make_classification(n_samples=n, n_features=20, n_informative=12,
                               n_redundant=4, random_state=SEED)
    cols = [f"f{i}" for i in range(X.shape[1])]
    return pd.DataFrame(X, columns=cols), pd.Series(y, name="target")


def regression(n=2000):
    X, y = make_regression(n_samples=n, n_features=10, noise=10.0, random_state=SEED)
    cols = [f"x{i}" for i in range(X.shape[1])]
    return pd.DataFrame(X, columns=cols), pd.Series(y, name="target")


def dirty_frame(n=1000):
    """Frame with NaNs + outliers, for cleaning projects."""
    rng = np.random.default_rng(SEED)
    df = pd.DataFrame({"a": rng.normal(0, 1, n), "b": rng.normal(10, 2, n), "c": rng.normal(5, 1, n)})
    df.loc[rng.choice(n, 60, replace=False), "a"] = np.nan
    df.loc[rng.choice(n, 40, replace=False), "b"] = np.nan
    df.iloc[0, 2] = 500.0  # gross outlier
    df.iloc[1, 2] = -300.0
    return df


def split_classification(n=2000, test_size=0.2):
    X, y = classification(n)
    return train_test_split(X, y, test_size=test_size, random_state=SEED, stratify=y)


def split_regression(n=2000, test_size=0.2):
    X, y = regression(n)
    return train_test_split(X, y, test_size=test_size, random_state=SEED)
