# HeatShield: Normalized Relational Datasets

This directory contains the cleaned, validated, and normalized CSV datasets for the **HeatShield DBMS Project** (Team TF-141).

---

## 1. Directory File Manifest

| File Name | Relational Role | Row Count | Column Count | Primary Key | Description |
|---|---|---|---|---|---|
| `locations.csv` | Spatial Dimension | 100 | 15 | `location_id` | Master station dimension storing names, coordinates, elevation, population density, and infrastructure. |
| `land_cover.csv` | Morphological Baseline | 100 | 8 | `location_id` | Fixed morphological baselines (impervious surface %, vegetation %, building density, surface albedo). |
| `weather_observations.csv` | Meteorological Fact | 150,000 | 18 | `record_id` | In-situ atmospheric readings (air temperature, humidity, wind speed, solar radiation, pressure). |
| `surface_observations.csv` | Remote Sensing Fact | 150,000 | 15 | `record_id` | Satellite infrared skin temperature (LST), thermal anomaly, and spectral indices (NDVI, NDBI, NDWI). |
| `heat_assessments.csv` | Thermal Risk Fact | 150,000 | 10 | `record_id` | Public health thermal evaluations: UHI intensity, pedestrian exposure index, and heat risk tiers. |
| `interventions.csv` | Cooling Decision Fact | 150,000 | 8 | `record_id` | Actionable planning facts: Shade gap index, green cover deficit, cooling priority score, and intervention type. |

---

## 2. Derivation Pipeline

These 6 files were extracted from the 57-column raw simulation `Heat Shield Master Dataset.csv` via the automated script:
```bash
python ../scripts/prepare_dataset.py
```
This script removes structural redundancies, standardizes missing values, ensures ISO-8601 SQL datetime compatibility, and enforces 3NF/BCNF relational boundaries.

---

## 3. Data Integrity & Validation

To re-verify that these CSV files contain zero illegal null values, no duplicate keys, and 100% referential integrity, run:
```bash
python ../scripts/validate_dataset.py
```
All files are strictly validated and ready for ingestion into MySQL via `scripts/import_dataset.py` or `data.sql`.
