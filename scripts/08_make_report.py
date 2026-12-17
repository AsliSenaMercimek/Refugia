"""Step 08: Generate publication-ready maps, summary tables, and report artifacts."""

from __future__ import annotations

from refugia.config import load_config


def main() -> None:
    cfg = load_config()
    print(f"[08_make_report] Tables dir: {cfg.paths.outputs_tables}")
    raise NotImplementedError("Implement report generation in Milestone 6.")


if __name__ == "__main__":
    main()
