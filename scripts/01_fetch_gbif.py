"""Step 01: Download species occurrence records from GBIF and record DOI metadata."""

from __future__ import annotations

from refugia.config import load_config


def main() -> None:
    cfg = load_config()
    print(f"[01_fetch_gbif] Target species: {cfg.species.target}")
    raise NotImplementedError("Implement GBIF download workflow in Milestone 2.")


if __name__ == "__main__":
    main()
