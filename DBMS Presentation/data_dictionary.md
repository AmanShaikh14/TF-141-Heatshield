# HeatShield: Comprehensive Database Data Dictionary

**Course:** Database Management Systems (SC2110) | Total Marks: 20  
**Academic Institution:** MIT Vishwaprayag University (MIT-VPU), Solapur  
**Team:** TF-141 | Backend & Database: Bhavin Shankur (SCFU425014)  
**Database Name:** `heatshield_db` | Engine: `InnoDB` | Charset: `utf8mb4` | Collation: `utf8mb4_unicode_ci`

---

## 1. Table: `locations` (Geospatial Station Dimension)
- **Primary Key:** `location_id`
- **Total Rows:** 100
- **Purpose:** Stores immutable geospatial, administrative, and demographic characteristics for microclimate monitoring stations across Solapur.

| Table | Column | Data Type | Key | Null Allowed | Default | Valid Range / Units | Description |
|---|---|---|---|---|---|---|---|
| `locations` | `location_id` | `VARCHAR(20)` | **PK** | No | None | `SOL-LOC-001` to `SOL-LOC-100` | Unique alphanumeric identifier for each monitoring station. |
| `locations` | `location_name` | `VARCHAR(120)` | **UK** | No | None | Text | Unique descriptive neighborhood or ward label in Solapur. |
| `locations` | `zone_type` | `VARCHAR(30)` | Index | No | None | 9 Urban Zone Categories | Urban morphological land-use classification (Residential, Commercial, Industrial, etc.). |
| `locations` | `city` | `VARCHAR(50)` | None | No | `'Solapur'` | Solapur | Municipal study area name. |
| `locations` | `state` | `VARCHAR(50)` | None | No | `'Maharashtra'` | Maharashtra | Indian state administrative jurisdiction. |
| `locations` | `country` | `VARCHAR(50)` | None | No | `'India'` | India | Sovereign nation jurisdiction. |
| `locations` | `latitude` | `DECIMAL(9,6)` | Index | No | None | `17.500000` to `17.850000` °N | Geographic WGS84 latitude coordinate within Solapur municipal bounds. |
| `locations` | `longitude` | `DECIMAL(9,6)` | Index | No | None | `75.750000` to `76.100000` °E | Geographic WGS84 longitude coordinate within Solapur municipal bounds. |
| `locations` | `elevation_m` | `SMALLINT` | None | No | None | `300` to `800` meters | Surface elevation above mean sea level (MSL). |
| `locations` | `population_density_per_km2` | `INT` | None | No | None | `≥ 0` (280 to 36,000) people/km² | Census-calibrated ward population density. |
| `locations` | `distance_to_green_space_m` | `INT` | None | No | None | `≥ 0` (15 to 2,500) meters | Euclidean distance to nearest public park, urban forest, or vegetated corridor. |
| `locations` | `distance_to_water_m` | `INT` | None | No | None | `≥ 0` (20 to 4,800) meters | Distance to nearest lake (e.g., Siddheshwar Lake), canal, or waterbody. |
| `locations` | `cooling_infrastructure_present` | `BOOLEAN` | None | No | `FALSE` | `TRUE` / `FALSE` | Boolean flag indicating whether active urban cooling assets exist at the site. |
| `locations` | `cooling_infrastructure_type` | `VARCHAR(50)` | None | Yes | `NULL` | `'Trees'`, `'Park'`, `'Water Feature'`, `'Shade Structure'`, `NULL` | Specific cooling asset deployed; allowed to be `NULL` only when present is `FALSE`. |
| `locations` | `vulnerable_population_index` | `DECIMAL(4,1)` | None | No | None | `0.0` to `100.0` | Social vulnerability index reflecting elderly, children, and low-income demographics. |

---

## 2. Table: `land_cover` (Morphological Baseline Dimension)
- **Primary Key:** `location_id`
- **Foreign Key:** `location_id` $\rightarrow$ `locations(location_id)` (`ON DELETE CASCADE ON UPDATE CASCADE`)
- **Total Rows:** 100
- **Purpose:** Stores stationary biophysical land cover percentages, road density, canopy density, and surface albedo per monitoring station.

