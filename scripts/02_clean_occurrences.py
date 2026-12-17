"""Step 02: Clean occurrence coordinates, deduplicate, and apply spatial thinning."""

from __future__ import annotations

from refugia.config import load_config


def main() -> None:
    cfg = load_config()
    print(f"[02_clean_occurrences] Thinning distance: {cfg.cleaning.thinning_distance_km} km")
    raise NotImplementedError("Implement occurrence cleaning pipeline in Milestone 3.")


if __name__ == "__main__":
    main()
