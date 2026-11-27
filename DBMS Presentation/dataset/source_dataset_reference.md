# HeatShield: Source Dataset Provenance & Reference Specification

**Course:** Database Management Systems (SC2110) | Total Marks: 20  
**Academic Institution:** MIT Vishwaprayag University (MIT-VPU), Solapur  
**Team:** TF-141 | Backend & Database: Bhavin Shankur (SCFU425014)  
**Primary Dataset:** `Heat Shield Master Dataset.csv`

---

## 1. Dataset Identification & Metadata

- **Original File Name:** `Heat Shield Master Dataset.csv`
- **File Size on Disk:** 66,009,030 bytes (~66 MB)
- **Total Record Count:** Exactly 150,000 rows
- **Total Column Count:** 57 attributes
- **Unique Spatial Stations:** 100 microclimate monitoring locations
- **Unique Temporal Timestamps:** 1,500 observation time points
- **Panel Structure:** $100 \text{ stations} \times 1,500 \text{ timestamps} = 150,000 \text{ balanced panel observations}$.
- **Longitudinal Timeframe:** 5-year study period covering 2021-01-01 through 2025-12-31.
- **Geographic Coverage:** Solapur Urban Agglomeration, Maharashtra, India.
  - Latitude Extent: `17.612000` to `17.722000` °N
  - Longitude Extent: `75.836000` to `75.962000` °E

---

## 2. Academic Simulation Disclosure & Research Ethics

> [!NOTE]
> **Mandatory Academic Research Ethics Disclosure:**  
> The HeatShield master dataset is **computationally simulated academic research data** calibrated to the real-world microclimate, morphology, and geographic envelope of Solapur, Maharashtra.  
> It was engineered specifically for academic course demonstration in database normalization, large-scale SQL query execution, and relational schema optimization. It must not be cited or distributed as official municipal meteorological station readings or verified regulatory environmental observations.

---

## 3. Attribute Classification across Domains

The 57 attributes represent an integrated synthesis of four distinct environmental and municipal domains:

### Domain 1: In-Situ Meteorological Observations (Columns 21–30)
- `air_temperature_c`: Ambient 2-meter shade dry-bulb temperature (°C).
- `max_air_temperature_c`: Peak diurnal air temperature (°C).
- `min_air_temperature_c`: Minimum nocturnal air temperature (°C).
- `relative_humidity_pct`: Atmospheric relative humidity (%).
- `wind_speed_mps`: Anemometer horizontal wind velocity (m/s).
- `wind_direction_deg`: Cardinal wind heading (0°–360°).
- `solar_radiation_w_m2`: Global solar horizontal irradiance (W/m²).
- `precipitation_mm`: Rain gauge cumulative precipitation (mm).
- `cloud_cover_pct`: Fractional cloud coverage (%).
- `atmospheric_pressure_hpa`: Surface barometric pressure (hPa).

### Domain 2: Satellite Remote Sensing & Spectral Indices (Columns 31–43)
- `land_surface_temperature_c`: Thermal infrared satellite radiometric skin temperature (°C).
- `surface_temperature_anomaly_c`: Localized thermal deviation from rural reference (°C).
- `ndvi`: Normalized Difference Vegetation Index: `(NIR - Red) / (NIR + Red)`.
- `ndbi`: Normalized Difference Built-Up Index: `(SWIR - NIR) / (SWIR + NIR)`.
- `ndwi`: Normalized Difference Water Index: `(Green - NIR) / (Green + NIR)`.
- `vegetation_cover_pct`: Fractional vegetative surface coverage (%).
- `impervious_surface_pct`: Sealed urban built-up surface percentage (%).
- `building_density_index`: Building footprint compactness ratio (0.0 to 1.0).
- `road_density_km_per_km2`: Paved transportation corridor density (km/km²).
- `tree_canopy_cover_pct`: Overhead foliage canopy density (%).
- `shade_availability_pct`: Modeled shadow availability from buildings and trees (%).
- `surface_albedo`: Broad-band solar reflectance coefficient (0.0 to 1.0).
- `distance_to_water_m`: Euclidean proximity to nearest municipal waterbody (m).

### Domain 3: Demographic Exposure & Public Health Risk (Columns 44–52)
- `pedestrian_activity_index`: Pedestrian exposure scaling factor (0 to 100).
- `traffic_intensity_index`: Vehicular activity and anthropogenic heat factor (0 to 100).
- `built_up_intensity_index`: Urban canyon structural density index (0 to 100).
- `heat_exposure_index`: Composite human thermal stress index (0 to 100).
- `vulnerable_population_index`: Social demographic vulnerability index (0 to 100).
- `cooling_infrastructure_present`: Boolean indicator for installed cooling assets.
- `cooling_infrastructure_type`: Categorical infrastructure type (Trees, Park, Shade Structure, Water Feature).
- `urban_heat_island_intensity_c`: Measured thermal anomaly above rural baseline (°C).
- `heat_risk_category`: Public health alert tier (`Low`, `Moderate`, `High`, `Very High`).

### Domain 4: Urban Cooling Decision Planning (Columns 53–57)
- `shade_gap_index`: Public shade deficit score scaled by foot traffic (0 to 100).
- `green_cover_deficit_pct`: Shortfall against municipal green target (35%) (%).
- `cooling_priority_score`: Multi-Criteria Decision Making (MCDM) priority ranking (0 to 100).
- `recommended_intervention`: Tailored cooling measure (e.g., Cool Roofs, Urban Forestry).
- `estimated_cooling_potential_c`: Modeled ambient temperature reduction (°C).

---

## 4. Normalization Derivative Artifacts

From the original unnormalized CSV, `scripts/prepare_dataset.py` extracted the following 6 normalized tables:

1. `locations.csv`: 100 rows × 15 columns (Station Dimension).
2. `land_cover.csv`: 100 rows × 8 columns (Morphological Baseline).
3. `weather_observations.csv`: 150,000 rows × 18 columns (Meteorological Fact).
4. `surface_observations.csv`: 150,000 rows × 15 columns (Remote Sensing Fact).
5. `heat_assessments.csv`: 150,000 rows × 10 columns (Thermal Risk Fact).
6. `interventions.csv`: 150,000 rows × 8 columns (Cooling Decision Fact).
