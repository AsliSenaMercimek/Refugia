"""Configuration loading and validation for Refugia."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


class ConfigError(ValueError):
    """Raised when configs/config.yaml is missing required fields or has invalid types."""


@dataclass(frozen=True)
class SpeciesConfig:
    name: str
    slug: str
    usage_key: int
    synonyms: list[str]


@dataclass(frozen=True)
class SpatialConfig:
    resolution: str
    crs: str = "EPSG:4326"
    country_iso: str = "TR"


@dataclass(frozen=True)
class ClimateConfig:
    present: str
    future: list[str]
    ssp: list[int]
    gcm: list[str]


@dataclass(frozen=True)
class CVConfig:
    n_folds: int


@dataclass(frozen=True)
class RefugiaConfig:
    species: list[SpeciesConfig]
    spatial: SpatialConfig
    climate: ClimateConfig
    cv: CVConfig
    seed: int

    def get_species(self, name_or_slug: str) -> SpeciesConfig:
        """Look up a configured species by scientific name or slug."""
        target = name_or_slug.strip().lower()
        for sp in self.species:
            if sp.name.lower() == target or sp.slug.lower() == target:
                return sp
        available = ", ".join(sp.slug for sp in self.species)
        raise ConfigError(
            f"Species '{name_or_slug}' not found in config. Available: [{available}]"
        )

    @staticmethod
    def data_dir(stage: str, species_slug: str) -> Path:
        """Return species-scoped data directory: data/<stage>/<species_slug>."""
        return Path("data") / stage / species_slug

    @staticmethod
    def output_dir(species_slug: str, subdir: str | None = None) -> Path:
        """Return species-scoped output directory: outputs/<species_slug>[/<subdir>]."""
        base = Path("outputs") / species_slug
        return base / subdir if subdir else base


def _require_key(mapping: dict[str, Any], key: str, section: str) -> Any:
    if key not in mapping:
        prefix = f"{section}." if section else ""
        raise ConfigError(f"Missing required configuration field: '{prefix}{key}'")
    return mapping[key]


def _require_mapping(value: Any, name: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ConfigError(
            f"Configuration field '{name}' must be a mapping (dict), got {type(value).__name__}."
        )
    return value


def _require_str(value: Any, name: str) -> str:
    if not isinstance(value, str):
        raise ConfigError(
            f"Configuration field '{name}' must be a string, got {type(value).__name__}."
        )
    return value


def _require_nonempty_str(value: Any, name: str) -> str:
    text = _require_str(value, name).strip()
    if not text:
        raise ConfigError(f"Configuration field '{name}' must be a non-empty string.")
    return text


def _require_int(value: Any, name: str) -> int:
    # Note: bool is a subclass of int in Python, so reject bool explicitly.
    if isinstance(value, bool) or not isinstance(value, int):
        raise ConfigError(
            f"Configuration field '{name}' must be an integer, got {type(value).__name__}."
        )
    return value


def _require_list_of(value: Any, elem_type: type, name: str) -> list[Any]:
    if not isinstance(value, list):
        raise ConfigError(
            f"Configuration field '{name}' must be a list, got {type(value).__name__}."
        )
    for idx, item in enumerate(value):
        if elem_type is int and isinstance(item, bool):
            raise ConfigError(
                f"Configuration field '{name}[{idx}]' must be an int, got bool."
            )
        if not isinstance(item, elem_type):
            raise ConfigError(
                f"Configuration field '{name}[{idx}]' must be {elem_type.__name__}, "
                f"got {type(item).__name__}."
            )
    return value


def _parse_species_list(raw_species: Any) -> list[SpeciesConfig]:
    if not isinstance(raw_species, list):
        raise ConfigError(
            f"Configuration field 'species' must be a list, got {type(raw_species).__name__}."
        )
    parsed: list[SpeciesConfig] = []
    for idx, item in enumerate(raw_species):
        prefix = f"species[{idx}]"
        entry = _require_mapping(item, prefix)
        name = _require_nonempty_str(_require_key(entry, "name", prefix), f"{prefix}.name")
        slug = _require_nonempty_str(_require_key(entry, "slug", prefix), f"{prefix}.slug")
        usage_key = _require_int(
            _require_key(entry, "usage_key", prefix), f"{prefix}.usage_key"
        )
        synonyms_raw = entry.get("synonyms", [])
        synonyms = _require_list_of(synonyms_raw, str, f"{prefix}.synonyms")
        parsed.append(
            SpeciesConfig(name=name, slug=slug, usage_key=usage_key, synonyms=synonyms)
        )
    return parsed


def load_config(path: str | Path = "configs/config.yaml") -> RefugiaConfig:
    """Load and validate the project YAML configuration file.

    Parameters
    ----------
    path:
        Path to the YAML configuration file.

    Returns
    -------
    RefugiaConfig
        Validated configuration dataclass instance.

    Raises
    ------
    FileNotFoundError
        If the configuration file does not exist.
    ConfigError
        If required fields are missing or have invalid types/values.
    """
    cfg_path = Path(path)
    if not cfg_path.exists():
        raise FileNotFoundError(f"Configuration file not found: {cfg_path}")

    with cfg_path.open("r", encoding="utf-8") as fh:
        raw = yaml.safe_load(fh)

    if not isinstance(raw, dict):
        raise ConfigError("Top-level configuration must be a YAML mapping.")

    species_list = _parse_species_list(_require_key(raw, "species", ""))

    spatial_raw = _require_mapping(_require_key(raw, "spatial", ""), "spatial")
    resolution = _require_str(
        _require_key(spatial_raw, "resolution", "spatial"),
        "spatial.resolution",
    )
    crs = _require_str(spatial_raw.get("crs", "EPSG:4326"), "spatial.crs")
    country_iso = _require_str(spatial_raw.get("country_iso", "TR"), "spatial.country_iso")

    climate_raw = _require_mapping(_require_key(raw, "climate", ""), "climate")
    present = _require_str(_require_key(climate_raw, "present", "climate"), "climate.present")
    future = _require_list_of(
        _require_key(climate_raw, "future", "climate"), str, "climate.future"
    )
    ssp = _require_list_of(_require_key(climate_raw, "ssp", "climate"), int, "climate.ssp")
    gcm = _require_list_of(_require_key(climate_raw, "gcm", "climate"), str, "climate.gcm")

    cv_raw = _require_mapping(_require_key(raw, "cv", ""), "cv")
    n_folds = _require_int(_require_key(cv_raw, "n_folds", "cv"), "cv.n_folds")
    if n_folds < 2:
        raise ConfigError(f"Configuration field 'cv.n_folds' must be >= 2, got {n_folds}.")

    seed = _require_int(_require_key(raw, "seed", ""), "seed")

    return RefugiaConfig(
        species=species_list,
        spatial=SpatialConfig(resolution=resolution, crs=crs, country_iso=country_iso),
        climate=ClimateConfig(present=present, future=future, ssp=ssp, gcm=gcm),
        cv=CVConfig(n_folds=n_folds),
        seed=seed,
    )
