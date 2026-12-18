# Methodology

This document outlines the planned modeling pipeline for **Refugia**. Methodological choices will be refined and justified with empirical diagnostics as each milestone is completed.

## 1. Species Selection & Occurrence Acquisition
Candidate Turkish endemic species (3–5 species) will be screened on GBIF record volume, spatial coverage, and temporal span, targeting ~100+ clean records. Raw occurrences will be downloaded via `pygbif` with source, date, and citable DOI metadata stored alongside the data.

## 2. Occurrence Cleaning & Spatial Thinning
Records with missing or invalid coordinates, exact duplicates, excessive coordinate uncertainty, or pre-baseline dates will be removed, with per-step attrition logged. Spatial thinning will be applied to mitigate geographic clustering near roads and population centers.

## 3. Climate Predictors & Feature Selection
WorldClim 2.1 baseline (1970–2000) and CMIP6 future bioclimatic variables (2041–2060, 2061–2080) will be clipped to Turkey's boundary on a uniform CRS and resolution. Pairwise correlation and Variance Inflation Factor (VIF) screening will narrow the 19 variables to an ecologically interpretable subset of 5–8 predictors (final rationale to be documented in Issue #11).

## 4. Background Sampling
Both uniform random and target-group background sampling strategies will be implemented so that sampling-bias correction can be compared directly.

## 5. Modeling & Spatial Block Cross-Validation
Logistic Regression, Random Forest, and XGBoost will be evaluated using **spatial block cross-validation** (no random train/test splits) with ROC-AUC, True Skill Statistic (TSS), and Boyce index. Hyperparameter tuning and ensemble aggregation will be tested against individual base models.

## 6. Future Projection, Extrapolation & Climate Refugia
Trained models will be projected across multiple GCMs and SSPs (checking WorldClim CMIP6 availability beforehand), with extrapolation regions outside the training climatic envelope explicitly masked/hatched. Binary suitability thresholds will quantify gained, lost, and stable area (km²) with uncertainty ranges, and stable **climate refugia** will be overlaid with protected areas to highlight conservation priorities.
