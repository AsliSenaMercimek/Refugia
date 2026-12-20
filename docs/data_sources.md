# Data Sources, Licenses, and Citations

All external datasets used in **Refugia** are stored locally under `data/raw/` (excluded from version control). Every download must record its source, download date, and persistent identifier/DOI.

| Dataset | Source | Status | License / Restrictions | Notes |
|---|---|---|---|---|
| Species occurrences | [GBIF](https://www.gbif.org/) (via `pygbif`) | Script ready (Issue #5 WIP) | Dataset-specific (CC0 / CC-BY / CC-BY-NC) | Every download DOI is saved under `data/raw/gbif/<species>/metadata.json` |
| Present & CMIP6 climate | [WorldClim 2.1](https://www.worldclim.org/) | Planned (Issue #7) | CC BY-SA 4.0 (academic / non-commercial) | 19 bioclimatic variables; 1970–2000 baseline + 20-year CMIP6 periods. Verify GCM × SSP availability before download. |
| Turkey administrative boundary | [geoBoundaries (`gbOpen` `TUR-ADM0-4540299`)](https://www.geoboundaries.org/) | Downloaded (2026-12-20, Issue #6) | CC BY-SA 2.0 (underlying source: OpenStreetMap) | Saved locally as `data/raw/boundaries/turkey_boundary.gpkg` (`EPSG:4326`, 780,095.8 km²) |
| Protected areas | [WDPA (Protected Planet)](https://www.protectedplanet.net/) | Not required until Issue #21 | **Non-commercial use only; redistribution prohibited.** | **Raw WDPA files must NEVER be committed to this repository.** Mandatory attribution required. |

## Turkey Boundary Source & License Review (Issue #6)

| Candidate | Resolution / Detail | License | Decision |
|---|---|---|---|
| **geoBoundaries (`gbOpen` TUR ADM0)** | High coastal & border precision (`TUR-ADM0-4540299`, simplified GeoJSON → GeoPackage, 780,095.8 km²) | CC BY-SA 2.0 (OpenStreetMap) — open, attribution + share-alike | **Selected** |
| Natural Earth (`10m` Admin 0) | 1:10,000,000 (generalized coastlines/islands) | Public Domain (no restrictions) | Backup option |
| GADM (`v4.1`) | High administrative detail | Academic / non-commercial only; redistribution prohibited | Rejected due to licensing restrictions |

## Citation Formats

### GBIF
> GBIF.org (`<download date>`) GBIF Occurrence Download `https://doi.org/<TBD>`

*(Exact DOI will be recorded here once downloaded in Issue #5.)*

### WorldClim 2.1
> Fick, S.E. and R.J. Hijmans (2017). WorldClim 2: new 1km spatial resolution climate surfaces for global land areas. *International Journal of Climatology* 37(12): 4302–4315.

### Turkey Administrative Boundary (geoBoundaries)
> Runfola, D., Anderson, A., Baier, H., Crittenden, M., Dowker, E., Fuhrig, S., Goodman, S., Grimsley, G., Layko, R., Melville, G., Oberman, M., O'Sullivan, J., Reyes, S., Rogers, C., & Walters, T. (2020). geoBoundaries: A global database of political administrative boundaries. *PLoS ONE* 15(4): e0231866. https://doi.org/10.1371/journal.pone.0231866 (Boundary ID: `TUR-ADM0-4540299`, downloaded 2026-12-20; underlying source: OpenStreetMap contributors, CC BY-SA 2.0).

### World Database on Protected Areas (WDPA)
> UNEP-WCMC and IUCN (`<year>`), Protected Planet: The World Database on Protected Areas (WDPA) [Online], `<month year>`, Cambridge, UK: UNEP-WCMC and IUCN. Available at: www.protectedplanet.net.
