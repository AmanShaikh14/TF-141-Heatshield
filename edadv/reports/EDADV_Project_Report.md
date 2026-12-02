# HeatShield — Exploratory Data Analysis & Data Visualization (EDADV) Project Report

**Project:** HeatShield — Urban Heat Exposure Analysis and Cooling Intelligence Platform  
**Institution:** MIT Vishwaprayag University (MIT-VPU), Solapur, Maharashtra, India  
**Course Track:** B.Tech Semester III Integrated Capstone Project (FSD-1 + DBMS + EDADV)  
**Team Identifier:** TF-141  
**EDADV Track Lead:** Aman Shaikh (`SCFU425013`)  
**Team Leader & Project Lead:** Bhavin Shankur (`SCFU425014`, Backend & DBMS)  
**Team Member:** Furqan Bagwan (`SCFU425004`, Frontend / FSD-1)  
**Study Geography:** Solapur Urban Agglomeration ($17.6120^\circ\text{N}$–$17.7220^\circ\text{N}$, $75.8360^\circ\text{E}$–$75.9620^\circ\text{E}$)  
**Canonical Dataset:** [`Datasets/datasets/Heat Shield Master Dataset.csv`](../../Datasets/datasets/Heat%20Shield%20Master%20Dataset.csv) (66,009,030 bytes; SHA-256 `b9e73ed10d0dc7c824063e7f1b868a95b11a435758f2ed940d63aa30f45e1b83`)  
**Report Date:** December 2, 2026  

---

> [!IMPORTANT]
> **Mandatory Academic Simulation Disclosure:**  
> All **150,000 observation records** analyzed in the HeatShield EDADV pipeline represent **synthetic academic simulation data** (`data_source_type = "Synthetic simulation"`, `is_synthetic = True`) covering the Solapur bounding box from 2021 to 2025 across 100 monitoring sites. Repository documentation references WRF-Chem, ERA5-Land, and IMD baselines, but generator source code and calibration inputs were not available for independent verification. Consequently, these records are **not** live physical weather station readings, clinical hospital heat-stroke admissions, or certified municipal health alerts. All statistical tests, correlations, and regression estimates describe mathematical structure encoded in the simulation and must not be interpreted as real-world causal proof or empirical Solapur climatology.

---

## 1. Executive Summary

The **Exploratory Data Analysis and Data Visualization (EDADV)** component of **Project HeatShield** establishes the empirical foundation, data quality invariants, statistical models, visual portfolio, and reproducibility pipeline for the entire three-pillar capstone platform. Rather than merely producing isolated charts, the EDADV track implements a five-stage analytical workflow spanning pre-flight integrity auditing, Phase 1 curriculum exploration, Phase 2 descriptive and spatial-temporal EDA, Phase 3 automated 14-point validation and byte-for-byte reproducibility testing, Phase 4 inferential hypothesis testing and multivariate econometric modeling, and a validated JSON bridge to the React web application.

### Key Verified Outcomes
- **100% Data Completeness & Structural Integrity:** Audited **150,000 records × 57 attributes** (8,550,000 total data cells) with **0 missing values**, **0 duplicate `record_id` values**, **0 duplicate `(location_id, observation_date)` pairs**, **0 coordinate violations**, and **0 thermodynamic hierarchy violations** ($T_{\min} \le T_{\text{air}} \le T_{\max}$).
- **Thermal & Microclimate Profiles:** Across all 150,000 synthetic records, mean ambient air temperature is **$34.28 \pm 5.62^\circ\text{C}$** (range $19.35$–$46.81^\circ\text{C}$), mean land surface temperature (LST) is **$35.89 \pm 6.96^\circ\text{C}$** (range $17.06$–$55.35^\circ\text{C}$), mean relative humidity is **$48.55 \pm 21.32\%$**, and mean encoded UHI intensity is **$3.27 \pm 2.66^\circ\text{C}$**.
- **Morphological Zone Disparities:** Across 100 monitoring sites in 9 urban zones, **Industrial** ($38.47^\circ\text{C}$ mean LST), **Road** ($38.22^\circ\text{C}$), and **Commercial** ($37.74^\circ\text{C}$) zones exhibit the highest thermal stress, whereas **Park** ($30.93^\circ\text{C}$) and **Waterbody** ($29.48^\circ\text{C}$) zones are substantially cooler—an **$8.98^\circ\text{C}$** mean LST gap between Industrial and Waterbody sites. One-Way ANOVA ($F = 2895.32, p < 0.001, \eta^2 = 0.1338$), Welch's ANOVA ($F_{\text{Welch}} = 3628.58, p < 0.001$), and Kruskal-Wallis ($H = 18866.46, p < 0.001$) confirm statistically significant zone differences.
- **Biophysical Associations & Multivariate Regression:** At the row level ($N = 150,000$), LST correlates strongly with air temperature ($r = +0.936$), positively with built-up index NDBI ($r = +0.369$), and negatively with vegetation index NDVI ($r = -0.307$). Aggregated across the 100 independent station means ($N = 100$), these structural associations strengthen markedly ($r = +0.950$ for NDBI vs. LST; $r = -0.722$ for NDVI vs. LST). A 7-predictor OLS regression model accounts for **$96.18\%$** of LST variance ($R^2 = 0.9618, \text{RMSE} = 1.360^\circ\text{C}$, all $\text{VIF} \le 3.80$), and a station-level sensitivity OLS ($N = 100$) achieves **$R^2 = 0.9830$**.
- **Reproducibility & Validation:** All 14 automated assertions in [`validate_phase3.py`](../validate_phase3.py) pass with exit code `0`, and [`export_web_summary.py`](../export_web_summary.py) bridges the verified analytical summaries into [`src/data/edadvSummary.json`](../../src/data/edadvSummary.json) for the live frontend dashboard.

