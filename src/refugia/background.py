"""Background (pseudo-absence) point generation strategies."""

from __future__ import annotations

import numpy as np
import pandas as pd


def sample_random_background(
    bounds: tuple[float, float, float, float],
    n_points: int,
    *,
    seed: int = 42,
) -> pd.DataFrame:
    """Sample uniform random background points within (min_lon, min_lat, max_lon, max_lat)."""
    min_lon, min_lat, max_lon, max_lat = bounds
    rng = np.random.default_rng(seed)
    return pd.DataFrame(
        {
            "decimalLongitude": rng.uniform(min_lon, max_lon, size=n_points),
            "decimalLatitude": rng.uniform(min_lat, max_lat, size=n_points),
            "presence": np.zeros(n_points, dtype=int),
        }
    )
