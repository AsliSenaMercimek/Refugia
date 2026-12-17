# AGENTS.md — Refugia Project Context & Rules

## Project Overview
**Refugia** (*Kalan Yurt*) maps climate refugia for Turkey's endemic species using Species Distribution Models (SDMs) built from GBIF occurrence records and WorldClim 2.1 / CMIP6 climate projections.

## Repository Layout
- `configs/` — YAML configuration (`config.yaml`, `species.yaml`). Never hardcode species, paths, scenarios, or random seeds in code.
- `data/` — Local data storage (`raw/`, `interim/`, `processed/`). Not tracked by git.
- `src/refugia/` — Core Python package (reusable, tested library code).
- `scripts/` — Numbered, reproducible pipeline entrypoints (`01_fetch_gbif.py` through `08_make_report.py`).
- `notebooks/` — Exploratory analysis, diagnostics, and figure prototyping.
- `tests/` — Pytest unit and integration tests.
- `outputs/` — Generated maps, tables, and serialized models. Not tracked by git.
- `app/` — Optional Streamlit interactive map.
- `docs/` — Methodology, data sources, limitations, and issue tracking.

## Scientific & Methodological Rules
1. **No random train/test splits for spatial data.** Always use spatial block cross-validation (`src/refugia/validation.py`) to avoid spatial autocorrelation inflating metrics.
2. **Always record GBIF download DOIs** and metadata alongside raw occurrence downloads.
3. **Mitigate sampling bias** via spatial thinning and target-group (or bias-aware) background sampling.
4. **Screen collinearity** (correlation + VIF) before fitting models; keep an ecologically interpretable bioclimatic feature set.
5. **Quantify uncertainty** across multiple GCMs and SSPs (never report a single climate model run as definitive).
6. **Flag extrapolation** (e.g., MESS / clamping diagnostics) where future climates fall outside the training environmental space.
7. **Reproducibility:** Pin random seeds via `configs/config.yaml`.

## Engineering Rules
- Target Python `>=3.11`, `src/` layout, package name `refugia`.
- Format and lint with `ruff`; test with `pytest`.
- Never commit secrets (`.env`), raw/processed datasets (`data/`), or generated artifacts (`outputs/`).
- Keep functions modular, type-annotated, and covered by unit tests in `tests/`.
