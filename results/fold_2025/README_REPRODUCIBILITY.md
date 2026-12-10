# C17-ANDEAN — reproducibility package (v1.0.0)

Notebook: C17_ANDEAN_PIPELINE_v06_2_Q1.ipynb (Google Colab, NVIDIA T4).
Data: IGP Huayao automatic weather station, hourly, 2018–2025 (see Data availability).

## How to reproduce
1. Place the original CSV in the Drive folder indicated in the GOOGLE DRIVE cell.
2. Run all cells with FOLD_TEST_YEAR = "AUTO" three times (test years 2025, 2024, 2023).
3. Run only the final SÍNTESIS cell to obtain the pooled cross-fold results.

## Files in this run (test year 2025)
- run_config.json: every switch and hyperparameter grid used in this run.
- requirements_freeze.txt: exact package versions.
- temporal_split_purged.csv, temporal_integrity_audit.json: purged splits (336 h + 168 h embargo).
- tft_implementation_audit_*.json, tft_audit_summary.json: TFT audits with explicit PASS/WARNING/FAIL status.
- tft_short_lead_consolidated.csv, tft_short_lead_tests.csv: TFT trained at 336 h and at 24 h, leads 1/3/6/12/24 h,
  per seed and seed ensemble, with paired block-bootstrap CIs and Diebold–Mariano (HAC) tests.
- CITATION.cff: citation metadata (cite the Zenodo version DOI of release v1.0.0).
