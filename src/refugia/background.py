"""Background (pseudo-absence) sampling: random and target-group strategies."""

from __future__ import annotations

from pathlib import Path
from typing import Any


def sample_random_background(boundary_path: str | Path, n_points: int, seed: int) -> Any:
    """Generate uniform random background points within the study boundary."""
    raise NotImplementedError("Random background sampling will be implemented in Issue #12.")


def sample_target_group_background(target_group_df: Any, n_points: int, seed: int) -> Any:
    """Sample bias-matched background points from target-group occurrence records."""
    raise NotImplementedError("Target-group background sampling will be implemented in Issue #12.")
