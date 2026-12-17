"""Occurrence data cleaning: coordinate validation, deduplication, and spatial thinning."""

from __future__ import annotations

import numpy as np
import pandas as pd

EARTH_RADIUS_KM = 6371.0088


def haversine_km(lat1: float, lon1: float, lat2: np.ndarray, lon2: np.ndarray) -> np.ndarray:
    """Compute great-circle distance in kilometers between a point and arrays of points."""
    lat1_r = np.radians(lat1)
    lon1_r = np.radians(lon1)
    lat2_r = np.radians(lat2)
    lon2_r = np.radians(lon2)

    dlat = lat2_r - lat1_r
    dlon = lon2_r - lon1_r
    a = np.sin(dlat / 2.0) ** 2 + np.cos(lat1_r) * np.cos(lat2_r) * np.sin(dlon / 2.0) ** 2
    return 2.0 * EARTH_RADIUS_KM * np.arcsin(np.sqrt(np.clip(a, 0.0, 1.0)))


def clean_occurrences(
    df: pd.DataFrame,
    *,
    lat_col: str = "decimalLatitude",
    lon_col: str = "decimalLongitude",
    uncertainty_col: str = "coordinateUncertaintyInMeters",
    year_col: str = "year",
    max_uncertainty_m: float = 10000.0,
    min_year: int = 1970,
) -> pd.DataFrame:
    """Filter invalid coordinates, high-uncertainty records, old records, and exact duplicates."""
    cleaned = df.copy()
    cleaned = cleaned.dropna(subset=[lat_col, lon_col])

    # Valid WGS84 bounds and exclude (0, 0) null-island artifacts
    valid_coords = (
        cleaned[lat_col].between(-90.0, 90.0)
        & cleaned[lon_col].between(-180.0, 180.0)
        & ~((cleaned[lat_col] == 0.0) & (cleaned[lon_col] == 0.0))
    )
    cleaned = cleaned.loc[valid_coords]

    if uncertainty_col in cleaned.columns:
        unc = cleaned[uncertainty_col]
        cleaned = cleaned.loc[unc.isna() | (unc <= max_uncertainty_m)]

    if year_col in cleaned.columns:
        yr = cleaned[year_col]
        cleaned = cleaned.loc[yr.isna() | (yr >= min_year)]

    cleaned = cleaned.drop_duplicates(subset=[lat_col, lon_col]).reset_index(drop=True)
    return cleaned


def spatial_thin(
    df: pd.DataFrame,
    min_distance_km: float,
    *,
    lat_col: str = "decimalLatitude",
    lon_col: str = "decimalLongitude",
    seed: int = 42,
) -> pd.DataFrame:
    """Greedily thin points so no two retained records are closer than min_distance_km."""
    if min_distance_km <= 0.0 or len(df) <= 1:
        return df.reset_index(drop=True)

    rng = np.random.default_rng(seed)
    order = rng.permutation(len(df))
    lats = df[lat_col].to_numpy(dtype=float)
    lons = df[lon_col].to_numpy(dtype=float)

    kept_indices: list[int] = []
    for idx in order:
        if not kept_indices:
            kept_indices.append(int(idx))
            continue
        kept_arr = np.array(kept_indices, dtype=int)
        dists = haversine_km(lats[idx], lons[idx], lats[kept_arr], lons[kept_arr])
        if np.all(dists >= min_distance_km):
            kept_indices.append(int(idx))

    kept_indices.sort()
    return df.iloc[kept_indices].reset_index(drop=True)
