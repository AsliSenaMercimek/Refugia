"""Publication-quality maps, diagnostic figures, and interactive visualizations."""

from __future__ import annotations

from pathlib import Path
from typing import Any


def plot_suitability_map(
    species: str,
    raster_path: str | Path,
    output_path: str | Path,
    title: str,
) -> Path:
    """Render a habitat suitability or refugia map for a species with consistent styling."""
    raise NotImplementedError("Map rendering will be implemented in Issue #22.")


def plot_response_curves(
    species: str,
    model: Any,
    feature_names: list[str],
    output_path: str | Path,
) -> Path:
    """Plot variable importance and partial dependence response curves for a species."""
    raise NotImplementedError("Model interpretation plots will be implemented in Issue #17.")
