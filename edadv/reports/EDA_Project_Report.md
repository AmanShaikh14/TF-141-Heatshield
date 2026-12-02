# HeatShield — Exploratory Data Analysis (EDA) Project Report

**Project Title:** HeatShield — Urban Heat Exposure Analysis and Cooling Intelligence Platform  
**Course Track:** Exploratory Data Analysis and Data Visualization (EDADV — Semester III Integrated Project)  
**Academic Institution:** MIT Vishwaprayag University (MIT-VPU), Solapur, Maharashtra, India  
**Team Identifier:** TF-141  
**Report Date:** December 2, 2026  

### Team Members
| Member | PRN | Role | Track Contribution |
|---|---|---|---|
| **Bhavin Shankur** | `SCFU425014` | **Team Leader & Project Lead** | Project coordination, backend architecture, 3NF/BCNF database design, and system integration |
| **Furqan Bagwan** | `SCFU425004` | **Team Member** | Frontend web application (React, Vite, Tailwind CSS), Leaflet GIS, and interactive dashboards |
| **Aman Shaikh** | `SCFU425013` | **Team Member (EDADV Lead)** | Exploratory data analysis, data cleaning, statistical modeling, and publication visualizations |

> **Academic Simulation Disclosure:** The dataset analyzed in this report (`Datasets/datasets/Heat Shield Master Dataset.csv`, 150,000 records × 57 attributes) is **synthetic academic simulation data** calibrated for the Solapur Urban Agglomeration (2021–2025). It is not verified live meteorological station telemetry from the Indian Meteorological Department (IMD) or hospital records. Correlations and regression coefficients reflect patterns encoded in the simulation and do not establish physical causation.

---

## 1. Introduction

Rapid urbanization has intensified **Urban Heat Island (UHI)** effects across Indian cities, where dense built-up surfaces such as asphalt roads and concrete rooftops absorb solar radiation and retain heat longer than vegetated land cover. **Solapur, Maharashtra**—located in a semi-arid region—experiences intense pre-monsoon heat stress, making microclimate monitoring and targeted urban cooling essential for urban planning.

**HeatShield** is a multi-disciplinary B.Tech Semester III capstone project integrating Full Stack Web Development (FSD-1), Database Management Systems (DBMS), and Exploratory Data Analysis & Data Visualization (EDADV). The EDADV component investigates a 5-year (2021–2025) multi-dimensional microclimate simulation corpus across 100 monitoring locations and 9 urban zone typologies in Solapur to uncover spatial thermal disparities, quantify vegetation cooling associations, and inform cooling intervention priorities.

---

## 2. Problem Statement

Municipal planners often lack localized, data-driven evidence showing **which urban zones experience the sharpest heat exposure**, **how land-cover features (vegetation vs. impervious surfaces) relate to surface temperature**, and **where cooling interventions should be prioritized**. Without systematic exploratory analysis, data quality verification, and visual communication of temperature patterns across seasons and land-use zones, cooling strategies remain generic rather than targeted.

This EDA project addresses the problem by auditing, cleaning, exploring, and visualizing 150,000 simulated microclimate records across Solapur to answer:
1. How do ambient air temperature and land surface temperature (LST) vary across time, seasons, and urban morphological zones?
2. How strongly do vegetative cover (NDVI) and built-up intensity (NDBI) correlate with surface heating?
3. Which zones and locations carry the highest heat-risk categories and cooling priority scores?

---

## 3. Objectives

1. **Audit and Validate Multi-File Data Assets:** Inspect the master CSV, Excel Data Dictionary, and normalized relational companion CSVs for completeness, schema consistency, data types, and key integrity.
2. **Perform Rigorous Data Cleaning:** Check for missing values, literal string categories (`'None'`), duplicate identifiers, whitespace/formatting issues, physical-range coherence, and statistical outliers.
3. **Conduct Univariate, Bivariate, and Multivariate EDA:** Summarize central tendency, spread, categorical distributions, pairwise linear/rank correlations, zone-level comparisons, and multivariate relationships.
4. **Create Clear, Reproducible Visualizations:** Produce well-labeled Matplotlib/Seaborn charts with titles, units, axis labels, and plain-language interpretations.
5. **Document Findings & Limitations Honestly:** Separate supported descriptive insights from simulation boundaries (synthetic provenance, daytime-only sampling hours, and non-causal associations).

