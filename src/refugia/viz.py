"""Mapping and figure generation helpers for Refugia."""

from __future__ import annotations

from pathlib import Path


def ensure_output_dir(path: str | Path) -> Path:
    """Ensure the parent directory for a figure/map output exists."""
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    return out
