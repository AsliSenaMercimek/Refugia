"""WorldClim 2.1 baseline and CMIP6 climate raster downloading, clipping, and alignment."""

from __future__ import annotations

from pathlib import Path


def download_worldclim(
    resolution: str,
    present_period: str,
    future_periods: list[str],
    ssps: list[int],
    gcms: list[str],
    output_dir: str | Path,
) -> list[Path]:
    """Download WorldClim 2.1 baseline and selected CMIP6 future bioclimatic rasters."""
    raise NotImplementedError("WorldClim download will be implemented in Issue #7.")


def clip_and_align_rasters(
    raster_paths: list[Path],
    boundary_path: str | Path,
    output_dir: str | Path,
) -> list[Path]:
    """Clip climate rasters to Turkey's boundary and ensure uniform CRS and resolution."""
    raise NotImplementedError("Climate raster clipping will be implemented in Issue #7.")
