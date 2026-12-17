# Project Roadmap & Issues

Development is organized into six milestones:

## Milestone 1: Setup
- [x] Initialize repository structure (`src/refugia`, `scripts`, `configs`, `tests`, `docs`, `notebooks`, `app`)
- [x] Add `pyproject.toml`, `Makefile`, `.gitignore`, `.env.example`, `AGENTS.md`, `LICENSE`
- [x] Configure GitHub Actions CI (`ruff` + `pytest`)

## Milestone 2: Species Selection and Data
- [ ] Screen candidate Turkish endemic species in `notebooks/01_species_selection.ipynb`
- [ ] Populate `configs/species.yaml` and set target species in `configs/config.yaml`
- [ ] Implement `scripts/01_fetch_gbif.py` with DOI logging
- [ ] Download Turkey boundary and WorldClim 2.1 / CMIP6 rasters (`scripts/03_prepare_climate.py`)

## Milestone 3: Cleaning and Exploration
- [ ] Implement `scripts/02_clean_occurrences.py` (coordinate validation, uncertainty filter, spatial thinning)
- [ ] Complete EDA in `notebooks/02_eda_occurrences.ipynb`
- [ ] Implement `scripts/04_build_dataset.py` (background sampling + VIF/correlation feature screening)

## Milestone 4: Modeling
- [ ] Implement spatial block cross-validation and model training in `scripts/05_train_models.py`
- [ ] Compare Logistic Regression, Random Forest, XGBoost, and Ensemble (AUC, TSS, Boyce)
- [ ] Document diagnostics in `notebooks/03_model_diagnostics.ipynb`

## Milestone 5: Future Projection and Refugia Analysis
- [ ] Implement multi-GCM / multi-SSP projections with extrapolation masking (`scripts/06_project_future.py`)
- [ ] Identify climate refugia and overlay protected areas (`scripts/07_refugia_analysis.py`)

## Milestone 6: Outputs and Publication
- [ ] Generate final maps and area-change tables (`scripts/08_make_report.py`, `notebooks/04_results_maps.ipynb`)
- [ ] Update `README.md` with results and figures
- [ ] Finalize optional Streamlit explorer (`app/streamlit_app.py`)