---

## 4. Dataset Description

All source datasets reside in [`Datasets/datasets/`](../../Datasets/datasets/):

| File Name | Format | Dimensions | Size | Role in Project |
|---|---|---|---|---|
| [`Heat Shield Master Dataset.csv`](../../Datasets/datasets/Heat%20Shield%20Master%20Dataset.csv) | CSV (UTF-8) | 150,000 rows × 57 cols | 66.01 MB | Primary flat analytical dataset (`SHA-256: b9e73ed10d0dc7c824063e7f1b868a95b11a435758f2ed940d63aa30f45e1b83`) |
| [`Heat Shield Dictionary.xlsx`](../../Datasets/datasets/Heat%20Shield%20Dictionary.xlsx) | Excel (`.xlsx`) | 2 sheets (`Data Dictionary` 58×9, `Normalization Schema` 7×5) | 13.34 KB | Attribute definitions, units, SQL types, valid ranges, and 3NF schema mapping |
| [`Heat Shield Locations.csv`](../../Datasets/datasets/Heat%20Shield%20Locations.csv) | CSV (UTF-8) | 100 rows × 15 cols | 13.43 KB | Spatial dimension table of 100 Solapur monitoring stations across 9 urban zones (`PK: location_id`) |
| [`Heat Shield Weather Data.csv`](../../Datasets/datasets/Heat%20Shield%20Weather%20Data.csv) | CSV (UTF-8) | 150,000 rows × 18 cols | 19.99 MB | Atmospheric time-series subset (`PK: record_id`, `FK: location_id`) |
| [`Heat Shield Surface Observations.csv`](../../Datasets/datasets/Heat%20Shield%20Surface%20Observations.csv) | CSV (UTF-8) | 150,000 rows × 15 cols | 16.88 MB | Remote sensing indices & LST subset (`PK: record_id`, `FK: location_id`) |
| [`Heat Shield Interventions.csv`](../../Datasets/datasets/Heat%20Shield%20Interventions.csv) | CSV (UTF-8) | 150,000 rows × 11 cols | 20.17 MB | Risk labels, shade gap, and cooling priority subset (`PK: record_id`, `FK: location_id`) |

### Attribute Groupings (57 Columns)
1. **Record & Temporal Identifiers (10):** `record_id` (`HS-YYYY-NNNNNNN`), `location_id` (`SOL-LOC-001`–`100`), `observation_datetime`, `observation_date`, `year`, `month`, `day`, `season`, `data_source_type`, `is_synthetic`.
2. **Geospatial & Demographic Context (10):** `city`, `state`, `country`, `latitude` (17.612°–17.722°N), `longitude` (75.836°–75.962°E), `location_name`, `zone_type` (9 zones), `elevation_m` (449–477 m), `population_density_per_km2`, `distance_to_green_space_m`.
3. **Meteorological Variables (10):** `air_temperature_c`, `max_air_temperature_c`, `min_air_temperature_c`, `relative_humidity_pct`, `wind_speed_mps`, `wind_direction_deg`, `solar_radiation_w_m2`, `precipitation_mm`, `cloud_cover_pct`, `atmospheric_pressure_hpa`.
4. **Surface & Remote Sensing Variables (13):** `land_surface_temperature_c`, `surface_temperature_anomaly_c`, `ndvi`, `ndbi`, `ndwi`, `vegetation_cover_pct`, `impervious_surface_pct`, `building_density_index`, `road_density_km_per_km2`, `tree_canopy_cover_pct`, `shade_availability_pct`, `surface_albedo`, `distance_to_water_m`.
5. **Exposure & Vulnerability (7):** `pedestrian_activity_index`, `traffic_intensity_index`, `built_up_intensity_index`, `heat_exposure_index`, `vulnerable_population_index`, `cooling_infrastructure_present`, `cooling_infrastructure_type`.
6. **Risk & Intervention Metrics (7):** `urban_heat_island_intensity_c`, `heat_risk_category`, `shade_gap_index`, `green_cover_deficit_pct`, `cooling_priority_score`, `recommended_intervention`, `estimated_cooling_potential_c`.

