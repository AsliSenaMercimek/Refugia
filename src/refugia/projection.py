"""Future climate scenario projection and extrapolation (MESS) diagnostics."""

from __future__ import annotations

import numpy as np


def compute_extrapolation_mask(
    train_features: np.ndarray,
    future_features: np.ndarray,
) -> np.ndarray:
    """Return boolean mask where True indicates future climate lies outside training range."""
    mins = np.nanmin(train_features, axis=0)
    maxs = np.nanmax(train_features, axis=0)
    outside = (future_features < mins) | (future_features > maxs)
    return np.any(outside, axis=1)