---

## 2. Objectives & Research Questions

The EDADV track was designed to answer three core research questions and satisfy four engineering objectives:

1. **RQ1 — Urban Morphological Disparity:** How do Land Surface Temperature ($LST$) and Ambient Air Temperature ($T_{\text{air}}$) vary across the 9 standardized urban zone typologies (*Residential, Commercial, Industrial, Road, Park, Educational, Transport, Waterbody, Open Land*)?
2. **RQ2 — Biophysical Surface Drivers:** What is the direction and magnitude of empirical association between vegetative cover (NDVI, tree canopy, shade availability), built-up intensity (NDBI, impervious surface), and localized thermal stress?
3. **RQ3 — Multivariate Explanatory Power:** To what extent do meteorological and spectral predictors ($T_{\text{air}}$, relative humidity, solar radiation, wind speed, NDVI, NDBI, surface albedo) jointly explain variance in LST, and do those relationships remain stable when aggregated to independent monitoring stations ($N = 100$)?

### Engineering & Academic Objectives
- Maintain **immutability** of the raw canonical CSV (`b9e73ed1...`) while producing cleaned and feature-engineered derivatives separately.
- Enforce **honest temporal and spatial boundaries** (preserving 326 unrecorded calendar dates, avoiding unsupported 24-hour diurnal curves, and displaying point-only station maps without unsampled surface interpolation).
- Provide a **100% reproducible** codebase (`audit_dataset.py`, `run_phase2_eda.py`, `validate_phase3.py`, `statistical_inference.py`, `heatshield_eda.ipynb`, and `EDADV.py`).

---

## 3. Dataset Description, Schema & Pre-Flight Quality Audit

### 3.1 Canonical Source & File Equivalence
The primary data source is the 57-column flat master CSV (`Heat Shield Master Dataset.csv` in [`Datasets/datasets/`](../../Datasets/datasets/Heat%20Shield%20Master%20Dataset.csv), identically hashed to `Heat Shield Master Dataset(2).csv` used during pipeline execution):
- **File Size:** `66,009,030` bytes ($\approx 62.95\text{ MiB}$)
- **SHA-256 Digest:** `b9e73ed10d0dc7c824063e7f1b868a95b11a435758f2ed940d63aa30f45e1b83`
- **Dimensions:** `150,000` rows × `57` columns
- **Column Type Breakdown:** `41` numeric columns, `12` categorical/text columns, `2` date/datetime columns (`observation_datetime`, `observation_date`), and `2` boolean columns (`is_synthetic`, `cooling_infrastructure_present`).
- **Absent Fields Confirmed Out-of-Scope:** `heat_index_c`, `substrate`, and `status` do not exist in the master CSV and were explicitly treated as unavailable rather than inferred from community submission tables.

### 3.2 Attribute Taxonomy (57 Columns)
| Domain Category | Count | Representative Attributes |
|---|---:|---|
| **Identifiers, Time & Provenance** | 10 | `record_id` (`HS-YYYY-NNNNNNN`), `location_id` (`SOL-LOC-001`..`100`), `observation_datetime` (UTC), `observation_date`, `year`, `month`, `day`, `season`, `data_source_type`, `is_synthetic` |
| **Geospatial & Demographics** | 10 | `city`, `state`, `country`, `latitude`, `longitude`, `location_name`, `zone_type`, `elevation_m` ($449$–$477\text{ m}$), `population_density_per_km2` ($280$–$36,000$), `distance_to_green_space_m` ($0$–$1,950\text{ m}$) |
| **Meteorological / Atmospheric** | 10 | `air_temperature_c`, `max_air_temperature_c`, `min_air_temperature_c`, `relative_humidity_pct`, `wind_speed_mps`, `wind_direction_deg`, `solar_radiation_w_m2`, `precipitation_mm`, `cloud_cover_pct`, `atmospheric_pressure_hpa` |
| **Surface & Remote Sensing** | 13 | `land_surface_temperature_c`, `surface_temperature_anomaly_c`, `ndvi`, `ndbi`, `ndwi`, `vegetation_cover_pct`, `impervious_surface_pct`, `building_density_index`, `road_density_km_per_km2`, `tree_canopy_cover_pct`, `shade_availability_pct`, `surface_albedo`, `distance_to_water_m` |
| **Exposure & Infrastructure** | 7 | `pedestrian_activity_index`, `traffic_intensity_index`, `built_up_intensity_index`, `heat_exposure_index`, `vulnerable_population_index`, `cooling_infrastructure_present`, `cooling_infrastructure_type` |
| **Derived Analytical & Planning** | 7 | `urban_heat_island_intensity_c`, `heat_risk_category`, `shade_gap_index`, `green_cover_deficit_pct`, `cooling_priority_score`, `recommended_intervention`, `estimated_cooling_potential_c` |

