"""Bioclimatic feature selection using correlation screening and VIF."""

from __future__ import annotations

from typing import Any


def compute_vif(df: Any) -> Any:
    """Compute Variance Inflation Factor (VIF) for candidate bioclimatic predictors."""
    raise NotImplementedError("VIF computation will be implemented in Issue #11.")


def select_features(df: Any, max_corr: float, max_vif: float) -> list[str]:
    """Select an ecologically interpretable, low-collinearity subset of 5-8 variables."""
    raise NotImplementedError("Feature selection will be implemented in Issue #11.")
