"""Download, clip, and align WorldClim 2.1 baseline and CMIP6 future rasters to Turkey."""

from __future__ import annotations

import argparse
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Prepare WorldClim baseline and CMIP6 rasters.")
    parser.add_argument(
        "--config",
        type=Path,
        default=Path("configs/config.yaml"),
        help="Path to the project configuration YAML file.",
    )
    return parser.parse_args()


def main() -> None:
    _ = parse_args()
    raise NotImplementedError("Implemented in Issue #7.")


if __name__ == "__main__":
    main()
