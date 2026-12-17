"""Tests for correlation and VIF feature screening."""

from __future__ import annotations

import numpy as np
import pandas as pd

from refugia.features import compute_vif, high_correlation_pairs, select_features_by_vif


def test_vif_drops_collinear_feature() -> None:
    rng = np.random.default_rng(42)
    n = 200
    x1 = rng.normal(size=n)
    x2 = rng.normal(size=n)
    x3 = 2.0 * x1 + rng.normal(scale=0.05, size=n)  # strongly collinear with x1
    df = pd.DataFrame({"bio1": x1, "bio12": x2, "bio5": x3})

    vifs = compute_vif(df)
    assert vifs["bio1"] > 5.0
    assert vifs["bio5"] > 5.0
    assert vifs["bio12"] < 2.0

    selected = select_features_by_vif(df, max_vif=5.0)
    assert len(selected) == 2
    assert "bio12" in selected


def test_high_correlation_pairs() -> None:
    rng = np.random.default_rng(0)
    a = rng.normal(size=100)
    b = a * 0.95 + rng.normal(scale=0.1, size=100)
    c = rng.normal(size=100)
    df = pd.DataFrame({"a": a, "b": b, "c": c})
    pairs = high_correlation_pairs(df, threshold=0.7)
    assert len(pairs) == 1
    assert pairs[0][0] == "a" and pairs[0][1] == "b"