### Multi-Dataset Relationships
The four companion CSVs represent a normalized relational decomposition of the Master CSV: `Heat Shield Locations.csv` is the parent dimension (`100` unique `location_id` values), linked **1-to-Many (1:N)** (`1,500` records per station) to `Weather Data`, `Surface Observations`, and `Interventions`, which share a **1-to-1 (1:1)** relationship on `record_id` (`150,000` unique rows each).

---

## 5. Methodology

The analysis followed a structured, reproducible Python workflow using **NumPy**, **Pandas**, **Matplotlib**, **Seaborn**, and **SciPy**:

1. **Pre-Flight Checksum & Schema Audit:** Verified SHA-256 integrity (`b9e73ed1...`) and confirmed all 57 columns and 150,000 rows against `Heat Shield Dictionary.xlsx`.
2. **Data Quality & Cleaning Pipeline:** Audited nulls (`keep_default_na=False`), checked exact and key-level duplicates, standardized string columns, parsed UTC timestamps, checked physical bounds ($T_{min} \le T_{air} \le T_{max}$), and screened outliers via **Tukey's $1.5 \times \text{IQR}$** rule.
3. **Univariate Profiling:** Computed mean, standard deviation, median, quartiles (Q1, Q3), IQR, min, and max for all 41 numeric fields (`edadv/outputs/descriptive_statistics.csv`) and frequency breakdowns for categorical fields.
4. **Bivariate & Correlation Analysis:** Computed row-level ($N = 150,000$) **Pearson ($r$)** and **Spearman ($\rho$)** correlation matrices across 20 core numeric variables (190 pairs) plus station-level ($N = 100$) aggregations.
5. **Multivariate & Inferential Analysis:** Evaluated thermal disparities across 9 urban zones using **One-Way ANOVA**, **Welch's ANOVA**, **Kruskal-Wallis**, and a 7-predictor **OLS Regression** with HC3 robust standard errors and VIF diagnostics.

---

## 6. Data Cleaning

Key data-quality checks and cleaning actions executed in [`Phase 1 - EDADV Presentation/EDADV.py`](../../Phase%201%20-%20EDADV%20Presentation/EDADV.py) and [`edadv/notebooks/HeatShield_Complete_EDA.ipynb`](../notebooks/HeatShield_Complete_EDA.ipynb):

| Check | Outcome | Action & Reasoning |
|---|---|---|
| **Missing Values** | **0 unexpected nulls** across all 150,000 × 57 cells | Loaded with `keep_default_na=False` so literal `'None'` in `cooling_infrastructure_type` (84,000 rows where `cooling_infrastructure_present = False`) is preserved as a valid category rather than misread as `NaN`. |
| **Companion CSV Blank Line** | Leading blank line detected on line 1 of `Heat Shield Surface Observations.csv` | Handled cleanly via `pd.read_csv(..., skip_blank_lines=True)` confirming 150,000 data rows match `record_id`. |
| **Duplicate Records** | **0 exact duplicates**, **0 duplicate `record_id`**, **0 duplicate `(location_id, observation_date)`** | Verified `drop_duplicates()` preserves all 150,000 rows (`reset_index(drop=True)`). |
| **Text Standardization** | Consistent category labels (`4` seasons, `9` zones, `4` risk tiers) | Normalized column whitespace and stripped leading/trailing spaces on string columns. |
| **Date & Time Parsing** | `1,500` unique observed dates out of `1,826` calendar days (`2021-01-01` to `2025-12-31`) | Identified **326 unobserved calendar dates** and **10 daytime UTC hour bins (`08:00–20:00 UTC`)**; kept explicit gaps un-imputed to avoid fabricating observations. |
| **Physical Bounds Check** | **0 violations** of $T_{min} \le T_{air} \le T_{max}$; all coordinates within Solapur box | Confirmed values lie within physically plausible ranges. |
| **Outlier Screening ($1.5 \times \text{IQR}$)** | **0** outliers in `air_temperature_c`, `relative_humidity_pct`, and `urban_heat_island_intensity_c`; **17** upper-tail flags in `land_surface_temperature_c` (`54.77°C–55.35°C`, upper fence `54.735°C`) | Retained all 17 LST records because they correspond to plausible May peak heating in Industrial zones rather than sensor corruption. |

