"""Step 03: Crop and align WorldClim 2.1 baseline and CMIP6 future rasters to Turkey."""

from __future__ import annotations

from refugia.config import load_config


def main() -> None:
    cfg = load_config()
    print(f"[03_prepare_climate] Resolution: {cfg.climate.resolution}")
    raise NotImplementedError("Implement climate raster preparation in Milestone 2/3.")


if __name__ == "__main__":
    main()
