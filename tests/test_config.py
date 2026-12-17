"""Tests for configuration loading and validation."""

from __future__ import annotations

from pathlib import Path

from refugia.config import RefugiaConfig, load_config, load_species_catalog


def test_load_default_config() -> None:
    cfg = load_config(Path("configs/config.yaml"))
    assert isinstance(cfg, RefugiaConfig)
    assert cfg.project.name == "refugia"
    assert cfg.project.country_iso == "TR"
    assert cfg.modeling.spatial_block_folds >= 2
    assert len(cfg.climate.ssps) >= 1


def test_load_species_catalog_empty_allowed() -> None:
    species = load_species_catalog(Path("configs/species.yaml"))
    assert isinstance(species, list)
