"""Unit tests for refugia.config loading and validation."""

from __future__ import annotations

from pathlib import Path

import pytest

from refugia.config import ConfigError, RefugiaConfig, load_config


def test_load_valid_project_config() -> None:
    cfg = load_config(Path("configs/config.yaml"))
    assert isinstance(cfg, RefugiaConfig)
    assert len(cfg.species) >= 1
    sp = cfg.get_species("Salvia absconditiflora")
    assert sp.slug == "salvia_absconditiflora"
    assert sp.usage_key == 3886619
    assert "Salvia cryptantha" in sp.synonyms
    assert cfg.spatial.resolution == "2.5m"
    assert cfg.climate.present == "1970-2000"
    assert cfg.climate.future == ["2041-2060", "2061-2080"]
    assert cfg.climate.ssp == [126, 245, 585]
    assert cfg.cv.n_folds == 5
    assert cfg.seed == 42
    assert cfg.data_dir("raw/gbif", sp.slug) == Path("data/raw/gbif/salvia_absconditiflora")
    assert cfg.output_dir(sp.slug, "maps") == Path("outputs/salvia_absconditiflora/maps")


def test_missing_required_field_raises_config_error(tmp_path: Path) -> None:
    bad_cfg = tmp_path / "missing_seed.yaml"
    bad_cfg.write_text(
        """
species:
  - name: "Salvia absconditiflora"
    slug: "salvia_absconditiflora"
    usage_key: 3886619
spatial:
  resolution: "2.5m"
climate:
  present: "1970-2000"
  future: ["2041-2060"]
  ssp: [245]
  gcm: []
cv:
  n_folds: 5
""".strip(),
        encoding="utf-8",
    )
    with pytest.raises(ConfigError, match="seed"):
        load_config(bad_cfg)


def test_invalid_field_type_raises_config_error(tmp_path: Path) -> None:
    bad_cfg = tmp_path / "bad_type.yaml"
    bad_cfg.write_text(
        """
species:
  - name: "Salvia absconditiflora"
    slug: "salvia_absconditiflora"
    usage_key: "3886619"
spatial:
  resolution: "2.5m"
climate:
  present: "1970-2000"
  future: ["2041-2060"]
  ssp: [245]
  gcm: []
cv:
  n_folds: 5
seed: 42
""".strip(),
        encoding="utf-8",
    )
    with pytest.raises(ConfigError, match="usage_key"):
        load_config(bad_cfg)


def test_invalid_n_folds_raises_config_error(tmp_path: Path) -> None:
    bad_cfg = tmp_path / "bad_folds.yaml"
    bad_cfg.write_text(
        """
species: []
spatial:
  resolution: "2.5m"
climate:
  present: "1970-2000"
  future: ["2041-2060"]
  ssp: [245]
  gcm: []
cv:
  n_folds: 1
seed: 42
""".strip(),
        encoding="utf-8",
    )
    with pytest.raises(ConfigError, match="cv.n_folds"):
        load_config(bad_cfg)
