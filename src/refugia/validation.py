"""Spatial block cross-validation and SDM evaluation metrics (AUC, TSS, Boyce index)."""

from __future__ import annotations

from typing import Any


def make_spatial_blocks(coords: Any, n_folds: int, seed: int) -> Any:
    """Partition occurrence and background coordinates into non-overlapping spatial blocks."""
    raise NotImplementedError("Spatial block CV will be implemented in Issue #14.")


def evaluate_predictions(y_true: Any, y_prob: Any) -> dict[str, float]:
    """Compute ROC-AUC, True Skill Statistic (TSS), and Boyce index."""
    raise NotImplementedError("SDM evaluation metrics will be implemented in Issue #15.")