### 3.3 Pre-Flight Audit Results ([`audit_dataset.py`](../audit_dataset.py) $\rightarrow$ [`dataset_audit.json`](../outputs/dataset_audit.json))
| Audit Check | Result | Verified Detail |
|---|---|---|
| **Missing / Null Cells** | **0** | Zero empty tokens (`""`, `na`, `null`, `nan`) across all 150,000 × 57 cells. |
| **Literal `'None'` Caveat** | **Flagged & Preserved** | `cooling_infrastructure_type` uses literal `'None'` for 84,000 rows (`56.0%`) where `cooling_infrastructure_present = False`. Standard `pd.read_csv()` parses `'None'` as `NaN` unless `keep_default_na=False` is specified. |
| **Duplicate Checks** | **0** | 0 exact duplicate rows, 0 duplicate `record_id` keys, 0 duplicate `(location_id, observation_date)` pairs. |
| **Station Balance** | **Balanced** | Exactly `100` unique locations; every location has `1,500` observations (`min = 1500, max = 1500`). |
| **Coordinate Bounds** | **Valid** | `100` unique `(latitude, longitude)` pairs within $17.612^\circ$–$17.722^\circ\text{N}$ and $75.836^\circ$–$75.962^\circ\text{E}$ (0 outside the $17.4$–$17.9^\circ\text{N}, 75.7$–$76.2^\circ\text{E}$ Solapur screening envelope). |
| **Physical & Date Checks** | **0 Violations** | 0 timestamp parse failures, 0 date-component mismatches, 0 physical range violations, and 0 `min_air_temperature_c <= air_temperature_c <= max_air_temperature_c` violations. |

---

## 4. Phase 1 Curriculum Analysis & Preprocessing Pipeline

In [`Phase 1 - EDADV Presentation/`](../../Phase%201%20-%20EDADV%20Presentation/), [`EDADV.py`](../../Phase%201%20-%20EDADV%20Presentation/EDADV.py) and [`EDADV Assignment 3.ipynb`](../../Phase%201%20-%20EDADV%20Presentation/EDADV%20Assignment%203.ipynb) implement all **25 foundational EDADV questions** across seven structured sections (A–G):

1. **Sections A–B (Exploration & Data Quality):** Shape inspection, dtype profiling, missingness audits, categorical frequency verification, and duplicate checks.
2. **Section C (Cleaning & Export):** Standardized snake_case lowercase headers and stripped object strings (`df_clean`), preserved literal `'None'` categories, verified zero remaining nulls, and exported [`heatshield_clean.csv`](../../Phase%201%20-%20EDADV%20Presentation/heatshield_clean.csv) (`65,673,030` bytes).
3. **Section D (Core Pandas Operations & Feature Engineering):** Implemented `.loc`/`.iloc` indexing, high-temperature ($\ge 40^\circ\text{C}$) and high-humidity ($\ge 60\%$) filtering, top-5 extreme record sorting, and derived categorical bands (`temperature_band`, `vegetation_band`, `high_surface_temp` binary indicator, and `ndvi_group` tertile bins), exporting [`HeatShield_EDADV_Assignment3_Final.csv`](../../Phase%201%20-%20EDADV%20Presentation/HeatShield_EDADV_Assignment3_Final.csv) (`69,940,753` bytes).
4. **Sections E–G (Statistics, EDA & Planner Summary):** Computed parametric summaries, IQR outlier bounds, zone/season cross-tabulations, NDVI/NDBI–LST relationships, and a city-planner briefing accompanying [`HeatShield - EDADV Presentation.pptx`](../../Phase%201%20-%20EDADV%20Presentation/HeatShield%20-%20EDADV%20Presentation.pptx).

---

## 5. Phase 2 Exploratory Data Analysis Results

Executed deterministically by [`run_phase2_eda.py`](../run_phase2_eda.py), producing 19 CSV/JSON analytical tables in [`edadv/outputs/`](../outputs/) and 12 publication-grade 300 DPI figures in [`edadv/figures/`](../figures/).

### 5.1 Core Descriptive Statistics ($N = 150,000$)
Full summaries for all 41 numeric fields are stored in [`descriptive_statistics.csv`](../outputs/descriptive_statistics.csv). Key thermal, biophysical, and planning variables are summarized below:

| Variable | Unit | Mean | Sample SD | Median | $Q_1$ | $Q_3$ | IQR | Min | Max |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `air_temperature_c` | °C | 34.28 | 5.62 | 34.15 | 29.91 | 38.85 | 8.94 | 19.35 | 46.81 |
| `max_air_temperature_c` | °C | 36.57 | 4.76 | 35.43 | 32.74 | 40.77 | 8.03 | 26.75 | 48.01 |
| `min_air_temperature_c` | °C | 19.89 | 4.16 | 20.85 | 16.43 | 23.07 | 6.64 | 11.50 | 26.50 |
| `relative_humidity_pct` | % | 48.55 | 21.32 | 42.90 | 29.30 | 67.30 | 38.00 | 14.80 | 98.00 |
| `land_surface_temperature_c` | °C | 35.89 | 6.96 | 35.54 | 30.96 | 40.47 | 9.51 | 17.06 | 55.35 |
| `surface_temperature_anomaly_c` | °C | 1.36 | 3.05 | 1.33 | -0.05 | 3.27 | 3.32 | -12.07 | 10.45 |
| `urban_heat_island_intensity_c` | °C | 3.27 | 2.66 | 2.81 | 1.04 | 5.06 | 4.02 | 0.00 | 9.80 |
| `solar_radiation_w_m2` | W/m² | 313.75 | 214.01 | 286.20 | 154.30 | 457.10 | 302.80 | 0.00 | 889.00 |
| `ndvi` | unitless | 0.087 | 0.204 | -0.015 | -0.050 | 0.143 | 0.193 | -0.120 | 0.764 |
| `ndbi` | unitless | 0.411 | 0.304 | 0.585 | 0.280 | 0.650 | 0.370 | -0.364 | 0.650 |
| `tree_canopy_cover_pct` | % | 15.21 | 18.08 | 6.20 | 2.90 | 20.70 | 17.80 | 0.80 | 85.00 |
| `cooling_priority_score` | 0–100 | 49.19 | 16.04 | 51.80 | 35.60 | 61.70 | 26.10 | 13.50 | 89.30 |
| `estimated_cooling_potential_c` | °C | 2.55 | 1.06 | 2.54 | 2.05 | 3.55 | 1.50 | 0.35 | 4.05 |

