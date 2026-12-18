"""Species distribution models: Logistic Regression, Random Forest, XGBoost, and Ensemble."""

from __future__ import annotations

from typing import Any


def train_base_models(X: Any, y: Any, folds: Any, seed: int) -> dict[str, Any]:
    """Train baseline Logistic Regression, Random Forest, and XGBoost SDMs."""
    raise NotImplementedError("Base SDM training will be implemented in Issue #15.")


def build_ensemble(models: dict[str, Any], weights: dict[str, float] | None = None) -> Any:
    """Combine calibrated base SDMs into a weighted ensemble predictor."""
    raise NotImplementedError("Ensemble modeling will be implemented in Issue #16.")
