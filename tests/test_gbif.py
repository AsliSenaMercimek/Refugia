"""Unit tests for refugia.gbif (mocked, no network calls)."""

from __future__ import annotations

import json
from pathlib import Path
from unittest.mock import patch

import pytest

from refugia.gbif import (
    REQUIRED_COLUMNS,
    build_download_queries,
    inspect_simple_csv,
    load_gbif_credentials,
    save_download_metadata,
    wait_for_download,
)


def test_build_download_queries_is_broad() -> None:
    queries = build_download_queries(3886619)
    assert queries == ["taxonKey = 3886619", "hasCoordinate = true"]
    assert all("country" not in q.lower() for q in queries)
    assert all("hasgeospatialissue" not in q.lower() for q in queries)


def test_load_gbif_credentials_missing_raises(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    monkeypatch.delenv("GBIF_USER", raising=False)
    monkeypatch.delenv("GBIF_PWD", raising=False)
    monkeypatch.delenv("GBIF_EMAIL", raising=False)
    empty_env = tmp_path / ".env"
    empty_env.write_text("GBIF_USER=\nGBIF_PWD=\nGBIF_EMAIL=\n", encoding="utf-8")
    with pytest.raises(OSError, match="GBIF_USER"):
        load_gbif_credentials(env_path=empty_env)


def test_wait_for_download_backoff_and_failure() -> None:
    statuses = [
        {"status": "PREPARING"},
        {"status": "RUNNING"},
        {"status": "SUCCEEDED", "doi": "10.15468/dl.test"},
    ]
    with (
        patch("refugia.gbif.occurrences.download_meta", side_effect=statuses),
        patch("refugia.gbif.time.sleep") as mock_sleep,
    ):
        meta = wait_for_download("0001", initial_interval_s=1.0, max_interval_s=10.0)
        assert meta["status"] == "SUCCEEDED"
        assert mock_sleep.call_count == 2

    with patch("refugia.gbif.occurrences.download_meta", return_value={"status": "FAILED"}):
        with pytest.raises(RuntimeError, match="FAILED"):
            wait_for_download("0002")


def test_inspect_simple_csv_and_save_metadata(tmp_path: Path) -> None:
    cols = ["gbifID", "decimalLatitude", "decimalLongitude", *REQUIRED_COLUMNS]
    tsv = tmp_path / "sample.csv"
    tsv.write_text(
        "\t".join(cols)
        + "\n"
        + "1\t39.0\t32.0\t10\tHUMAN_OBSERVATION\t\t\tds1\t2023\tCC_BY_4_0\n"
        + "2\t38.5\t33.0\t50\tPRESERVED_SPECIMEN\t\t\tds2\t2022\tCC_BY_NC_4_0\n",
        encoding="utf-8",
    )
    count, parsed_cols, licenses = inspect_simple_csv(tsv)
    assert count == 2
    assert set(REQUIRED_COLUMNS).issubset(set(parsed_cols))
    assert licenses == {"CC_BY_4_0": 1, "CC_BY_NC_4_0": 1}

    meta_path = save_download_metadata(
        "Salvia absconditiflora",
        {"download_key": "0001", "doi": "10.15468/dl.test", "record_count": count},
        tmp_path / "metadata.json",
    )
    saved = json.loads(meta_path.read_text(encoding="utf-8"))
    assert saved["species"] == "Salvia absconditiflora"
    assert saved["record_count"] == 2