| Table | Column | Data Type | Key | Null Allowed | Default | Valid Range / Units | Description |
|---|---|---|---|---|---|---|---|
| `land_cover` | `location_id` | `VARCHAR(20)` | **PK, FK** | No | None | FK to `locations` | Unique station reference; enforces 1:1 morphological baseline relationship. |
| `land_cover` | `zone_type` | `VARCHAR(30)` | Index | No | None | 9 Urban Zone Categories | Urban morphological zone classification matching parent station. |
| `land_cover` | `base_vegetation_cover_pct` | `DECIMAL(4,1)` | None | No | None | `0.0` to `100.0` % | Long-term average vegetative surface coverage percentage. |
| `land_cover` | `base_impervious_surface_pct` | `DECIMAL(4,1)` | None | No | None | `0.0` to `100.0` % | Built-up impervious fraction (asphalt, concrete, rooftop surfaces). |
| `land_cover` | `base_building_density_index` | `DECIMAL(3,2)` | None | No | None | `0.00` to `1.00` | Ratio of building footprint area to total block land area. |
| `land_cover` | `base_road_density_km_per_km2` | `DECIMAL(4,1)` | None | No | None | `≥ 0.0` km/km² | Cumulative paved road network length per unit area. |
| `land_cover` | `base_tree_canopy_cover_pct` | `DECIMAL(4,1)` | None | No | None | `0.0` to `100.0` % | High-resolution aerial canopy foliage coverage percentage. |
| `land_cover` | `surface_albedo` | `DECIMAL(3,2)` | None | No | None | `0.00` to `1.00` dimensionless | Dimensionless solar reflectance coefficient (0 = full absorption, 1 = total reflection). |

---

## 3. Table: `weather_observations` (Meteorological Fact Table)
- **Primary Key:** `record_id`
- **Foreign Key:** `location_id` $\rightarrow$ `locations(location_id)` (`ON DELETE CASCADE ON UPDATE CASCADE`)
- **Candidate Key (Unique):** `(location_id, observation_datetime)`
- **Total Rows:** 150,000
- **Purpose:** High-frequency in-situ meteorological panel tracking atmospheric dynamics across Solapur (2021–2025).

| Table | Column | Data Type | Key | Null Allowed | Default | Valid Range / Units | Description |
|---|---|---|---|---|---|---|---|
| `weather_observations` | `record_id` | `VARCHAR(30)` | **PK** | No | None | `HS-YYYY-NNNNNNN` | Unique deterministic primary key identifier for each observation event. |
| `weather_observations` | `location_id` | `VARCHAR(20)` | **FK, Index**| No | None | FK to `locations` | Monitoring station where atmospheric reading was recorded. |
| `weather_observations` | `observation_datetime` | `DATETIME` | **UK, Index**| No | None | `2021-01-01 08:00:00` to `2025-12-31 20:45:00` | Chronological panel observation timestamp in SQL `DATETIME` format. |
| `weather_observations` | `observation_date` | `DATE` | Index | No | None | `2021-01-01` to `2025-12-31` | Calendar observation date for daily aggregations and partitioning. |
| `weather_observations` | `year` | `SMALLINT` | None | No | None | `2021` to `2025` | Gregorian calendar year of observation. |
| `weather_observations` | `month` | `TINYINT` | None | No | None | `1` to `12` | Calendar month of observation (1 = Jan, 12 = Dec). |
| `weather_observations` | `day` | `TINYINT` | None | No | None | `1` to `31` | Calendar day of month. |
| `weather_observations` | `season` | `VARCHAR(20)` | Index | No | None | `'Summer'`, `'Monsoon'`, `'Post-Monsoon'`, `'Winter'` | Climatological season per Maharashtra meteorological standards. |
| `weather_observations` | `air_temperature_c` | `DECIMAL(5,2)` | Index | No | None | `15.00` to `50.00` °C | Ambient 2-meter shade air temperature reading. |
| `weather_observations` | `max_air_temperature_c` | `DECIMAL(5,2)` | None | No | None | `15.00` to `55.00` °C | Maximum recorded air temperature for the diurnal cycle. |
| `weather_observations` | `min_air_temperature_c` | `DECIMAL(5,2)` | None | No | None | `10.00` to `35.00` °C | Minimum recorded nocturnal temperature (satisfies `min <= air <= max`). |
| `weather_observations` | `relative_humidity_pct` | `DECIMAL(4,1)` | None | No | None | `0.0` to `100.0` % | Ratio of partial vapor pressure to saturation vapor pressure. |
| `weather_observations` | `wind_speed_mps` | `DECIMAL(4,2)` | None | No | None | `≥ 0.0` (0.1 to 25.0) m/s | Anemometer-measured horizontal wind velocity. |
| `weather_observations` | `wind_direction_deg` | `DECIMAL(4,1)` | None | No | None | `0.0` to `360.0` ° | Compass wind direction (0°/360° = North, 90° = East, 180° = South, 270° = West). |
| `weather_observations` | `solar_radiation_w_m2` | `DECIMAL(6,1)` | None | No | None | `≥ 0.0` (0 to 1,200) W/m² | Incident global solar irradiance measured at station pyranometer. |
| `weather_observations` | `precipitation_mm` | `DECIMAL(5,1)` | None | No | None | `≥ 0.0` (0 to 250) mm | Cumulative rainfall recorded by station rain gauge. |
| `weather_observations` | `cloud_cover_pct` | `DECIMAL(4,1)` | None | No | None | `0.0` to `100.0` % | Visual or sensor-derived cloud fraction obscuring sky dome. |
| `weather_observations` | `atmospheric_pressure_hpa` | `DECIMAL(6,1)` | None | No | None | `900.0` to `1050.0` hPa | Barometric surface atmospheric pressure. |

