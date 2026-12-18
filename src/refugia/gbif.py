"""GBIF occurrence download and DOI provenance recording via pygbif."""

from __future__ import annotations

from pathlib import Path
from typing import Any


def fetch_occurrences(
    species: str,
    usage_key: int,
    country_iso: str,
    output_dir: str | Path,
) -> Path:
    """Download GBIF occurrence records for a species into data/raw/gbif/<species>/ with DOI."""
    raise NotImplementedError("GBIF occurrence download will be implemented in Issue #5.")


def save_download_metadata(
    species: str,
    metadata: dict[str, Any],
    output_path: str | Path,
) -> Path:
    """Record GBIF download source, date, query parameters, and DOI for a species."""
    raise NotImplementedError("GBIF DOI metadata logging will be implemented in Issue #5.")