---

## 7. Exploratory Analysis

### 7.1 Univariate Summary (Core Numeric Variables, $N = 150,000$)

| Variable | Mean | Std Dev | Median | Q1 (25%) | Q3 (75%) | IQR | Min | Max |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `air_temperature_c` (°C) | 34.28 | 5.62 | 34.15 | 29.91 | 38.85 | 8.94 | 19.35 | 46.81 |
| `land_surface_temperature_c` (°C) | 35.89 | 6.96 | 35.54 | 30.96 | 40.47 | 9.51 | 17.06 | 55.35 |
| `relative_humidity_pct` (%) | 48.55 | 21.32 | 42.90 | 29.30 | 67.30 | 38.00 | 14.80 | 98.00 |
| `urban_heat_island_intensity_c` (°C) | 3.27 | 2.66 | 2.81 | 1.04 | 5.06 | 4.02 | 0.00 | 9.80 |
| `ndvi` (unitless) | 0.09 | 0.20 | -0.02 | -0.05 | 0.14 | 0.19 | -0.12 | 0.76 |
| `ndbi` (unitless) | 0.41 | 0.30 | 0.59 | 0.28 | 0.65 | 0.37 | -0.36 | 0.65 |
| `cooling_priority_score` | 49.19 | 16.04 | 51.80 | 35.60 | 61.70 | 26.10 | 13.50 | 89.30 |

### 7.2 Categorical Distributions
- **Source Heat Risk Categories:** Moderate `77,145` (`51.43%`), High `37,548` (`25.03%`), Low `21,737` (`14.49%`), Very High `13,570` (`9.05%`). Combined **High + Very High = 51,118 records (`34.08%`)**.
- **Seasons:** Monsoon `50,100` (`33.40%`), Summer `37,800` (`25.20%`), Winter `37,100` (`24.73%`), Post-Monsoon `25,000` (`16.67%`).
- **Cooling Infrastructure Present:** `False` `84,000` (`56.00%`), `True` `66,000` (`44.00%`).

### 7.3 Bivariate Correlations ($N = 150,000$ Paired Records)

| Variable Pair | Pearson $r$ | Spearman $\rho$ | Pattern Summary |
|---|---:|---:|---|
| `air_temperature_c` vs. `land_surface_temperature_c` | **+0.936** | **+0.939** | Strong positive linear and monotonic co-movement |
| `ndbi` vs. `land_surface_temperature_c` | **+0.369** | **+0.335** | Higher built-up intensity associates with warmer surfaces |
| `ndvi` vs. `land_surface_temperature_c` | **-0.307** | **-0.250** | Higher vegetation index associates with cooler surfaces |
| `air_temperature_c` vs. `relative_humidity_pct` | **-0.317** | **-0.405** | Inverse temperature–humidity association |

