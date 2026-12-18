"""Climate refugia identification and protected-area conservation priority overlay."""

from __future__ import annotations

from pathlib import Path
from typing import Any


def compute_area_change(
    present_map: Any,
    future_maps: list[Any],
    threshold: float,
) -> dict[str, Any]:
    """Compute gained, lost, and stable suitable area (km2) with uncertainty ranges."""
    raise NotImplementedError("Area change analysis will be implemented in Issue #20.")


def identify_refugia(
    present_map: Any,
    future_maps: list[Any],
    protected_areas_path: str | Path | None = None,
) -> Any:
    """Identify stable climate refugia and optionally overlay protected areas."""
    raise NotImplementedError("Refugia and priority analysis will be implemented in Issue #21.")
