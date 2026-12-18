"""Future CMIP6 habitat suitability projection and extrapolation diagnostics."""

from __future__ import annotations

from pathlib import Path
from typing import Any


def project_scenario(model: Any, raster_stack: list[Path], output_path: str | Path) -> Path:
    """Project fitted SDM suitability onto a future GCM x SSP climate raster stack."""
    raise NotImplementedError("Scenario projection will be implemented in Issue #18.")


def compute_extrapolation_mask(train_env: Any, future_env: Any) -> Any:
    """Flag pixels where future climate conditions fall outside the training range."""
    raise NotImplementedError("Extrapolation analysis will be implemented in Issue #19.")
