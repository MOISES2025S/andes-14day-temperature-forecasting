# C17-ANDEAN — v1.0.0

C17-ANDEAN: leakage-controlled benchmark of machine and deep learning for 14-day hourly air-temperature anomaly forecasting (Huayao, central Peruvian Andes).

**Authors:** Moisés Evangelista Gamarra, Xavier Antonio Laos Laura, Daniel Antony Chura Revilla — Program of Software Engineering with Artificial Intelligence, Servicio Nacional de Adiestramiento en Trabajo Industrial (SENATI), Lima, Peru.
**Contact:** mevangelistag@senati.pe
**DOI (this version):** to be added after the Zenodo release (cite the version DOI)
**License:** MIT (code). The meteorological data belong to the Instituto Geofísico del Perú (IGP) and are not redistributed here.

## Data
Hourly observations of the IGP automatic weather station at Huayao (Huancayo Observatory, listed as LAMAR, Junín) from the
Peruvian Open Data Portal: https://www.datosabiertos.gob.pe/dataset/estaci%C3%B3n-meteorol%C3%B3gica-autom%C3%A1tica-para-variables-atmosf%C3%A9ricas-de-lamar-jun%C3%ADn-per%C3%BA-instituto
Download the CSV and place it in `MyDrive/C-17-ANDEAN/` (Google Drive) before running the notebook.

## Repository contents
| Path | Content |
|---|---|
| `notebook/` | Complete Colab pipeline (C17_ANDEAN_PIPELINE_v01_1.ipynb) |
| `requirements.txt` | Exact package versions of the primary run (`pip freeze`) |
| `configs/run_config_F<year>.json` | Every switch, seed, grid and threshold used in each partition |
| `results/fold_<year>/` | Splits and leakage audits, skill and probabilistic metrics with block-bootstrap CIs, Diebold–Mariano tests, frost verification, permutation importance/SHAP, TFT lead-time and implementation audits, SHA-256 inventory |
| `results/crossfold/` | Pooled rolling-origin results over the three test years |
| `figures/fold_<year>/` | Figures of each partition (600 dpi PNG) |
| `SHA256SUMS.txt` | SHA-256 checksum of every file in this release |

## Rolling-origin design
Forecast lead: 336 h. Purge: 336 h; embargo: 168 h. Climatology, imputation,
scaling and damped-persistence coefficients are re-estimated on TRAIN in each partition.

| Test year | TRAIN | VALID | TEST | Run ID |
|---|---|---|---|---|
| 2023 | 2018–2021 | 2022 | 2023 | `C17_ANDEAN_V06_F2023_20261207_194247_813326` |
| 2024 | 2018–2022 | 2023 | 2024 | `C17_ANDEAN_V06_F2024_20261207_165711_771560` |
| 2025 | 2018–2023 | 2024 | 2025 | `C17_ANDEAN_V06_F2025_20261207_144609_401483` |

## How to reproduce
1. Open the notebook in Google Colab (GPU runtime, NVIDIA T4) and mount Google Drive.
2. Keep `FOLD_TEST_YEAR = "AUTO"` and select **Run all**; repeat until the three partitions are complete
   (the notebook stops and reports when all of them are finished; an interrupted run resumes automatically).
3. Run only the final **SÍNTESIS** cell to obtain the pooled results and this release package.
4. Compare your files with `SHA256SUMS.txt` and `results/fold_<year>/final_sha256_inventory.csv`.

## Citation
See `CITATION.cff`. Please cite the Zenodo DOI of the version you used.
