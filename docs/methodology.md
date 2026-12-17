# Methodology

## 1. Occurrence Data & Bias Mitigation
- Records are downloaded from GBIF via asynchronous download requests so every dataset has a citable DOI.
- Cleaning removes missing/invalid coordinates, `(0, 0)` artifacts, records with high coordinate uncertainty, pre-baseline records, and exact coordinate duplicates.
- Spatial thinning reduces geographic clustering caused by opportunistic sampling near roads and urban centers.

## 2. Environmental Predictors
- Baseline climate (1970–2000) and CMIP6 future projections (2041–2060, 2061–2080) use WorldClim 2.1 bioclimatic variables (`BIO1`–`BIO19`), clipped to Turkey's boundary.
- Multicollinearity is screened using pairwise Pearson correlation (`|r| <= 0.7`) and iterative Variance Inflation Factor (`VIF <= 5.0`), combined with ecological relevance.

## 3. Background Sampling
- Pseudo-absence / background points are sampled within Turkey's study extent (preferring target-group background where available to match sampling effort).

## 4. Modeling & Spatial Validation
- Three model families are compared: regularized Logistic Regression, Random Forest, and XGBoost, followed by a weighted ensemble.
- Evaluation uses **spatial block cross-validation** rather than random splits to prevent spatial autocorrelation from inflating metrics.
- Reported metrics: ROC-AUC, True Skill Statistic (TSS), and Boyce index.

## 5. Future Projection & Climate Refugia
- Projections span multiple GCMs and SSPs (`ssp245`, `ssp585`) to capture climate model and emission uncertainty.
- Extrapolation regions (future climate outside the training environmental envelope) are explicitly flagged.
- **Climate refugia** are defined as areas predicted suitable in the present and remaining suitable across a consensus threshold of future scenarios, then overlaid with existing protected areas.
