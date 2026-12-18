"""GBIF occurrence download and DOI provenance recording via pygbif."""

from __future__ import annotations

from pathlib import Path
from typing import Any


def fetch_occurrences(
    taxon_key: int,
    country_iso: str,
    output_dir: str | Path,
) -> Path:
    """Download GBIF occurrence records for a taxon and save raw data with DOI metadata."""
    raise NotImplementedError("GBIF occurrence download will be implemented in Issue #5.")


def save_download_metadata(metadata: dict[str, Any], output_path: str | Path) -> Path:
    """Record GBIF download source, date, query parameters, and DOI to disk."""
    raise NotImplementedError("GBIF DOI metadata logging will be implemented in Issue #5.")
