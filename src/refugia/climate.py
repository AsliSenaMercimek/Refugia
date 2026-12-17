"""Climate raster clipping, resampling, and environmental value extraction."""

from __future__ import annotations

from pathlib import Path


def list_bioclim_rasters(directory: str | Path, pattern: str = "*.tif") -> list[Path]:
    """Return sorted GeoTIFF raster paths in a directory."""
    base = Path(directory)
    if not base.exists():
        return []
    return sorted(base.glob(pattern))
