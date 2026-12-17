"""GBIF occurrence search, download, and DOI metadata recording."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

GBIF_API_BASE = "https://api.gbif.org/v1"


@dataclass(frozen=True)
class GbifCredentials:
    username: str
    password: str
    email: str


def load_gbif_credentials() -> GbifCredentials:
    """Load GBIF credentials from environment variables (.env)."""
    load_dotenv()
    username = os.getenv("GBIF_USER", "").strip()
    password = os.getenv("GBIF_PWD", "").strip()
    email = os.getenv("GBIF_EMAIL", "").strip()
    if not (username and password and email):
        raise OSError(
            "Missing GBIF credentials. Set GBIF_USER, GBIF_PWD, and GBIF_EMAIL in .env."
        )
    return GbifCredentials(username=username, password=password, email=email)


def record_download_metadata(metadata: dict[str, Any], output_path: str | Path) -> Path:
    """Persist GBIF download DOI and request metadata as JSON."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        json.dump(metadata, fh, indent=2, ensure_ascii=False)
    return path
