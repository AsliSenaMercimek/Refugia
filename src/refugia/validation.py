"""Spatial block cross-validation and SDM evaluation metrics (AUC, TSS, Boyce index)."""

from __future__ import annotations

import numpy as np
from scipy.stats import spearmanr
from sklearn.cluster import KMeans
from sklearn.metrics import roc_auc_score


def assign_spatial_blocks(
    coords: np.ndarray,
    n_folds: int = 5,
    *,
    seed: int = 42,
) -> np.ndarray:
    """Assign each (lon, lat) coordinate to one of n_folds spatial blocks via k-means."""
    if coords.ndim != 2 or coords.shape[1] != 2:
        raise ValueError("coords must be a 2D array of shape (n_samples, 2).")
    if len(coords) < n_folds:
        raise ValueError("Number of samples must be >= n_folds.")
    km = KMeans(n_clusters=n_folds, n_init="auto", random_state=seed)
    return km.fit_predict(coords)


def compute_tss(
    y_true: np.ndarray,
    y_prob: np.ndarray,
    threshold: float | None = None,
) -> tuple[float, float]:
    """Compute True Skill Statistic (TSS = sensitivity + specificity - 1) and threshold.

    If threshold is None, searches candidate thresholds to maximize TSS.
    """
    y_t = np.asarray(y_true, dtype=int)
    y_p = np.asarray(y_prob, dtype=float)

    def _tss_at(th: float) -> float:
        pred = y_p >= th
        tp = int(np.sum((y_t == 1) & pred))
        fn = int(np.sum((y_t == 1) & ~pred))
        tn = int(np.sum((y_t == 0) & ~pred))
        fp = int(np.sum((y_t == 0) & pred))
        sens = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        spec = tn / (tn + fp) if (tn + fp) > 0 else 0.0
        return sens + spec - 1.0

    if threshold is not None:
        return _tss_at(threshold), float(threshold)

    candidates = np.unique(np.concatenate([np.linspace(0.05, 0.95, 91), y_p]))
    best_tss = -1.0
    best_th = 0.5
    for th in candidates:
        score = _tss_at(float(th))
        if score > best_tss:
            best_tss = score
            best_th = float(th)
    return best_tss, best_th


def compute_auc(y_true: np.ndarray, y_prob: np.ndarray) -> float:
    """Compute ROC-AUC score."""
    return float(roc_auc_score(y_true, y_prob))


def compute_boyce_index(
    y_true: np.ndarray,
    y_prob: np.ndarray,
    n_bins: int = 10,
) -> float:
    """Compute a binned Boyce index (Spearman correlation of P/E ratio vs suitability bin)."""
    y_t = np.asarray(y_true, dtype=int)
    y_p = np.asarray(y_prob, dtype=float)

    edges = np.linspace(0.0, 1.0, n_bins + 1)
    pres_probs = y_p[y_t == 1]
    if len(pres_probs) == 0:
        return float("nan")

    bin_centers: list[float] = []
    pe_ratios: list[float] = []
    total_all = len(y_p)
    total_pres = len(pres_probs)

    for i in range(n_bins):
        lo, hi = edges[i], edges[i + 1]
        if i == n_bins - 1:
            in_all = (y_p >= lo) & (y_p <= hi)
            in_pres = (pres_probs >= lo) & (pres_probs <= hi)
        else:
            in_all = (y_p >= lo) & (y_p < hi)
            in_pres = (pres_probs >= lo) & (pres_probs < hi)

        expected = float(np.sum(in_all)) / total_all
        if expected > 0.0:
            predicted = float(np.sum(in_pres)) / total_pres
            bin_centers.append((lo + hi) / 2.0)
            pe_ratios.append(predicted / expected)

    if len(bin_centers) < 2:
        return float("nan")
    corr, _ = spearmanr(bin_centers, pe_ratios)
    return float(corr)
