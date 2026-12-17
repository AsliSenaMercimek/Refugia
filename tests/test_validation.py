"""Tests for spatial block CV and SDM evaluation metrics."""

from __future__ import annotations

import numpy as np

from refugia.validation import (
    assign_spatial_blocks,
    compute_auc,
    compute_boyce_index,
    compute_tss,
)


def test_assign_spatial_blocks() -> None:
    rng = np.random.default_rng(42)
    coords = rng.uniform(low=[26.0, 36.0], high=[45.0, 42.0], size=(50, 2))
    folds = assign_spatial_blocks(coords, n_folds=5, seed=42)
    assert folds.shape == (50,)
    assert len(np.unique(folds)) == 5


def test_metrics_perfect_separation() -> None:
    y_true = np.array([0, 0, 0, 0, 0, 1, 1, 1, 1, 1])
    y_prob = np.array([0.05, 0.1, 0.15, 0.2, 0.25, 0.75, 0.8, 0.85, 0.9, 0.95])

    assert compute_auc(y_true, y_prob) == 1.0
    tss, threshold = compute_tss(y_true, y_prob)
    assert tss == 1.0
    assert 0.25 < threshold <= 0.75

    boyce = compute_boyce_index(y_true, y_prob, n_bins=5)
    assert boyce > 0.7