*Note on circular data:* `wind_direction_deg` (mean $178.89^\circ$) is circular and should not be interpreted via linear arithmetic averages.

### 5.2 Distribution & Tukey $1.5 \times \text{IQR}$ Outlier Screening
Evaluated across all 41 numeric fields in [`iqr_outlier_screen.csv`](../outputs/iqr_outlier_screen.csv) (Figures 1 & 2):
- **Core Thermal Variables:** `air_temperature_c` (**0** flags), `relative_humidity_pct` (**0** flags), and `urban_heat_island_intensity_c` (**0** flags) exhibit zero outliers under Tukey fences ($[Q_1 - 1.5\times\text{IQR}, \; Q_3 + 1.5\times\text{IQR}]$).
- **Land Surface Temperature (`land_surface_temperature_c`):** **17** upper-tail candidates (`0.011%`), ranging from $54.77^\circ\text{C}$ to $55.35^\circ\text{C}$ (above the upper fence of $54.735^\circ\text{C}$). All 17 represent extreme pre-monsoon peak skin temperatures in built-up/industrial corridors rather than sensor corruption and are **retained** in all downstream modeling.
- **Secondary Skewed Features:** Non-zero candidate counts appear in naturally zero-inflated or site-clustered attributes such as `precipitation_mm` (`17,316` / `11.54%`, above $7.5\text{ mm}$), `ndvi` (`14,988` / `9.99%`, high-canopy park sites $> 0.4325$), `tree_canopy_cover_pct` (`12,741` / `8.49%`), and `vegetation_cover_pct` (`11,236` / `7.49%`).

### 5.3 Bivariate Correlations: Row-Level ($N = 150,000$) vs. Station-Mean ($N = 100$)
Because each station contributes 1,500 repeated daily records, row-level correlations conflate within-site seasonal swings with between-site land-cover differences. Comparing row-level correlations ([`correlation_pairs.csv`](../outputs/correlation_pairs.csv)) against station-aggregated correlations ([`station_mean_correlations.csv`](../outputs/station_mean_correlations.csv)) reveals how strongly land-cover effects emerge when daily weather noise is averaged out (Figures 4–6):

| Variable Pair | Row-Level ($N = 150,000$) Pearson $r$ | Row-Level Spearman $\rho$ | Station-Mean ($N = 100$) Pearson $r$ | Station-Mean Spearman $\rho$ | Descriptive Interpretation |
|---|---:|---:|---:|---:|---|
| `air_temperature_c` $\leftrightarrow$ `land_surface_temperature_c` | **+0.936** | +0.939 | **+0.946** | +0.864 | Strong thermal coupling across both temporal and spatial scales. |
| `air_temperature_c` $\leftrightarrow$ `relative_humidity_pct` | **−0.317** | −0.405 | **−0.867** | −0.644 | Moderate daily inverse coupling; strong inverse relationship across site baselines. |
| `ndvi` $\leftrightarrow$ `land_surface_temperature_c` | **−0.307** | −0.250 | **−0.722** | −0.698 | Vegetative density exhibits clear cooling association with surface temperature. |
| `ndbi` $\leftrightarrow$ `land_surface_temperature_c` | **+0.369** | +0.335 | **+0.950** | +0.925 | Built-up intensity is tightly coupled to higher station-mean LST. |
| `tree_canopy_cover_pct` $\leftrightarrow$ `land_surface_temperature_c` | **−0.369** | −0.363 | **−0.876** | −0.872 | Canopy cover strongly associates with reduced surface heating across sites. |
| `solar_radiation_w_m2` $\leftrightarrow$ `land_surface_temperature_c` | **+0.590** | +0.527 | — | — | Direct solar insolation drives daily surface skin heating. |
| `land_surface_temperature_c` $\leftrightarrow$ `heat_exposure_index` | **+0.763** | +0.754 | — | — | Encoded exposure index tracks elevated surface temperatures closely. |

### 5.4 Temporal Coverage, Seasonal Patterns & Daytime-Only Limitation
From [`temporal_coverage.csv`](../outputs/temporal_coverage.csv), [`monthly_station_summary.csv`](../outputs/monthly_station_summary.csv), [`annual_station_summary.csv`](../outputs/annual_station_summary.csv), and [`grouped_descriptive_statistics.csv`](../outputs/grouped_descriptive_statistics.csv) (Figures 7–9, 11):
- **Date Coverage:** Timestamps span `2021-01-01T08:00:00+00:00` to `2025-12-31T12:47:00+00:00`. Across `1,826` inclusive calendar days, **`1,500` dates have observations** (`100` records/date) and **`326` dates have zero observations** (maximum gap between observed dates: `2` days). Missing dates were kept explicit without interpolation.
- **Daytime-Only Clock Window:** Timestamps occur exclusively in **10 discrete UTC hour bins** (`08:00` to `20:00 UTC`, $\approx 14,900$–$15,200$ rows per bin). Because nocturnal hours (`21:00`–`07:00 UTC`) are absent, **no 24-hour diurnal UHI curve was fabricated or plotted**.
- **Monthly Progression (Station-Mean Averages):**
  - **Peak Heat (Month 5 / May):** Mean Air Temp = **$40.80^\circ\text{C}$** ($95\%$ CI $[40.66, 40.95]$); Mean LST = **$43.58^\circ\text{C}$** ($95\%$ CI $[42.90, 44.26]$).
  - **Coolest Month (Month 10 / October):** Mean Air Temp = **$26.86^\circ\text{C}$** ($95\%$ CI $[26.71, 27.00]$); Mean LST = **$28.12^\circ\text{C}$** ($95\%$ CI $[27.65, 28.59]$).
