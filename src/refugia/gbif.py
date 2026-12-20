"""GBIF occurrence download and DOI provenance recording via pygbif."""

from __future__ import annotations

import csv
import json
import os
import time
import zipfile
from collections import Counter
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from pygbif import occurrences

GBIF_BACKBONE_KEY = "d7dddbf4-2cf0-4f39-9b2a-bb099caae36c"

REQUIRED_COLUMNS: tuple[str, ...] = (
    "coordinateUncertaintyInMeters",
    "basisOfRecord",
    "establishmentMeans",
    "issue",
    "datasetKey",
    "year",
    "license",
)

TERMINAL_FAILURE_STATUSES = {"FAILED", "KILLED", "CANCELLED", "FILE_ERASED"}


@dataclass(frozen=True)
class GbifCredentials:
    username: str
    password: str
    email: str

    def __repr__(self) -> str:
        return "GbifCredentials(username='***', password='***', email='***')"


def load_gbif_credentials(env_path: str | Path | None = None) -> GbifCredentials:
    """Load GBIF credentials from environment / .env without ever logging secret values."""
    load_dotenv(dotenv_path=env_path, override=False)
    username = os.getenv("GBIF_USER", "").strip()
    password = os.getenv("GBIF_PWD", "").strip()
    email = os.getenv("GBIF_EMAIL", "").strip()
    missing = [
        name
        for name, val in (
            ("GBIF_USER", username),
            ("GBIF_PWD", password),
            ("GBIF_EMAIL", email),
        )
        if not val
    ]
    if missing:
        raise OSError(
            f"Missing GBIF credentials in environment/.env: {', '.join(missing)}"
        )
    return GbifCredentials(username=username, password=password, email=email)


def build_download_queries(usage_key: int) -> list[str]:
    """Build broad GBIF download predicates (taxonKey + hasCoordinate=true).

    Country and geospatial-issue filters are intentionally omitted here so that
    per-step attrition can be logged transparently during cleaning (Issue #8).
    """
    return [f"taxonKey = {usage_key}", "hasCoordinate = true"]


def dry_run_count(usage_key: int) -> dict[str, Any]:
    """Query GBIF occurrence search API to estimate download size before submitting."""
    queries = build_download_queries(usage_key)
    resp = occurrences.search(
        taxonKey=usage_key,
        hasCoordinate=True,
        checklistKey=GBIF_BACKBONE_KEY,
        limit=0,
    )
    return {
        "usage_key": usage_key,
        "checklist_key": GBIF_BACKBONE_KEY,
        "pred_type": "and",
        "queries": queries,
        "expected_count": int(resp.get("count", 0)),
    }


def wait_for_download(
    download_key: str,
    *,
    timeout_s: float = 600.0,
    initial_interval_s: float = 5.0,
    max_interval_s: float = 30.0,
    backoff_factor: float = 1.5,
) -> dict[str, Any]:
    """Poll GBIF download metadata with exponential backoff until SUCCEEDED or failure."""
    start = time.monotonic()
    interval = initial_interval_s

    while True:
        meta = occurrences.download_meta(download_key)
        status = str(meta.get("status", "UNKNOWN")).upper()
        if status == "SUCCEEDED":
            return meta
        if status in TERMINAL_FAILURE_STATUSES:
            raise RuntimeError(
                f"GBIF download {download_key} failed with status '{status}'."
            )

        elapsed = time.monotonic() - start
        if elapsed >= timeout_s:
            raise TimeoutError(
                f"GBIF download {download_key} timed out after {elapsed:.1f}s "
                f"(last status: '{status}')."
            )

        sleep_time = min(interval, max(0.1, timeout_s - elapsed))
        time.sleep(sleep_time)
        interval = min(max_interval_s, interval * backoff_factor)


def inspect_simple_csv(csv_path: Path) -> tuple[int, list[str], dict[str, int]]:
    """Return (record_count, columns, license_distribution) from a GBIF SIMPLE_CSV file."""
    csv.field_size_limit(10 * 1024 * 1024)
    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh, delimiter="\t")
        columns = list(reader.fieldnames or [])
        licenses: Counter[str] = Counter()
        count = 0
        for row in reader:
            count += 1
            lic = (row.get("license") or "UNKNOWN").strip() or "UNKNOWN"
            licenses[lic] += 1
    return count, columns, dict(licenses)


def save_download_metadata(
    species: str,
    metadata: dict[str, Any],
    output_path: str | Path,
) -> Path:
    """Record GBIF download source, date, query parameters, and DOI for a species."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {"species": species, **metadata}
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return path


def fetch_occurrences(
    species: str,
    usage_key: int,
    output_dir: str | Path,
    *,
    fmt: str = "SIMPLE_CSV",
    timeout_s: float = 600.0,
) -> dict[str, Any]:
    """Download GBIF occurrence records for a species into output_dir with DOI metadata."""
    creds = load_gbif_credentials()
    queries = build_download_queries(usage_key)

    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    result = occurrences.download(
        queries,
        format=fmt,
        user=creds.username,
        pwd=creds.password,
        email=creds.email,
        pred_type="and",
        checklistKey=GBIF_BACKBONE_KEY,
    )
    download_key = result[0] if isinstance(result, (list, tuple)) else str(result)

    meta = wait_for_download(download_key, timeout_s=timeout_s)
    doi = str(meta.get("doi", ""))
    download_date = datetime.now(UTC).strftime("%Y-%m-%d")

    zip_info = occurrences.download_get(download_key, path=str(out_dir))
    zip_path = (
        Path(zip_info["path"])
        if isinstance(zip_info, dict)
        else out_dir / f"{download_key}.zip"
    )

    extracted_csv: Path | None = None
    with zipfile.ZipFile(zip_path, "r") as zf:
        zf.extractall(out_dir)
        for member in zf.namelist():
            if member.endswith(".csv") or member == "occurrence.txt":
                extracted_csv = out_dir / member
                break

    if extracted_csv is None or not extracted_csv.exists():
        raise FileNotFoundError(f"No occurrence CSV/TXT found inside {zip_path}.")

    record_count, columns, license_dist = inspect_simple_csv(extracted_csv)
    missing_cols = [col for col in REQUIRED_COLUMNS if col not in columns]

    doi_url = f"https://doi.org/{doi}" if doi and not doi.startswith("http") else doi
    citation = f"GBIF.org ({download_date}) GBIF Occurrence Download {doi_url}".strip()

    metadata = {
        "source": "GBIF",
        "download_date": download_date,
        "download_key": download_key,
        "doi": doi,
        "doi_url": doi_url,
        "citation": citation,
        "format": fmt,
        "checklist_key": GBIF_BACKBONE_KEY,
        "pred_type": "and",
        "queries": queries,
        "request_predicate": meta.get("request", {}).get("predicate"),
        "record_count": record_count,
        "license_distribution": license_dist,
        "columns": columns,
        "missing_required_columns": missing_cols,
        "data_file": extracted_csv.name,
        "zip_file": zip_path.name,
    }
    save_download_metadata(species, metadata, out_dir / "metadata.json")
    return metadata
