# Predictive check, complexity dividend and information value (Missions 7–9, "light")

Reproduce: `scripts/m07_prediction.py`, which writes `artifacts/m07_experiments.csv`,
`artifacts/m07_results.json` and `models/lays_model.joblib`.

## Experiment design

| Item | Choice |
|---|---|
| Objective | Brief §9.4: can LAYS be predicted from enrolment and spending better than a simple baseline? |
| Target | Latest real LAYS (carry-forwards use 2018) |
| Unit | Country (one row each), so K-fold = leave-countries-out |
| Sample | **n = 88**: complete cases on the richest feature set, the same sample for every set so comparisons are not confounded by sample size. Skewed toward data-rich countries |
| Excluded features | EYS and anything derived from LAYS. LAYS = EYS × HLO/625, so EYS is a near-identity leak |
| Validation | 10-fold CV × 20 repeats; scaling inside the pipeline |
| Metric | MAE in years (primary), R² |
| Pre-registered rule | "Clearly better" = MAE lower by **>0.1 years** AND better in **>80%** of repeats |

## Results

| Feature set | Mean | OLS | Ridge | Random forest | Gradient boosting |
|---|---|---|---|---|---|
| FS0 none | **2.26** | | | | |
| FS1 income (log GDP pc) | | 0.93 | 0.93 | 0.92 | 0.98 |
| FS2 + enrolment (pri, sec, tertiary) | | **0.66** | 0.65 | 0.75 | 0.75 |
| FS3 + spending per student | | 0.63 | 0.62 | 0.73 | 0.73 |
| FS4 + adult no-education share, parity | | 0.68 | 0.65 | 0.73 | 0.70 |
| Enrolment only (no income) | | 0.82 | 0.82 | 0.77 | 0.84 |

CV MAE in years; R² for FS2-OLS = 0.89.

## Information value frontier

| Step | MAE gain | Clearly better? |
|---|---|---|
| + income over the mean | 1.33 years | **Yes** |
| + enrolment over income | 0.27 years | **Yes** |
| + spending over enrolment | 0.03 years | No: consistent with Mission 6 H6 (spending inseparable from income) |
| + adult education and parity | −0.04 years (worse) | No: added variables overfit |

**Caveat:** part of enrolment's value is mechanical, because enrolment rates feed EYS, and EYS is a factor
of LAYS. This shows predictive information, not causal importance.

## Complexity dividend

Tree ensembles **never** beat linear regression on the same information. They are 0.04–0.09 years worse
on every set, and they win 0% of repeat-level comparisons against FS2-OLS. Plausible reasons:
- n = 88 is small.
- The relationships are close to linear in log income.
- Trees cannot extrapolate.

**Simplest adequate model: OLS on log GDP + primary, secondary and tertiary enrolment** (MAE 0.66; 80%
prediction interval ±0.94 years). Standardised coefficients: log GDP 0.97, secondary 0.82, tertiary 0.54,
primary 0.39.

## Model failure observatory

Countries whose learning is furthest from what their income and enrolment predict (out-of-fold residual,
years):
- **Below expectation:** Kuwait −2.3, South Africa −2.2, Dominican Republic −2.0, Panama −1.9,
  Egypt −1.8, Uruguay −1.5, Morocco −1.5.
- **Above expectation:** Burundi +1.9, Estonia +1.6, Ukraine +1.5.

These are "in school, not learning" outliers. They are a flag for diagnosis, not a verdict.

Mean absolute error by income group: low 0.57, lower-middle 0.62, upper-middle 0.61, high 0.72. The model is
not worse for poorer countries.

## Use in the product

The saved model gives an "expected learning given income and enrolment" benchmark in the app. It is
**reported as an association benchmark only**. It is not used to rank or allocate.
