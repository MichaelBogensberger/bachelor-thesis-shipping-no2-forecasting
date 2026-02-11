# bachelor-thesis-shipping-no2-forecasting

Code + notebooks for a bachelor thesis prototype that **analyses and forecasts satellite NO₂ along major shipping routes**.

This repository contains the full prototype implementation for a bachelor thesis in the degree programme **Medical and Bioinformatics** at the **University of Applied Sciences Upper Austria - Campus Hagenberg**. It builds a complete end-to-end pipeline that prepares the datasets (NO₂, AIS, meteorology), aggregates them to route-level monthly time series, and produces forecasts for selected shipping routes. The thesis is motivated by the health relevance of air pollution and the role of international shipping as a source of NO₂ emissions.

The core idea is to align **Sentinel-5P NO₂**, **AIS ship traffic** (Global Fishing Watch), and **basic meteorology (ERA5)** on one shared **open-sea H3 grid**. All data is stored in **DuckDB**, aggregated to **route-level monthly time series** (corridor / ring / **NO₂ excess = corridor − ring**), and then forecast.

> The bachelor thesis PDF is available in `docs/` (see `docs/bachelor_thesis.pdf`).

---

## Methodology overview

![Methodology overview](docs/figures/overview_workflow.jpg)

This figure summarises the end-to-end workflow:

1. Build the open-sea H3 grid
2. Aggregate monthly NO₂ / AIS / meteo per cell into DuckDB
3. Create shipping routes with corridor + ring cells and derive route-level monthly series
4. Run forecasts (AIS → NO₂) plus an optional NHITS benchmark on cell level

---

## System design

### Architecture (DuckDB is the integration point)

![System architecture](docs/figures/system_architecture.png)

### Notebook workflow

![Workflow](docs/figures/workflow.png)

### DuckDB schema overview

![DuckDB schema](docs/figures/db_schema.png)

### Forecasting design (two-step ARIMA + NHITS benchmark)

![Forecasting workflow](docs/figures/forecasting_workflow.png)

---

## Notebooks and scripts

IDs match the thesis workflow and Appendix.

| ID   | File                       | Purpose |
|-----:|----------------------------|---------|
| NB1  | `01_create_DB.ipynb`        | Create DuckDB schema and views |
| NB2  | `02_make_cells.ipynb`       | Build open-sea H3 grid (cells) |
| NB3  | `03_no2_data.ipynb`         | Download + aggregate monthly NO₂ on H3 grid (Earth Engine) |
| NB4  | `04_meteo.ipynb`            | Download + aggregate monthly meteorology on H3 grid (Earth Engine) |
| NB5  | `05_ais_data.ipynb`         | Download + aggregate monthly AIS on H3 grid (GFW 4Wings API) |
| NB6  | `06_static_data.ipynb`      | Optional static features (distance to coast, only for NHITS) |
| NB7  | `07_make_route.ipynb`       | Create routes and link corridor/ring cells to the grid |
| NB8  | `08_AIS_cv.ipynb`           | AIS cross-validation (route level) |
| NB9  | `09_AIS_forecast.ipynb`     | Final AIS forecasts (stored in DuckDB) |
| NB10 | `10_NO2_cv.ipynb`           | NO₂ cross-validation (route level) |
| NB11 | `11_NO2_forecast.ipynb`     | Final NO₂ forecasts (optionally using stored AIS forecasts) |
| NB12 | `12_NO2_NHITS_cv.ipynb`     | NHITS benchmark (cell level) |
| PY13 | `13_NO2_NHITS_papermill.py` | Run NB12 repeatedly via Papermill (batch automation) |
| NB14 | `14_report_final.ipynb`     | Visualisation / reporting for one selected route |
| NB15 | `15_load_DB.ipynb`          | Bulk import from Parquet into DuckDB (optional) |

---

## Quickstart (Windows)

### 1) Create a virtual environment

```powershell
python -m venv .venv
```

### 2) Activate it

```powershell
# PowerShell:
.\.venv\Scripts\activate
```

### 3) Install dependencies

```powershell
pip install -r requirements.txt
```

**Notes**

- In VS Code, select `.venv` as the Python interpreter.
- For notebooks, select the `.venv` kernel.

---

## Required access / accounts

Some notebooks download data and require accounts / tokens:

- **Google Earth Engine** (Sentinel-5P NO₂ + ERA5): an Earth Engine account + local authentication
- **Global Fishing Watch (4Wings) API** for AIS: API credentials for `gfwapiclient`

Keep secrets **outside** the repo (recommended: environment variables or a local `.env` file).

---

## Typical execution order

1. **DB + H3 grid**: NB1 → NB2
2. **Monthly datasets on the grid**: NB3 (NO₂) → NB4 (meteo) → NB5 (AIS)
3. **Routes + optional static features**: NB7 (optionally NB6)
4. **Route-level forecasts (ARIMA)**:
   - Cross-validation: NB8 (AIS), NB10 (NO₂)
   - Final runs: NB9 (AIS) → NB11 (NO₂)
   - Visualisation: NB14
5. **NHITS benchmark (optional)**: NB12 (single run) or PY13 (batch runs)

---

## Outputs

- **DuckDB database** as the central storage layer:
  - cell-level monthly tables (NO₂ / AIS / meteo)
  - route-level corridor / ring / excess views
  - stored forecast runs and monthly predictions (AIS + NO₂)
- Optional exports: Parquet files (mainly for testing / debugging / bulk reload via NB15)
