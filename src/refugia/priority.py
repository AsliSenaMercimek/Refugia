"""Climate refugia identification and protected-area conservation priority overlay."""

from __future__ import annotations

from pathlib import Path
from typing import Any


def compute_area_change(
    species: str,
    present_map: Any,
    future_maps: list[Any],
    threshold: float,
) -> dict[str, Any]:
    """Compute gained, lost, and stable suitable area (km2) for a species with uncertainty."""
    raise NotImplementedError("Area change analysis will be implemented in Issue #20.")


def identify_refugia(
    species: str,
    present_map: Any,
    future_maps: list[Any],
    protected_areas_path: str | Path | None = None,
) -> Any:
    """Identify stable climate refugia for a species and optionally overlay protected areas."""
    raise NotImplementedError("Refugia and priority analysis will be implemented in Issue #21.")
