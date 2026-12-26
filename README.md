# C17-ANDEAN — v2.0.0

C17-ANDEAN v2.0.0: code and results for Extended-Range (14-Day) Forecasting of Air-Temperature Anomalies from a Single Central Peruvian Andes Station: Machine Learning and Deep Learning Benchmarked Against Climatology.

**Authors:** Moisés Evangelista Gamarra, Xavier Antonio Laos Laura, Daniel Antony Chura Revilla — Program of Software Engineering with Artificial Intelligence, Servicio Nacional de Adiestramiento en Trabajo Industrial (SENATI), Independencia, Peru.
**Contact:** mevangelistag@senati.pe
**Version:** v2.0.0 (pipeline Vs02), the analysis of the revised manuscript submitted to *Frontiers in Climate* (manuscript 2092784). The analysis of the originally submitted manuscript is archived as v1.0.0 (https://doi.org/10.5281/zenodo.25068206).
**DOI:** cite the Zenodo DOI of v2.0.0 shown on the Zenodo record of this release.
**License:** MIT (code). Data: see below.

## Data
- **Station observations.** Hourly records of the IGP automatic weather station LAMAR – Junín (Huayao; 12.0401°S, 75.32049°W; 3,329 m a.s.l.), Peruvian National Open Data Platform, ODC-BY licence: https://www.datosabiertos.gob.pe/dataset/estaci%C3%B3n-meteorol%C3%B3gica-autom%C3%A1tica-para-variables-atmosf%C3%A9ricas-de-lamar-jun%C3%ADn-per%C3%BA-instituto
  The file used, `IGP_EstacionEMA_data_2018_2025.csv` (cut-off date 26 May 2026; 70,128 rows), is not redistributed; its SHA-256 checksum, computed by the authors on their downloaded copy, is in `DATA_CHECKSUMS.txt`. Place it in `MyDrive/C-17-ANDEAN/` before running the notebook. Timestamps are local time (UTC−5).
- **Processed series.** `data/huayao_hourly_processed_2018_2025.csv.gz`: hourly observations with missing-value flags, derived from the IGP data (ODC-BY, attribution: Instituto Geofísico del Perú).
- **ECMWF extended-range forecasts.** Forecasts and reforecasts from the ECMWF Data Store (S2S, https://ecds.ecmwf.int/datasets/s2s), nearest grid point 12.0°S, 75.0°W; the 77 start dates are listed in Supplementary Tables S19–S21 (`manuscript/Supplementary_Tables_S1-S27.xlsx`).

## Repository contents
| Path | Content |
|---|---|
| `notebook/C17_ANDEAN_PIPELINE_v2.0.0.ipynb` | Complete Colab pipeline (three folds, synthesis, revision analyses, release) |
| `notebook/executed_runs/C17_ANDEAN_2023_vs02_executed.ipynb` | Executed record (with outputs) of the 2023-fold run used in the paper (run `C17_ANDEAN_VS02_F2023_20261225_130314_173635_vs02`); same code as the v2.0.0 pipeline with `FOLD_TEST_YEAR = 2023` |
| `requirements.txt` | Exact package versions (`pip freeze`) |
| `configs/run_config_F<year>.json` | Every switch, seed, grid and threshold of each fold |
| `results/fold_<year>/` | Per-fold results: splits and leakage audits, metrics with block-bootstrap intervals, Diebold–Mariano tests, frost verification, daily targets, permutation importance/SHAP, TFT audits, SHA-256 inventory |
| `results/crossfold/` | Pooled results over the three test years and revision analyses |
| `figures/fold_<year>/` | Diagnostic figures of each fold |
| `manuscript/` | Figures 1–9 and Supplementary Tables S1–S27 of the revised manuscript |
| `data/` | Processed hourly series with missing-value flags |
| `DATA_CHECKSUMS.txt` | SHA-256 of the IGP source file |
| `SHA256SUMS.txt` | SHA-256 of every file in this release |
| `CHANGELOG.md` | Changes from v1.0.0 |

## Rolling-origin design
Lead 336 h; purge 336 h; embargo 168 h; four seeds (42, 123, 2025, 3407). Selection on TRAIN and VALID, then every model, the climatology and all transformations are refitted on TRAIN+VALID before the test year.

| Test year | TRAIN | VALID | TEST | Run ID |
|---|---|---|---|---|
| 2023 | 2018–2021 | 2022 | 2023 | `C17_ANDEAN_VS02_F2023_20261225_130314_173635_vs02` |
| 2024 | 2018–2022 | 2023 | 2024 | `C17_ANDEAN_VS02_F2024_20261224_160008_706215` |
| 2025 | 2018–2023 | 2024 | 2025 | `C17_ANDEAN_VS02_F2025_20261224_132109_061249` |

## How to reproduce
1. Open the notebook in Google Colab (GPU, NVIDIA T4) and mount Google Drive.
2. Keep `FOLD_TEST_YEAR = "AUTO"` and select **Run all**; repeat until the three folds are complete (interrupted runs resume automatically).
3. Cells 28 and 29 build the pooled results and the revision analyses.
4. Compare your files with `SHA256SUMS.txt` and `results/fold_<year>/final_sha256_inventory.csv`. One CUDA operation used by the TFT is not deterministic, so TFT forecasts can differ slightly between reruns; all predictions are released so that every statistic can be recomputed exactly.

## Citation
See `CITATION.cff` and cite the Zenodo DOI of the version you used.