- **Source Season Labels:** `Summer` ($n=37,800$, $25.2\%$: Air $40.35^\circ\text{C}$, LST $42.99^\circ\text{C}$, RH $26.62\%$), `Monsoon` ($n=50,100$, $33.4\%$: Air $34.26^\circ\text{C}$, LST $35.05^\circ\text{C}$, RH $74.95\%$), `Winter` ($n=37,100$, $24.7\%$: Air $32.45^\circ\text{C}$, LST $34.15^\circ\text{C}$, RH $33.75\%$), and `Post-Monsoon` ($n=25,000$, $16.7\%$: Air $27.88^\circ\text{C}$, LST $29.44^\circ\text{C}$, RH $50.76\%$).
- **Annual Stability (2021–2025):** Station-mean annual averages vary narrowly between $34.22^\circ\text{C}$ (`2023`) and $34.35^\circ\text{C}$ (`2025`) for Air Temp, and $35.85^\circ\text{C}$ (`2024`) to $35.98^\circ\text{C}$ (`2025`) for LST, showing no multi-year warming trend inside the simulation.

### 5.5 Urban Morphological Zones, Risk Labels & Cooling Infrastructure
From [`zone_station_comparison.csv`](../outputs/zone_station_comparison.csv), [`risk_category_by_zone.csv`](../outputs/risk_category_by_zone.csv), and [`categorical_frequencies.csv`](../outputs/categorical_frequencies.csv) (Figures 3, 10, 12):