### 7.4 Multivariate Zone & Regression Analysis
- **Urban Zone Disparities (Station-Mean LST Ranking):** **Industrial** (`38.47°C`) > **Road** (`38.22°C`) > **Commercial** (`37.74°C`) > **Transport** (`37.13°C`) > **Residential** (`35.75°C`) > **Educational** (`34.44°C`) ≈ **Open Land** (`34.44°C`) > **Park** (`30.93°C`) > **Waterbody** (`29.48°C`). Mean disparity between warmest (Industrial) and coolest (Waterbody) zone is **8.99°C**.
- **Omnibus Hypothesis Tests Across 9 Zones:** One-Way ANOVA $F(8, 149991) = 2895.32$ ($\eta^2 = 0.1338$), Welch's ANOVA $F = 3628.58$, Kruskal-Wallis $H = 18866.46$ ($p < 0.001$).
- **7-Predictor Multivariate OLS for LST:** $R^2 = 0.9618$, $\text{RMSE} = 1.360^\circ\text{C}$, $\text{MAE} = 0.965^\circ\text{C}$, with all VIF values $< 4.0$ (between `1.64` and `3.80`). Site-level aggregated OLS ($N=100$ stations) achieves $R^2 = 0.9830$, confirming stability without row-duplication inflation.

---

## 8. Graphs and Interpretations

### 8.1 Core Variable Distributions & Boxplots
![Temperature and Humidity Distributions](../figures/01_temperature_humidity_distributions.png)
- **What it shows:** Histograms of air temperature (`mean = 34.28°C`), relative humidity (`mean = 48.55%`), and land surface temperature (`mean = 35.89°C`, `max = 55.35°C`).
- **Interpretation:** Surface temperature exhibits a wider range (`17.06°C–55.35°C`) and higher upper tail than ambient air temperature (`19.35°C–46.81°C`), reflecting radiant surface heating on built-up substrates.

![Core Variable Boxplots](../figures/02_core_variable_boxplots.png)
- **What it shows:** Boxplots with Tukey $1.5 \times \text{IQR}$ fences for air temperature, relative humidity, LST, and UHI intensity.
- **Interpretation:** Only `17` records in LST (`> 54.735°C`) lie above the upper fence; air temperature, humidity, and UHI intensity show zero statistical outliers.

### 8.2 Biophysical Relationships & Correlation Matrix
![LST vs Vegetation and Built-Up Indices](../figures/05_lst_vs_vegetation_indices.png)
- **What it shows:** Binned density plots comparing LST against NDVI (`r = -0.307`) and NDBI (`r = +0.369`).
- **Interpretation:** Records with positive NDVI (`> 0.2`) cluster at noticeably lower surface temperatures, whereas high-NDBI built-up areas concentrate at elevated LST levels.

![Core Correlation Matrix](../figures/06_core_correlation_matrix.png)
- **What it shows:** Pairwise Pearson correlation matrix across 20 core meteorological, spectral, and intervention attributes.
- **Interpretation:** Solar radiation (`r = +0.590`) and air temperature (`r = +0.936`) strongly co-vary with LST; vegetation cover (`r = -0.388`) and NDVI (`r = -0.307`) correlate negatively with LST.

### 8.3 Urban Zone Disparities, Risk Mix & Temporal Patterns
![Station-Level LST by Zone](../figures/03_station_level_lst_by_zone.png)
- **What it shows:** Distribution of station-mean LST across all 9 urban morphological zones.
- **Interpretation:** Industrial, Road, and Commercial stations occupy the top thermal tier (`37.7°C–38.5°C` mean LST), whereas Park and Waterbody stations remain `~7°C–9°C` cooler.

![Risk Category by Zone](../figures/12_risk_category_by_zone.png)
- **What it shows:** Breakdown of source-encoded `heat_risk_category` proportions across the 9 zones.
- **Interpretation:** Industrial (`16.4%` Very High) and Commercial/Road corridors hold the largest concentration of High and Very High risk labels.

![Monthly Temperature Patterns](../figures/07_monthly_temperature_patterns.png)
- **What it shows:** Monthly station-mean air temperature and LST across the 12 calendar months (`2021–2025`).
- **Interpretation:** Thermal exposure peaks sharply in pre-monsoon **May** (`40.80°C` mean air temperature, `43.58°C` mean LST) and drops sharply during monsoon/post-monsoon months (`26.86°C` air / `28.12°C` LST in **October**).

