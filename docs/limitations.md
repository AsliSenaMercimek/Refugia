# Limitations

Species distribution models (SDMs) are useful for conservation prioritization, but their outputs must be interpreted with the following limitations in mind:

## General SDM Limitations
- **Climatic suitability is not guaranteed presence:** SDMs estimate the correlative climatic niche of a species, not realized occupancy or population viability.
- **Dispersal limitations are not modeled:** Newly suitable future habitats may be unreachable due to geographic barriers, fragmented landscapes, or slow dispersal rates.
- **Biotic interactions are excluded:** Competition, mutualisms (e.g., pollinators, mycorrhizae), predation, and pathogens are not captured by bioclimatic predictors.
- **Land-use change is not included:** Urbanization, agriculture, dam construction, and deforestation can eliminate climatically suitable refugia.
- **Evolutionary adaptation and plasticity are ignored:** Models assume niche conservatism over the projection horizon.
- **GCM and scenario uncertainty:** Different Global Climate Models (GCMs) and Shared Socioeconomic Pathways (SSPs) produce divergent regional climate projections, and novel future climate combinations require extrapolation beyond training conditions.

## Data-Specific Limitations for *Salvia absconditiflora* (GBIF Screening, 2026-12-18)
- **Temporal mismatch with WorldClim 2.1 baseline (1970–2000):** Out of 233 clean wild Turkey occurrences, only **3 records (1.3%)** fall within the 1970–2000 WorldClim baseline period, while **5 (2.1%)** are from 2001–2010, **35 (15.0%)** from 2011–2020, **189 (81.1%)** from 2021+, and **1 (0.4%)** has a missing year. Matching recent observations (mostly post-2020) against 1970–2000 climatology introduces a warm-shift baseline bias that must be acknowledged when interpreting present suitability and future shifts.
- **Citizen-science dominance & sampling bias:** **79.4%** of clean Turkey records come from *iNaturalist Research-grade Observations* and **12.4%** from *Pl@ntNet automatically identified occurrences* (**91.8% combined**). Opportunistic citizen-science data clusters near roads, cities, and accessible steppe slopes; spatial thinning (Issue #9) and target-group background sampling (Issue #12) mitigate but cannot fully eliminate this bias.
- **Small effective sample size after gridding & coordinate uncertainty:** After removing spatial duplicates at raster resolution, the 233 clean Turkey records reduce to **98 unique WorldClim 2.5 arc-min cells** (**138 unique cells** at 30 arc-sec; **95** at 0.05°). In addition, **54 records (23.2%)** lack `coordinateUncertaintyInMeters`, and **22 records (9.4%)** have uncertainty > 1 km (90th percentile = 1,500 m; median = 8 m among 179 records with values), further constraining the effective sample size for 5-fold spatial block cross-validation.
