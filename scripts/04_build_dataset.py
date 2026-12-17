"""Step 04: Sample background points, extract bioclimatic features, and run VIF screening."""

from __future__ import annotations

from refugia.config import load_config


def main() -> None:
    cfg = load_config()
    print(f"[04_build_dataset] Background points: {cfg.modeling.n_background}")
    raise NotImplementedError("Implement modeling dataset builder in Milestone 3/4.")


if __name__ == "__main__":
    main()