![Station Mean LST Spatial Map](../figures/10_station_mean_lst_map.png)
- **What it shows:** Geographic scatter plot of the 100 Solapur monitoring coordinates (`17.612°–17.722°N`, `75.836°–75.962°E`) colored by station-mean LST.
- **Interpretation:** Highlights spatial hotspots across industrial/central corridors compared to cooler peripheral and waterbody sites.

---

## 9. Key Findings

1. **100% Data Completeness Across Multi-Table Schema:** All 150,000 master rows and 4 relational companion tables show zero unexpected missing cells and 100% key integrity (`record_id` and `location_id`), with literal `'None'` properly preserved for uncooled stations (`56%` of records).
2. **Severe Pre-Monsoon Thermal Peak:** Simulated temperatures peak in **May** (`43.58°C` mean LST, `55.35°C` peak LST, `40.80°C` mean air temperature) and dip in **October** (`28.12°C` mean LST).
3. **8.99°C Inter-Zone Surface Disparity:** Industrial (`38.47°C`), Road (`38.22°C`), and Commercial (`37.74°C`) zones exhibit consistently higher LST than Park (`30.93°C`) and Waterbody (`29.48°C`) zones.
4. **Vegetation Cooling vs. Built-Up Heating:** Vegetative cover (`r = -0.388`) and NDVI (`r = -0.307`) associate with lower LST, while NDBI (`r = +0.369`) and impervious surface (`r = +0.348`) associate with higher LST.
5. **High Multivariate Predictability:** A 7-predictor OLS regression accounts for **96.18%** of pooled LST variance (`RMSE = 1.360°C`) and **98.30%** of station-mean variance ($N = 100$).
6. **Temporal Coverage Limits:** Observations span 1,500 out of 1,826 calendar days (`326` unobserved days) and cover only 10 daytime UTC hour bins (`08:00–20:00 UTC`), so nocturnal UHI cooling cannot be evaluated from this dataset.

---

## 10. Conclusion

The HeatShield EDADV project successfully demonstrates an end-to-end exploratory data analysis pipeline on a 150,000-record multi-table urban microclimate simulation dataset for Solapur. Through structured data auditing, cleaning, univariate/bivariate/multivariate analysis, and clear visualizations, the study quantifies pronounced thermal disparities across industrial/road corridors versus vegetated parks and waterbodies. While all numerical findings remain descriptive properties of the synthetic simulation rather than ground-truth IMD measurements, they provide a transparent, reproducible analytical foundation for HeatShield's web dashboard, GIS heat map, and cooling-priority prioritization engine.

---

## 11. References

1. HeatShield Master Dataset & Normalized Subsets: `Datasets/datasets/Heat Shield Master Dataset.csv`, `Heat Shield Locations.csv`, `Heat Shield Weather Data.csv`, `Heat Shield Surface Observations.csv`, `Heat Shield Interventions.csv`, and `Heat Shield Dictionary.xlsx`.
2. HeatShield Automated Validation & Statistical Outputs: [`Datasets/reports/Heat Shield Validation Report.txt`](../../Datasets/reports/Heat%20Shield%20Validation%20Report.txt), [`edadv/outputs/descriptive_statistics.csv`](../outputs/descriptive_statistics.csv), [`edadv/outputs/correlation_pairs.csv`](../outputs/correlation_pairs.csv), [`edadv/reports/statistical_inference_report.md`](statistical_inference_report.md), and [`edadv/reports/EDADV_Final_Report.md`](EDADV_Final_Report.md).
3. Python Scientific Stack Documentation: NumPy (`numpy.org`), Pandas (`pandas.pydata.org`), Matplotlib (`matplotlib.org`), Seaborn (`seaborn.pydata.org`), and SciPy (`scipy.org`).
