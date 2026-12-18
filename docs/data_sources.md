# Data Sources, Licenses, and Citations

All external datasets used in **Refugia** are stored locally under `data/raw/` (excluded from version control). Every download must record its source, download date, and persistent identifier/DOI.

| Dataset | Source | Status | License / Restrictions | Notes |
|---|---|---|---|---|
| Species occurrences | [GBIF](https://www.gbif.org/) (via `pygbif`) | Planned (Issue #5) | Dataset-specific (CC0 / CC-BY / CC-BY-NC) | Every download DOI is saved under `data/raw/gbif/` |
| Present & CMIP6 climate | [WorldClim 2.1](https://www.worldclim.org/) | Planned (Issue #7) | CC BY-SA 4.0 (academic / non-commercial) | 19 bioclimatic variables; 1970–2000 baseline + 20-year CMIP6 periods. Verify GCM × SSP availability before download. |
| Turkey administrative boundary | Candidate: Natural Earth / geoBoundaries / GADM | Source TBD (Issue #6) | License to be verified in Issue #6 | Saved locally as a single GeoPackage/GeoJSON |
| Protected areas | [WDPA (Protected Planet)](https://www.protectedplanet.net/) | Not required until Issue #21 | **Non-commercial use only; redistribution prohibited.** | **Raw WDPA files must NEVER be committed to this repository.** Mandatory attribution required. |

## Citation Formats

### GBIF
> GBIF.org (`<download date>`) GBIF Occurrence Download `https://doi.org/<TBD>`

*(Exact DOI will be recorded here once downloaded in Issue #5.)*

### WorldClim 2.1
> Fick, S.E. and R.J. Hijmans (2017). WorldClim 2: new 1km spatial resolution climate surfaces for global land areas. *International Journal of Climatology* 37(12): 4302–4315.

### Turkey Administrative Boundary
> `TBD` (to be finalized after license review in Issue #6).

### World Database on Protected Areas (WDPA)
> UNEP-WCMC and IUCN (`<year>`), Protected Planet: The World Database on Protected Areas (WDPA) [Online], `<month year>`, Cambridge, UK: UNEP-WCMC and IUCN. Available at: www.protectedplanet.net.
