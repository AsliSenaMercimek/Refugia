# Refugia

**Climate refugia mapping for Turkey's endemic species.**
*Kalan Yurt: Endemik türler için iklim değişimi altında kararlı yaşam alanı haritası.*

![Python](https://img.shields.io/badge/python-3.11+-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-in%20progress-orange)

Where will Turkey's endemic species survive climate change?

Refugia builds species distribution models (SDMs) from GBIF occurrence records and WorldClim climate data, projects suitable habitat under CMIP6 future scenarios, and identifies **climate refugia**: areas that stay suitable now and in the future. These areas are candidates for conservation priority.

> **Status:** Work in progress. Target species: `TBD` (see [Roadmap](#roadmap)).

---

## The problem

Endemic species live only in a limited area. As the climate warms, their suitable habitat can shrink or shift, and they cannot be conserved everywhere. Conservation resources are limited, so the question is: **which areas should be protected first?**

## Approach

1. **Occurrences:** download species records from GBIF, clean them (invalid coordinates, duplicates, uncertainty), and thin them spatially to reduce sampling bias.
2. **Climate:** crop WorldClim 2.1 bioclimatic variables (present, 1970-2000) and CMIP6 projections (2041-2060, 2061-2080) to Turkey.
3. **Features:** select a small, ecologically meaningful variable set (correlation and VIF screening).
4. **Models:** compare logistic regression, Random Forest and XGBoost, then build an ensemble.
5. **Validation:** spatial block cross-validation (not random splits), reporting AUC, TSS and Boyce index.
6. **Projection:** multiple GCMs and SSPs, with extrapolation masking for climates outside the training range.
7. **Refugia:** areas suitable across scenarios, overlaid with existing protected areas.

## Data sources

| Data | Source | Notes |
|---|---|---|
| Species occurrences | [GBIF](https://www.gbif.org) | Each download is recorded with its DOI |
| Climate (present and future) | [WorldClim 2.1](https://worldclim.org) | 19 bioclimatic variables, CMIP6 downscaled |
| Country boundary | [geoBoundaries (`gbOpen`)](https://www.geoboundaries.org/) | `TUR-ADM0-4540299` (CC BY-SA 2.0 / OSM); see `docs/data_sources.md` |
| Protected areas | [WDPA (Protected Planet)](https://www.protectedplanet.net/) | Non-commercial, no redistribution; raw files excluded (Issue #21) |

Licenses and citations are listed in [`docs/data_sources.md`](docs/data_sources.md).

## Methodological notes

- **Sampling bias:** citizen-science records cluster near roads and cities. Refugia applies spatial thinning and target-group background points.
- **Validation:** random splits inflate scores because nearby points are similar. Refugia uses spatial blocks.
- **Uncertainty:** results are reported across several GCMs and SSPs, not from a single model run.
- **Extrapolation:** areas where future climate falls outside the training range are flagged.

Details: [`docs/methodology.md`](docs/methodology.md) · Limitations: [`docs/limitations.md`](docs/limitations.md)

## Results

`TBD`. This section will include:

- Present-day habitat suitability map
- Future suitability maps by scenario
- Area gained, lost and stable (km²) with uncertainty ranges
- Refugia and conservation priority map

## Project structure

```
refugia/
├── configs/      # config.yaml, species.yaml
├── data/         # raw / interim / processed (not tracked)
├── src/refugia/  # config, gbif, cleaning, climate, features,
│                 # background, models, validation, projection,
│                 # priority, viz
├── scripts/      # 01_fetch_gbif.py ... 08_make_report.py
├── notebooks/    # species selection, EDA, diagnostics, maps
├── tests/
├── outputs/      # maps, tables, models (not tracked)
├── app/          # Streamlit map (optional)
└── docs/         # methodology, data sources, limitations, issues
```

## Getting started

```bash
git clone https://github.com/AsliSenaMercimek/Refugia.git
cd Refugia

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e .

cp .env.example .env             # add your GBIF credentials
```

Set the target species and scenarios in `configs/config.yaml`, then run:

```bash
make data       # download and prepare occurrences and climate rasters
make train      # train and validate models
make project    # project future suitability and compute refugia
make test       # run tests
```

Or step by step: `python scripts/01_fetch_gbif.py` through `08_make_report.py`.

## Roadmap

Development is tracked with GitHub issues in six milestones (`M0`–`M5`):

- **M0:** Setup
- **M1:** Species selection and data
- **M2:** Cleaning and exploration
- **M3:** Modeling
- **M4:** Future projection
- **M5:** Outputs and publication

Full list: [`docs/ISSUES.md`](docs/ISSUES.md)

## Limitations

SDMs describe climatic suitability, not guaranteed presence. They do not capture dispersal limits, biotic interactions, land use change or adaptation. See [`docs/limitations.md`](docs/limitations.md).

## Citation

If you use this work, please cite the data sources listed in `docs/data_sources.md` and this repository.

```
Aslı Sena Mercimek (2026). Refugia: climate refugia mapping for Turkey's endemic species.
https://github.com/AsliSenaMercimek/Refugia
```

## License

MIT. See [`LICENSE`](LICENSE).