| Zone Type | Stations | Records | Mean Air Temp (°C) | Mean LST (°C) ± SD | Mean UHI (°C) | Mean Priority Score | High + Very High Risk Share (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Industrial** | 12 | 18,000 | 35.19 | **38.47 ± 7.01** | **5.69** | 59.39 | 37.89% *(16.36% Very High)* |
| **Road** | 14 | 21,000 | 34.88 | **38.22 ± 7.09** | 5.47 | 56.87 | 36.82% *(16.00% Very High)* |
| **Commercial** | 14 | 21,000 | 35.00 | **37.74 ± 6.89** | 4.96 | **67.52** | **65.59%** *(14.45% Very High)* |
| **Transport** | 6 | 9,000 | 34.10 | 37.13 ± 6.98 | 4.38 | 65.64 | 64.33% *(13.21% Very High)* |
| **Residential** | 28 | 42,000 | 34.08 | 35.75 ± 6.40 | 2.67 | 47.37 | 30.27% *(6.67% Very High)* |
| **Educational** | 8 | 12,000 | 34.08 | 34.44 ± 5.95 | 1.13 | 33.28 | 20.88% *(1.89% Very High)* |
| **Open Land** | 4 | 6,000 | 34.31 | 34.44 ± 5.66 | 0.68 | 35.69 | 20.38% *(0.23% Very High)* |
| **Park** | 10 | 15,000 | 32.88 | 30.93 ± 5.44 | 0.00 | 25.26 | 3.59% *(0.00% Very High)* |
| **Waterbody** | 4 | 6,000 | 32.60 | **29.48 ± 4.95** | 0.00 | 20.68 | 0.33% *(0.00% Very High)* |
| **Total / Overall** | **100** | **150,000** | **34.28** | **35.89 ± 6.96** | **3.27** | **49.19** | **34.08%** *(9.05% Very High)* |

- **Source-Encoded Risk Distribution:** `Moderate` = `77,145` (`51.43%`), `High` = `37,548` (`25.03%`), `Low` = `21,737` (`14.49%`), `Very High` = `13,570` (`9.05%`). Industrial has the highest `Very High` share (`16.36%`), while Commercial (`65.59%`) and Transport (`64.33%`) have the largest combined `High + Very High` concentration.
- **Cooling Infrastructure & Interventions:** `56.0%` of records (`84,000`) lack existing cooling infrastructure (`None`), while `27.0%` have `Trees`, `10.0%` `Park`, `4.0%` `Water Feature`, and `3.0%` `Shade Structure`. Top recommended interventions in the source dataset are *Urban Green Infrastructure & Shade Enhancement* (`27.04%`), *Cool Roofs & High-Albedo Permeable Pavements* (`20.00%`), and *Preserve Existing Cover & Microclimate Monitoring* (`16.07%`).

---

## 6. Phase 4 Inferential Statistics & Econometric Modeling

Executed by [`statistical_inference.py`](../statistical_inference.py) with machine-readable results in [`statistical_inference.json`](../outputs/statistical_inference.json) and diagnostic plots in Figures 13 and 14.

### 6.1 Assumption Diagnostics & Omnibus Hypothesis Tests Across 9 Zones
1. **Homogeneity of Variances (Levene's Test, center = median):**
   - **LST:** $W = 214.25, p < 0.001$ $\rightarrow$ Equal variance rejected (heteroscedastic). **Welch's ANOVA** and **Kruskal-Wallis** are therefore reported alongside standard One-Way ANOVA.
   - **Air Temperature:** $W = 0.000321, p = 1.000$ $\rightarrow$ Equal variance assumption holds ($\text{SD} \approx 5.57^\circ\text{C}$ across all 9 zones).
2. **Residual Normality (Jarque-Bera):** LST ANOVA residuals yield $JB = 2088.27$ ($p < 0.001$); Air Temp ANOVA residuals yield $JB = 4861.68$ ($p < 0.001$). Asymptotic mean normality holds at $N = 150,000$, corroborated by rank-based Kruskal-Wallis.

| Target Variable | Test | Statistic | Degrees of Freedom | $p$-value | Effect Size | Conclusion |
|---|---|---:|---|---:|---:|---|
| **LST (°C)** | One-Way ANOVA | $F = 2895.32$ | $(8, \; 149991)$ | $< 0.001$ | $\eta^2 = 0.1338$ ($\omega^2 = 0.1337$) | Reject $H_0$; zone typology accounts for $13.38\%$ of LST variance. |
| **LST (°C)** | Welch's ANOVA | $F_{\text{Welch}} = 3628.58$ | $(8, \; 41229.8)$ | $< 0.001$ | Robust $F$ | Heteroscedasticity-robust rejection of $H_0$. |
| **LST (°C)** | Kruskal-Wallis | $H = 18866.46$ | $8$ | $< 0.001$ | $\epsilon^2 = 0.1257$ | Non-parametric rank rejection of $H_0$. |
| **Air Temp (°C)** | One-Way ANOVA | $F = 331.82$ | $(8, \; 149991)$ | $< 0.001$ | $\eta^2 = 0.0174$ ($\omega^2 = 0.0173$) | Reject $H_0$; modest ambient variance across zones ($1.74\%$). |
| **Air Temp (°C)** | Welch's ANOVA | $F_{\text{Welch}} = 331.79$ | $(8, \; 40663.3)$ | $< 0.001$ | Robust $F$ | Confirms ambient disparity under Welch adjustment. |
| **Air Temp (°C)** | Kruskal-Wallis | $H = 2302.54$ | $8$ | $< 0.001$ | $\epsilon^2 = 0.0153$ | Non-parametric rank confirmation. |

3. **Tukey HSD Post-Hoc Comparisons ($\alpha = 0.05$, 36 Pairwise Zone Contrasts):**
   - For **LST**, **35 of 36** pairwise zone contrasts are statistically significant ($p_{\text{adj}} < 0.005$); only `Educational` vs. `Open Land` is indistinguishable ($\Delta = +0.003^\circ\text{C}, p_{\text{adj}} = 1.000$). The largest contrast is `Industrial` vs. `Waterbody` ($\Delta = +8.984^\circ\text{C}, 95\%$ CI $[8.684, 9.284]$).
   - For **Air Temperature**, **29 of 36** pairs are significant; 7 pairs (`Residential` vs. `Educational`/`Transport`/`Open Land`, `Commercial` vs. `Road`, `Educational` vs. `Transport`/`Open Land`, `Transport` vs. `Open Land`) show $p_{\text{adj}} > 0.05$.

### 6.2 Multivariate OLS Regression for Land Surface Temperature (with HC3 Robust SEs)
Model specification across $N = 150,000$ observations ($\text{df}_{\text{model}} = 7, \text{df}_{\text{resid}} = 149,992$):
$$\text{LST}_i = \beta_0 + \beta_1 T_{\text{air},i} + \beta_2 RH_i + \beta_3 \text{Solar}_i + \beta_4 \text{Wind}_i + \beta_5 \text{NDVI}_i + \beta_6 \text{NDBI}_i + \beta_7 \text{Albedo}_i + \epsilon_i$$

- **Goodness of Fit:** $R^2 = 0.9618$, Adjusted $R^2 = 0.9618$, Model $F = 540,097.89$ ($p < 0.001$), $\text{RMSE} = 1.360^\circ\text{C}$, $\text{MAE} = 0.965^\circ\text{C}$.
- **Residual Diagnostics:** Durbin-Watson $= 0.4750$ (indicating strong positive serial/panel autocorrelation across repeated station-date observations, justifying station-level sensitivity checks); OLS Residual Jarque-Bera $= 112,447.26$ ($p < 0.001$, heavy-tailed simulation extremes, justifying **HC3 heteroscedasticity-consistent standard errors**).
- **Multicollinearity:** All Variance Inflation Factors lie between `1.64` and `3.80` (well below the conservative threshold of `5.0`).

| Predictor | Unit | $\hat{\beta}$ | Classical SE | HC3 Robust SE | $t$-stat (HC3) | 95% CI (HC3) | VIF |
|---|---|---:|---:|---:|---:|---|---:|
| `const` (Intercept) | °C | -3.6712 | 0.0324 | 0.0443 | -82.95 | [-3.7579, -3.5844] | — |
| `air_temperature_c` | °C | +0.9981 | 0.0008 | 0.0008 | +1325.88 | [+0.9966, +0.9995] | 1.64 |
| `relative_humidity_pct` | % | -0.0049 | 0.0002 | 0.0002 | -22.43 | [-0.0054, -0.0045] | 1.91 |
| `solar_radiation_w_m2` | W/m² | +0.0059 | 0.0000 | 0.0000 | +208.71 | [+0.0058, +0.0059] | 1.79 |
| `wind_speed_mps` | m/s | +0.1168 | 0.0039 | 0.0045 | +25.86 | [+0.1079, +0.1257] | 1.85 |
| `ndvi` | -1 to 1 | +2.3135 | 0.0335 | 0.0571 | +40.51 | [+2.2016, +2.4254] | 3.80 |
| `ndbi` | -1 to 1 | +7.3738 | 0.0214 | 0.0451 | +163.66 | [+7.2854, +7.4621] | 3.44 |
| `surface_albedo` | 0 to 1 | +1.0987 | 0.1022 | 0.1377 | +7.98 | [+0.8288, +1.3687] | 1.87 |

*Note on partial NDVI sign:* While bivariate `ndvi`–`LST` correlation is negative ($r = -0.307$), holding `air_temperature_c`, `ndbi` ($r_{\text{ndvi,ndbi}} = -0.815$), and `surface_albedo` fixed simultaneously shifts the partial slope of `ndvi` to $+2.3135$, reflecting covariate suppression/collinear structure in the simulation generator rather than a physical vegetation heating effect.

### 6.3 Station-Level Sensitivity Analysis ($N = 100$ Independent Sites)
To eliminate within-station repeated-measure dependence ($DW = 0.4750$), the exact OLS specification was re-estimated on the 100 station longitudinal means:
- **Station-Level $R^2$:** **`0.9830`** ($98.30\%$ of inter-station LST variance explained)
- **Key Station-Level Coefficients:** `air_temperature_c` = $+1.1843$, `ndbi` = $+9.1456$, `ndvi` = $+2.8624$, `relative_humidity_pct` = $-0.1035$, `surface_albedo` = $-0.7967$.
- **Finding:** Core structural predictors (`air_temperature_c` and `ndbi`) retain identical signs and high explanatory power when spatial independence ($N = 100$) is strictly enforced.

---

## 7. Visualization Portfolio & Legacy Chart Audit

### 7.1 Primary Analytical Figures (`edadv/figures/` & `edadv/figures_phase3/`)
All 14 primary figures are rendered at 300 DPI ($\ge 1200 \times 600$ px) with explicit synthetic-provenance captions:

| Figure | File | Analytical Content |
|---|---|---|
| **01** | [`01_temperature_humidity_distributions.png`](../figures/01_temperature_humidity_distributions.png) | Histograms of air temperature, relative humidity, and LST ($N = 150,000$). |
| **02** | [`02_core_variable_boxplots.png`](../figures/02_core_variable_boxplots.png) | Separate-axis boxplots with Tukey $1.5\times\text{IQR}$ candidate counts. |
| **03** | [`03_station_level_lst_by_zone.png`](../figures/03_station_level_lst_by_zone.png) | Station-level mean LST distributions across 9 urban zones *(annotated copy with station counts in `figures_phase3/`)*. |
| **04** | [`04_air_temperature_vs_humidity.png`](../figures/04_air_temperature_vs_humidity.png) | Binned hexbin density of air temperature vs. relative humidity ($r = -0.317$). |
| **05** | [`05_lst_vs_vegetation_indices.png`](../figures/05_lst_vs_vegetation_indices.png) | Hexbin scatter panels comparing LST against NDVI ($r = -0.307$) and NDBI ($r = +0.369$). |
| **06** | [`06_core_correlation_matrix.png`](../figures/06_core_correlation_matrix.png) | Selected continuous variable Pearson correlation matrix. |
| **07** | [`07_monthly_temperature_patterns.png`](../figures/07_monthly_temperature_patterns.png) | Monthly station-mean trajectories with $95\%$ normal intervals across 100 sites. |
| **08** | [`08_annual_temperature_comparison.png`](../figures/08_annual_temperature_comparison.png) | Annual (2021–2025) station-mean temperature stability intervals. |
| **09** | [`09_season_label_temperature_summary.png`](../figures/09_season_label_temperature_summary.png) | Temperature summary grouped by source season labels. |
| **10** | [`10_station_mean_lst_map.png`](../figures/10_station_mean_lst_map.png) | Point map of the 100 Solapur monitoring coordinates colored by mean LST (no unsampled surface interpolation). |
| **11** | [`11_observation_date_coverage.png`](../figures/11_observation_date_coverage.png) | Daily timeline marking 1,500 observed dates vs. 326 unrecorded gaps. |
| **12** | [`12_risk_category_by_zone.png`](../figures/12_risk_category_by_zone.png) | 100% stacked bar breakdown of source `heat_risk_category` by zone *(annotated copy in `figures_phase3/`)*. |
| **13** | [`13_inferential_zone_comparisons.png`](../figures/13_inferential_zone_comparisons.png) | Zone disparity boxplots annotated with One-Way ANOVA, Welch ANOVA, and Kruskal-Wallis statistics. |
| **14** | [`14_lst_multivariate_regression_diagnostics.png`](../figures/14_lst_multivariate_regression_diagnostics.png) | 4-panel OLS diagnostic suite (Residuals vs. Fitted, Normal Q-Q, Scale-Location, Predicted vs. Observed). |

### 7.2 Legacy Chart Audit ([`legacy_chart_validation.md`](legacy_chart_validation.md))
All 10 earlier charts in [`Datasets/charts/`](../../Datasets/charts/) were audited claim-by-claim against the machine-readable outputs:
- **Supported (3):** `01_temperature_distribution.png`, `08_cooling_priority_ranking.png`, `09_location_zone_comparison.png`.
- **Needs Correction for Causal/Terminology Overclaims (5):** `02_monthly_seasonal_trends.png`, `03_correlation_heatmap.png`, `04_ndvi_vs_lst_scatter.png`, `05_builtup_intensity_vs_lst.png` (unreproduced `+0.09` slope), `07_geographic_hotspot_map.png`.
- **Further Investigation Required (2):** `06_heat_risk_distribution.png`, `10_executive_summary_dashboard.png` (numerically accurate counts, but require explicit disclosure that risk thresholds and cooling potential values are unvalidated source encodings).

---

## 8. Cross-Pillar Integration (EDADV $\leftrightarrow$ DBMS & FSD-1)

1. **EDADV $\rightarrow$ DBMS Integration:** The 57-column schema audit and functional dependency analysis directly informed the 6-table 3NF/BCNF relational schema in `DBMS Presentation/` (`locations`, `land_cover`, `weather_observations`, `surface_observations`, `heat_assessments`, `interventions`) and the `public.heatshield_master` table in Supabase migration `20261020000002`.
2. **EDADV $\rightarrow$ Frontend Integration:** [`export_web_summary.py`](../export_web_summary.py) validates that `phase3_validation.json` status is `"passed"` and that the master CSV SHA-256 matches before writing [`src/data/edadvSummary.json`](../../src/data/edadvSummary.json). This bundled JSON drives the `/dashboard`, `/explore-data`, `/heat-map`, and `/methodology` views in the React 18 SPA without hardcoding metrics or mislabeling synthetic aggregates as live telemetry.

---

## 9. Validation, Reproducibility & Artifact Inventory

### 9.1 Automated Verification
- **Phase 3 Integrity Suite ([`validate_phase3.py`](../validate_phase3.py) $\rightarrow$ [`phase3_validation.json`](../outputs/phase3_validation.json)):** **14/14 checks PASS** (`master_hash`, `dataset_shape`, `synthetic_disclosure`, `rerun_audit_consistency`, `numeric_summary_claims`, `correlation_claims_and_n`, `station_zone_totals`, `risk_and_zone_totals`, `temporal_coverage`, `iqr_screen`, `grouped_summaries`, `final_report_claims`, `figure_manifest_and_resolution`, `unsupported_fields_absent`).
- **Byte-for-Byte Reproducibility ([`rebuild_compare_phase2.py`](../rebuild_compare_phase2.py)):** Reruns Phase 2 in an isolated temporary workspace and byte-compares all 19 output files, 12 figures, and the Phase 2 report against the committed workspace.
- **Interactive Notebook ([`heatshield_eda.ipynb`](../notebooks/heatshield_eda.ipynb)):** 21-cell Jupyter Notebook v4 schema validated via `nbformat.validate()` and `ast.parse()` (15 code cells, 0 syntax errors), accompanied by pinned dependencies in [`edadv/requirements.txt`](../requirements.txt).

### 9.2 Reproduction Pipeline (PowerShell from Repository Root)
Note: Scripts default to `"Heat Shield Master Dataset(2).csv"` in the root or accept explicit paths pointing to `Datasets/datasets/Heat Shield Master Dataset.csv` (which shares the identical SHA-256 `b9e73ed...`).

```powershell
# 1. Setup virtual environment and dependencies
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r edadv/requirements.txt

# 2. Phase 1 pre-flight audit
python edadv/audit_dataset.py "Datasets/datasets/Heat Shield Master Dataset.csv" --output edadv/outputs/dataset_audit.json

# 3. Phase 2 descriptive EDA & figures (01–12)
python edadv/run_phase2_eda.py --csv "Datasets/datasets/Heat Shield Master Dataset.csv" --overwrite

# 4. Phase 3 14-point automated validation & annotated presentation figures
python edadv/validate_phase3.py
python edadv/prepare_phase3_figures.py

# 5. Phase 4 inferential hypothesis tests & multivariate OLS (Figures 13–14)
python edadv/statistical_inference.py --dataset "Datasets/datasets/Heat Shield Master Dataset.csv"

# 6. Export verified summary JSON to React frontend (uses source path recorded in dataset_audit.json / phase2_summary.json)
python edadv/export_web_summary.py
```

---

## 10. Limitations & Future Work

### Key Limitations
1. **Synthetic Provenance:** All findings characterize a synthetic academic simulation, not verified IMD ground observations or clinical heat-health outcomes.
2. **Incomplete Temporal & Diurnal Coverage:** `326` of `1,826` calendar days lack records, and timestamps only span 10 daytime UTC hour bins (`08:00`–`20:00 UTC`), preventing nocturnal urban heat island analysis.
3. **Opaque Source Encodings:** Exact mathematical thresholds for `heat_risk_category`, `season`, `cooling_priority_score`, and `estimated_cooling_potential_c` are not recoverable from the CSV alone.
4. **Longitudinal Dependence:** Row-level observations ($N = 150,000$) exhibit panel autocorrelation ($DW = 0.4750$), requiring station-level sensitivity checks ($N = 100$) or mixed-effects panel models for conservative inference.
5. **Point-Only Spatial Scope:** The 100 coordinates fall within a broad Solapur screening box and do not justify continuous citywide surface interpolation.

### Recommended Next Steps
- **Real-World Ground-Truthing:** Ingest verified IMD station logs or Landsat/MODIS thermal imagery to benchmark simulation accuracy against observed Solapur microclimates.
- **Nocturnal Telemetry Expansion:** Incorporate 24-hour continuous IoT/AWS logger cycles (`21:00`–`07:00 UTC`) to quantify peak nighttime UHI heat retention.
- **Panel / Mixed-Effects Modeling:** Extend OLS regression with station-random effects or Driscoll-Kraay panel-robust standard errors to formally model multi-year temporal autocorrelation.
- **Community Submission Integration:** Once moderated community readings in Supabase (`public.heat_readings`) accumulate verified entries, build a separate comparative EDA track that keeps community reports strictly separated from baseline reference datasets.

---
*Compiled for Team TF-141 — Aman Shaikh (`SCFU425013`, EDADV Lead), Bhavin Shankur (`SCFU425014`, Project Lead), Furqan Bagwan (`SCFU425004`, FSD-1 Lead) — MIT Vishwaprayag University, Solapur.*
