"""Generate background points, extract predictors, screen collinearity, and save model table."""

from __future__ import annotations

import argparse
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build modeling dataset under data/processed/.")
    parser.add_argument(
        "--config",
        type=Path,
        default=Path("configs/config.yaml"),
        help="Path to the project configuration YAML file.",
    )
    return parser.parse_args()


def main() -> None:
    _ = parse_args()
    raise NotImplementedError("Implemented in Issues #11, #12, and #13.")


if __name__ == "__main__":
    main()
