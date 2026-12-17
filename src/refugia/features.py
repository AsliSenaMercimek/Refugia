"""Feature screening via pairwise correlation and Variance Inflation Factor (VIF)."""

from __future__ import annotations

import numpy as np
import pandas as pd


def compute_vif(df: pd.DataFrame) -> pd.Series:
    """Compute Variance Inflation Factor (VIF) for each numeric column in df."""
    numeric = df.select_dtypes(include=[np.number]).dropna()
    if numeric.shape[1] == 0:
        return pd.Series(dtype=float)
    if numeric.shape[1] == 1:
        return pd.Series([1.0], index=numeric.columns, dtype=float)

    X = numeric.to_numpy(dtype=float)
    # Standardize columns for numerical stability
    means = X.mean(axis=0)
    stds = X.std(axis=0)
    stds = np.where(stds == 0.0, 1.0, stds)
    Xs = (X - means) / stds

    vifs: dict[str, float] = {}
    for i, col in enumerate(numeric.columns):
        y = Xs[:, i]
        others = np.delete(Xs, i, axis=1)
        coef, *_ = np.linalg.lstsq(others, y, rcond=None)
        y_hat = others @ coef
        ss_res = float(np.sum((y - y_hat) ** 2))
        ss_tot = float(np.sum((y - y.mean()) ** 2))
        if ss_tot == 0.0:
            vifs[col] = float("inf")
        else:
            r2 = 1.0 - (ss_res / ss_tot)
            vifs[col] = float("inf") if r2 >= 1.0 - 1e-12 else 1.0 / (1.0 - r2)

    return pd.Series(vifs, dtype=float)


def select_features_by_vif(
    df: pd.DataFrame,
    *,
    max_vif: float = 5.0,
) -> list[str]:
    """Iteratively drop the highest-VIF feature until all remaining features have VIF <= max_vif."""
    remaining = list(df.select_dtypes(include=[np.number]).columns)
    while len(remaining) > 1:
        vifs = compute_vif(df[remaining])
        worst_col = str(vifs.idxmax())
        if float(vifs[worst_col]) <= max_vif:
            break
        remaining.remove(worst_col)
    return remaining


def high_correlation_pairs(
    df: pd.DataFrame,
    threshold: float = 0.7,
) -> list[tuple[str, str, float]]:
    """Return pairs of columns whose absolute Pearson correlation exceeds threshold."""
    corr = df.select_dtypes(include=[np.number]).corr().abs()
    cols = list(corr.columns)
    pairs: list[tuple[str, str, float]] = []
    for i in range(len(cols)):
        for j in range(i + 1, len(cols)):
            val = float(corr.iloc[i, j])
            if val > threshold:
                pairs.append((cols[i], cols[j], val))
    return pairs
