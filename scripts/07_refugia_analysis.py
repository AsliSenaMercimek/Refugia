"""Step 07: Compute stable climate refugia and conservation priority overlays."""

from __future__ import annotations

from refugia.config import load_config


def main() -> None:
    cfg = load_config()
    print(f"[07_refugia_analysis] Outputs dir: {cfg.paths.outputs_maps}")
    raise NotImplementedError("Implement refugia and protected-area overlay in Milestone 5.")


if __name__ == "__main__":
    main()
