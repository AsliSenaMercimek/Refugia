# AGENTS.md — Refugia Project Context & Principles

## Project Overview
**Refugia** (*Kalan Yurt: Endemik türler için iklim değişimi altında kararlı yaşam alanı haritası — Türkiye*) builds species distribution models (SDMs) for Turkey's endemic species using GBIF occurrence records (`pygbif`) and WorldClim 2.1 / CMIP6 climate projections to identify climate refugia and conservation priorities.

## Scientific & Methodological Principles
1. **Spatial block cross-validation only:** Never use random train/test splits for spatial data; always use spatial block cross-validation to prevent spatial autocorrelation from inflating evaluation metrics.
2. **Sampling bias mitigation:** Apply spatial thinning and target-group background sampling to mitigate opportunistic citizen-science sampling bias.
3. **Config-driven parameters:** All parameters (species, spatial resolution, climate periods, SSPs, GCMs, CV folds, random seed) must come from `configs/config.yaml`; never hardcode them in code.
4. **Provenance & DOI logging:** Every data download must record its source, download date, and (for GBIF) DOI metadata.
5. **Collaborative species selection:** Target species selection is done together with the user; never pick a species unilaterally.
6. **No premature heavy runs:** Do not download large climate/occurrence files or train models during setup/scaffolding phases.
7. **WDPA licensing restriction:** Raw WDPA (Protected Planet) files must NEVER be committed to the repository; commercial use and redistribution are prohibited, and UNEP-WCMC & IUCN citation is mandatory.
8. **No fabricated numbers:** Never invent results, metrics, or statistics in `README.md` or docs; leave unknown values as `TBD`.
9. **Verify APIs:** Never guess unfamiliar library APIs (e.g., `pygbif`, `rasterio`, `geopandas`); check documentation or ask.
10. **Stay in scope:** Do not add unrequested features, extra dependencies, or unrequested folders.

## Engineering Rules
- Python `>=3.11`, `src/` layout, package name `refugia`.
- Lint with `ruff`, test with `pytest`.
- Never commit `.env`, `data/` contents, or `outputs/` contents.
- At the end of each step, concisely summarize what was done, which files were created/updated, and what comes next.