---

## 4. Table: `surface_observations` (Satellite Remote Sensing Fact Table)
- **Primary Key:** `record_id`
- **Foreign Keys:**  
  - `record_id` $\rightarrow$ `weather_observations(record_id)` (`ON DELETE CASCADE ON UPDATE CASCADE`)
  - `location_id` $\rightarrow$ `locations(location_id)` (`ON DELETE CASCADE ON UPDATE CASCADE`)
- **Total Rows:** 150,000
- **Purpose:** Stores orbital radiometric Land Surface Temperatures (LST) and optical vegetation/built-up spectral indices.

| Table | Column | Data Type | Key | Null Allowed | Default | Valid Range / Units | Description |
|---|---|---|---|---|---|---|---|
| `surface_observations` | `record_id` | `VARCHAR(30)` | **PK, FK** | No | None | FK to `weather` | Foreign key enforcing 1:1 co-registration with weather reading. |
| `surface_observations` | `location_id` | `VARCHAR(20)` | **FK, Index**| No | None | FK to `locations` | Monitoring station identifier. |
| `surface_observations` | `observation_datetime` | `DATETIME` | Index | No | None | Standard Datetime | Observation timestamp corresponding to satellite overpass. |
| `surface_observations` | `land_surface_temperature_c` | `DECIMAL(5,2)` | Index | No | None | `15.00` to `65.00` °C | Thermal infrared satellite-derived radiative surface skin temperature (LST). |
| `surface_observations` | `surface_temperature_anomaly_c`| `DECIMAL(5,2)` | None | No | None | `-15.00` to `+20.00` °C | Localized surface temperature deviation from Solapur's rural reference baseline. |
| `surface_observations` | `ndvi` | `DECIMAL(4,3)` | Index | No | None | `-1.000` to `+1.000` | Normalized Difference Vegetation Index: `(NIR - Red) / (NIR + Red)`. |
| `surface_observations` | `ndbi` | `DECIMAL(4,3)` | None | No | None | `-1.000` to `+1.000` | Normalized Difference Built-Up Index: `(SWIR - NIR) / (SWIR + NIR)`. |
| `surface_observations` | `ndwi` | `DECIMAL(4,3)` | None | No | None | `-1.000` to `+1.000` | Normalized Difference Water Index: `(Green - NIR) / (Green + NIR)`. |
| `surface_observations` | `vegetation_cover_pct` | `DECIMAL(4,1)` | None | No | None | `0.0` to `100.0` % | Seasonally dynamic fractional vegetation cover. |
| `surface_observations` | `impervious_surface_pct` | `DECIMAL(4,1)` | None | No | None | `0.0` to `100.0` % | Seasonally monitored artificial impervious surface area fraction. |
| `surface_observations` | `building_density_index` | `DECIMAL(3,2)` | None | No | None | `0.00` to `1.00` | Localized building compactness index. |
| `surface_observations` | `road_density_km_per_km2` | `DECIMAL(4,1)` | None | No | None | `≥ 0.0` km/km² | Road network density within sensor catchment zone. |
| `surface_observations` | `tree_canopy_cover_pct` | `DECIMAL(4,1)` | None | No | None | `0.0` to `100.0` % | Seasonally adjusted tree canopy foliage coverage. |
| `surface_observations` | `shade_availability_pct` | `DECIMAL(4,1)` | None | No | None | `0.0` to `100.0` % | Calculated shade coverage from buildings and trees at observation hour. |
| `surface_observations` | `surface_albedo` | `DECIMAL(3,2)` | None | No | None | `0.00` to `1.00` | Spectrally integrated surface solar reflectance coefficient. |

---

