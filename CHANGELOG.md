# Changelog

## v2.0.0 (pipeline Vs02) — revision for Frontiers in Climate 2092784
- References: climatology refitted on TRAIN+VALID (main reference), TRAIN-only climatology, harmonic climatology with and without trend, damped anomaly persistence and damped 7-, 30- and 90-day mean anomalies.
- Refit of every model, the climatology and all transformations on TRAIN+VALID before each test year.
- New TFT-direct (24-h decoder for leads 313–336 h); the 1–24 h TFT experiment moved to the supplement.
- Daily targets (day-14 mean, minimum, maximum) and the week-2 mean.
- Frost verification with calibrated thresholds and quantile rules, a direct day-14 minimum model, probit tails and thresholds of 0, 2 and 3 °C.
- Comparison with raw and bias-corrected ECMWF extended-range forecasts on 77 start dates.
- Wider hyperparameter search (15 ridge penalties; 25 TPE trials per boosting model on two inner validation years; 8 LSTM configurations); ablations in five model families and every fold.
- Inference with 336-, 720- and 1,440-h blocks, leave-one-year-out summaries and the Murphy decomposition.
- ONI lag m−3 (season ending m−2); MJO from the PSL ROMI index when the RMM file does not cover the test period; integer day of year and month removed.
- Fix: own TFT checkpoints reloaded with `weights_only=False` when a run resumes after a disconnection.
- Release adds the processed hourly series with missing-value flags, the manuscript figures and supplementary tables, and the SHA-256 of the IGP source file.

## v1.0.0 — originally submitted manuscript
- Archived at https://doi.org/10.5281/zenodo.25068206 (Git tag v1.0.0).
