"""Tests for occurrence cleaning and spatial thinning."""

from __future__ import annotations

import pandas as pd

from refugia.cleaning import clean_occurrences, haversine_km, spatial_thin


def test_clean_occurrences_filters_invalid_and_duplicates() -> None:
    df = pd.DataFrame(
        {
            "decimalLatitude": [37.0, 37.0, 0.0, 95.0, 38.5, 39.0],
            "decimalLongitude": [28.5, 28.5, 0.0, 30.0, 29.0, 30.0],
            "coordinateUncertaintyInMeters": [1000.0, 1000.0, 500.0, 500.0, 25000.0, 2000.0],
            "year": [2020, 2020, 2020, 2020, 2020, 1950],
        }
    )
    cleaned = clean_occurrences(df, max_uncertainty_m=10000.0, min_year=1970)
    assert len(cleaned) == 1
    assert cleaned.iloc[0]["decimalLatitude"] == 37.0


def test_spatial_thin_enforces_minimum_distance() -> None:
    df = pd.DataFrame(
        {
            "decimalLatitude": [37.00, 37.01, 38.50],
            "decimalLongitude": [28.50, 28.51, 30.00],
        }
    )
    thinned = spatial_thin(df, min_distance_km=5.0, seed=42)
    assert len(thinned) == 2
    d = haversine_km(
        thinned.iloc[0]["decimalLatitude"],
        thinned.iloc[0]["decimalLongitude"],
        thinned["decimalLatitude"].to_numpy()[1:],
        thinned["decimalLongitude"].to_numpy()[1:],
    )
    assert float(d[0]) >= 5.0
