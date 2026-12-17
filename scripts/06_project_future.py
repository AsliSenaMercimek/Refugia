"""Step 06: Project habitat suitability across CMIP6 GCMs/SSPs with extrapolation masking."""

from __future__ import annotations

from refugia.config import load_config


def main() -> None:
    cfg = load_config()
    print(f"[06_project_future] SSPs: {cfg.climate.ssps}, GCMs: {cfg.climate.gcms}")
    raise NotImplementedError("Implement future climate projection in Milestone 5.")


if __name__ == "__main__":
    main()
