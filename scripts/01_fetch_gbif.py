"""Download GBIF occurrence records for configured species and save DOI metadata."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from refugia.config import load_config
from refugia.gbif import dry_run_count, fetch_occurrences


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Fetch GBIF occurrence records and record DOI.")
    parser.add_argument(
        "--config",
        type=Path,
        default=Path("configs/config.yaml"),
        help="Path to the project configuration YAML file.",
    )
    parser.add_argument(
        "--species",
        type=str,
        default=None,
        help="Species name or slug from config.yaml (defaults to all configured species).",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print query predicates and expected GBIF record count without downloading.",
    )
    parser.add_argument(
        "--format",
        dest="fmt",
        type=str,
        default="SIMPLE_CSV",
        choices=["SIMPLE_CSV", "DWCA"],
        help="GBIF download format (default: SIMPLE_CSV).",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=600.0,
        help="Maximum seconds to wait for GBIF download completion.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    cfg = load_config(args.config)
    targets = [cfg.get_species(args.species)] if args.species else cfg.species

    if not targets:
        raise SystemExit("No species configured in config.yaml.")

    for sp in targets:
        if args.dry_run:
            summary = dry_run_count(sp.usage_key)
            summary["species"] = sp.name
            summary["slug"] = sp.slug
            print(json.dumps(summary, indent=2, ensure_ascii=False))
            continue

        out_dir = cfg.data_dir("raw/gbif", sp.slug)
        metadata = fetch_occurrences(
            species=sp.name,
            usage_key=sp.usage_key,
            output_dir=out_dir,
            fmt=args.fmt,
            timeout_s=args.timeout,
        )
        print(
            json.dumps(
                {
                    "species": sp.name,
                    "download_key": metadata["download_key"],
                    "doi": metadata["doi"],
                    "citation": metadata["citation"],
                    "record_count": metadata["record_count"],
                    "license_distribution": metadata["license_distribution"],
                    "missing_required_columns": metadata["missing_required_columns"],
                    "output_dir": str(out_dir),
                },
                indent=2,
                ensure_ascii=False,
            )
        )


if __name__ == "__main__":
    main()
