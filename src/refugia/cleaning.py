"""Occurrence data cleaning, deduplication, and spatial thinning."""

from __future__ import annotations

from typing import Any


def clean_occurrences(df: Any, max_uncertainty_m: float, min_year: int) -> Any:
    """Filter missing/invalid coordinates, duplicates, high uncertainty, and old records."""
    raise NotImplementedError("Occurrence cleaning will be implemented in Issue #8.")


def spatial_thin(df: Any, min_distance_km: float, seed: int) -> Any:
    """Spatially thin occurrence points to reduce geographic sampling bias."""
    raise NotImplementedError("Spatial thinning will be implemented in Issue #9.")
