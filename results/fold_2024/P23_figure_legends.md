**Figure 1.** Methodological workflow of C17-ANDEAN: data audit, causal feature engineering, climatology fitted on the training years (validation) and refitted on training+validation years (test), purged temporal evaluation, equal-budget hyperparameter selection on the validation year, and multi-seed (4 seeds) point and probabilistic forecasting.

**Figure 2.** Purged temporal design: forecast origins and their +336 h targets are both contained in training (2018–2022), validation (2023) or independent test (2024) periods.

**Figure 3.** Observed and predicted temperature anomalies at a 336 h lead time in the 2024 test period. Hourly forecasts are averaged across four seeds and shown as daily means for legibility.

**Figure 4.** Mean-squared-error skill score (MSESS) relative to the TRAIN climatology on the 2024 test set for seed-ensemble forecasts (four seeds). Error bars: 95% circular block-bootstrap intervals with 336 h blocks and 2000 resamples. Positive values indicate improvement over climatology.

**Figure 5.** Distribution of test residuals at +336 h of the seed-ensemble forecasts (mean of four seeds for each learned model; persistence is deterministic).

**Figure 6.** Observed versus predicted temperature anomalies on the test set (hexagonal binning; dashed line = identity). Predictions are averaged across four seeds; r is the Pearson correlation.

**Figure 7.** Monthly mean absolute anomaly error on the 2024 test period by model (seed-ensemble forecasts, mean of four seeds).

**Supplementary Figure S1.** RMSE of the TFT seed-ensemble median forecast as a function of lead time (1–336 h) on the test set, compared with temperature persistence, damped anomaly persistence (β_h fitted on the training+validation years) and climatology; shaded band = ±1 SD of the individual-seed RMSE.

**Supplementary Figure S2.** MSE skill score relative to climatology versus lead time on the test set; the lead time at which skill reaches zero defines the practical predictability horizon.

**Supplementary Figure S3.** Reliability diagram of seed-ensemble quantile forecasts on the test set; points on the diagonal indicate calibrated quantiles.

**Supplementary Figure S4.** TFT seed-ensemble median and central 50/80/90% prediction intervals at +336 h on the test set (daily means of hourly quantiles).

**Supplementary Figure S5.** Learning curves of the neural models: LSTM train/validation MSE and TFT validation quantile loss.

**Supplementary Figure S6.** Validation RMSE of every hyperparameter configuration per model family; the selected configuration (red circle) minimizes validation RMSE. The test set was not used.

**Supplementary Figure S7.** Out-of-sample permutation importance on the 2024 test year (increase in RMSE when a predictor or a physically defined group of predictors is permuted; 5 repeats; Ridge and the boosting models fitted with seed 42). Day of month and day of week are excluded from the predictor set.

**Supplementary Figure S8.** TFT interpretability on the test set: variable-selection weights of encoder and decoder inputs (mean ± SD across seeds) and average attention over encoder lags.

**Supplementary Figure S9.** Left: change in test RMSE when removing dew-point depression, climate indices, or the anomaly decomposition (raw-temperature target), relative to the full LightGBM (seed ensemble; 95% paired block-bootstrap CI). Right: difference between the reduced-cost and full training protocols of the TFT on the validation year.

**Supplementary Figure S10.** ROC curves for frost days (observed daily Tmin ≤ 0 °C) forecast 336 h ahead on the 2024 test year. Left: seed-ensemble point forecasts ranked by the predicted daily minimum. Right: daily frost probabilities from the quantile forecasts and the TRAIN monthly frost frequency (reference).