## 5. Table: `heat_assessments` (Thermal Risk Evaluation Fact Table)
- **Primary Key:** `record_id`
- **Foreign Keys:**  
  - `record_id` $\rightarrow$ `weather_observations(record_id)` (`ON DELETE CASCADE ON UPDATE CASCADE`)
  - `location_id` $\rightarrow$ `locations(location_id)` (`ON DELETE CASCADE ON UPDATE CASCADE`)
- **Total Rows:** 150,000
- **Purpose:** Public health evaluation of Urban Heat Island (UHI) intensity, exposure indices, and risk alert categories.

| Table | Column | Data Type | Key | Null Allowed | Default | Valid Range / Units | Description |
|---|---|---|---|---|---|---|---|
| `heat_assessments` | `record_id` | `VARCHAR(30)` | **PK, FK** | No | None | FK to `weather` | Foreign key referencing observation event. |
| `heat_assessments` | `location_id` | `VARCHAR(20)` | **FK, Index**| No | None | FK to `locations` | Monitoring station identifier. |
| `heat_assessments` | `observation_datetime` | `DATETIME` | None | No | None | Standard Datetime | Observation timestamp. |
| `heat_assessments` | `urban_heat_island_intensity_c`| `DECIMAL(4,2)` | Index | No | None | `-5.00` to `+12.00` °C | Measured thermal differential between urban site and rural baseline station. |
| `heat_assessments` | `pedestrian_activity_index` | `DECIMAL(4,1)` | None | No | None | `0.0` to `100.0` | Relative pedestrian volume index exposed to ambient solar conditions. |
| `heat_assessments` | `traffic_intensity_index` | `DECIMAL(4,1)` | None | No | None | `0.0` to `100.0` | Vehicular traffic density index contributing to anthropogenic waste heat. |
| `heat_assessments` | `built_up_intensity_index` | `DECIMAL(4,1)` | None | No | None | `0.0` to `100.0` | Urban canyon compactness and structural heat trapping factor. |
| `heat_assessments` | `heat_exposure_index` | `DECIMAL(4,1)` | Index | No | None | `0.0` to `100.0` | Composite human heat exposure score combining temperature and humidity. |
| `heat_assessments` | `vulnerable_population_index` | `DECIMAL(4,1)` | None | No | None | `0.0` to `100.0` | Social demographic vulnerability index (elderly and low-income density). |
| `heat_assessments` | `heat_risk_category` | `VARCHAR(20)` | Index | No | None | `'Low'`, `'Moderate'`, `'High'`, `'Very High'` | Standardized public health risk classification tier for emergency heat advisories. |

---

## 6. Table: `interventions` (Cooling Decision Planning Fact Table)
- **Primary Key:** `record_id`
- **Foreign Keys:**  
  - `record_id` $\rightarrow$ `weather_observations(record_id)` (`ON DELETE CASCADE ON UPDATE CASCADE`)
  - `location_id` $\rightarrow$ `locations(location_id)` (`ON DELETE CASCADE ON UPDATE CASCADE`)
- **Total Rows:** 150,000
- **Purpose:** Multi-Criteria Decision Making (MCDM) prioritization scores, cooling deficit indices, and actionable urban planning interventions.

| Table | Column | Data Type | Key | Null Allowed | Default | Valid Range / Units | Description |
|---|---|---|---|---|---|---|---|
| `interventions` | `record_id` | `VARCHAR(30)` | **PK, FK** | No | None | FK to `weather` | Foreign key referencing observation event. |
| `interventions` | `location_id` | `VARCHAR(20)` | **FK, Index**| No | None | FK to `locations` | Monitoring station identifier. |
| `interventions` | `observation_datetime` | `DATETIME` | None | No | None | Standard Datetime | Observation timestamp. |
| `interventions` | `shade_gap_index` | `DECIMAL(4,1)` | None | No | None | `0.0` to `100.0` | Deficit in required public shade scaled by pedestrian traffic volume. |
| `interventions` | `green_cover_deficit_pct` | `DECIMAL(4,1)` | None | No | None | `0.0` to `100.0` % | Shortfall percentage below municipal target canopy cover benchmark (35%). |
| `interventions` | `cooling_priority_score` | `DECIMAL(4,1)` | Index | No | None | `0.0` to `100.0` | Composite Multi-Criteria Decision Making (MCDM) priority ranking score. |
| `interventions` | `recommended_intervention` | `VARCHAR(120)` | Index | No | None | 8 Tailored Actions | Recommended municipal cooling intervention (e.g., Cool Roofs, Urban Forestry). |
| `interventions` | `estimated_cooling_potential_c`| `DECIMAL(4,2)` | None | No | None | `0.50` to `5.00` °C | Scientifically modeled ambient/surface cooling reduction if intervention is deployed. |
