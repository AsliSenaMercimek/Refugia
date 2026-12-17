"""Configuration loading and validation using Pydantic."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml
from pydantic import BaseModel, Field


class ProjectConfig(BaseModel):
    name: str = "refugia"
    seed: int = 42
    country_iso: str = "TR"
    crs: str = "EPSG:4326"


class SpeciesSelectionConfig(BaseModel):
    target: str = "TBD"


class PathsConfig(BaseModel):
    raw_gbif: Path = Path("data/raw/gbif")
    raw_worldclim: Path = Path("data/raw/worldclim")
    raw_boundaries: Path = Path("data/raw/boundaries")
    interim: Path = Path("data/interim")
    processed: Path = Path("data/processed")
    outputs_maps: Path = Path("outputs/maps")
    outputs_tables: Path = Path("outputs/tables")
    outputs_models: Path = Path("outputs/models")


class CleaningConfig(BaseModel):
    max_coordinate_uncertainty_m: float = Field(default=10000.0, ge=0.0)
    min_year: int = Field(default=1970, ge=1800)
    thinning_distance_km: float = Field(default=5.0, ge=0.0)


class ClimateConfig(BaseModel):
    resolution: str = "2.5m"
    baseline_period: str = "1970-2000"
    future_periods: list[str] = Field(default_factory=lambda: ["2041-2060", "2061-2080"])
    ssps: list[str] = Field(default_factory=lambda: ["ssp245", "ssp585"])
    gcms: list[str] = Field(
        default_factory=lambda: ["ACCESS-CM2", "EC-Earth3-Veg", "MIROC6", "MPI-ESM1-2-HR"]
    )


class FeaturesConfig(BaseModel):
    max_correlation: float = Field(default=0.7, gt=0.0, le=1.0)
    max_vif: float = Field(default=5.0, gt=1.0)


class ModelingConfig(BaseModel):
    n_background: int = Field(default=10000, gt=0)
    spatial_block_folds: int = Field(default=5, ge=2)
    algorithms: list[str] = Field(
        default_factory=lambda: ["logistic_regression", "random_forest", "xgboost"]
    )
    suitability_threshold_method: str = "max_tss"


class RefugiaConfig(BaseModel):
    project: ProjectConfig = Field(default_factory=ProjectConfig)
    species: SpeciesSelectionConfig = Field(default_factory=SpeciesSelectionConfig)
    paths: PathsConfig = Field(default_factory=PathsConfig)
    cleaning: CleaningConfig = Field(default_factory=CleaningConfig)
    climate: ClimateConfig = Field(default_factory=ClimateConfig)
    features: FeaturesConfig = Field(default_factory=FeaturesConfig)
    modeling: ModelingConfig = Field(default_factory=ModelingConfig)


class SpeciesEntry(BaseModel):
    id: str
    scientific_name: str
    taxon_key: int
    common_name_tr: str | None = None
    common_name_en: str | None = None
    group: str | None = None
    notes: str | None = None


def _read_yaml(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as fh:
        data = yaml.safe_load(fh)
    return data or {}


def load_config(path: str | Path = "configs/config.yaml") -> RefugiaConfig:
    """Load and validate the main project YAML configuration."""
    raw = _read_yaml(Path(path))
    return RefugiaConfig.model_validate(raw)


def load_species_catalog(path: str | Path = "configs/species.yaml") -> list[SpeciesEntry]:
    """Load candidate species entries from species.yaml."""
    raw = _read_yaml(Path(path))
    candidates = raw.get("candidates") or []
    return [SpeciesEntry.model_validate(item) for item in candidates]
