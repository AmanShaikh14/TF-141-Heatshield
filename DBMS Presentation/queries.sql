-- ============================================================================
-- HEATSHIELD: COMPREHENSIVE DBMS DEMONSTRATION & VIVA QUERY SUITE
-- Academic Course: Database Management Systems (SC2110) | Total Marks: 20
-- Academic Institution: MIT Vishwaprayag University (MIT-VPU), Solapur
-- Team: TF-141 | Backend & Database Lead: Bhavin Shankur (SCFU425014)
-- Target Dialect: MySQL 8.0+ / 9.x | Database: heatshield_db
-- Total Queries: 28 Categorized Queries across 8 Technical Categories
-- ============================================================================

USE heatshield_db;

-- ============================================================================
-- CATEGORY 1: BASIC SELECT OPERATIONS (PROJECTIONS, FILTERING & SORTING)
-- ============================================================================

-- ----------------------------------------------------------------------------
-- QUERY 1: Station Spatial Inventory
-- Topic: Basic Table Projection & Ordering
-- Explanation: Retrieves all monitoring stations in Solapur with their geographic
--              coordinates, elevation, and population density, ordered by station ID.
-- Expected Result: Tabular rows containing 10 station records.
-- ----------------------------------------------------------------------------
SELECT 
    location_id, 
    location_name, 
    zone_type, 
    latitude, 
    longitude, 
    elevation_m, 
    population_density_per_km2 
FROM locations 
ORDER BY location_id ASC 
LIMIT 10;


-- ----------------------------------------------------------------------------
-- QUERY 2: Meteorological Time-Series Projection
-- Topic: Projected Column Selection with Limit
-- Explanation: Extracts chronological atmospheric readings (air temperature,
--              humidity, and wind speed) for recent timestamps.
-- Expected Result: 10 rows with selected climate metrics.
-- ----------------------------------------------------------------------------
SELECT 
    record_id, 
    location_id, 
    observation_datetime, 
    air_temperature_c, 
    relative_humidity_pct, 
    wind_speed_mps 
FROM weather_observations 
ORDER BY observation_datetime DESC 
LIMIT 10;


-- ----------------------------------------------------------------------------
-- QUERY 3: Distinct Urban Zone Typology
-- Topic: DISTINCT Operator
-- Explanation: Retrieves the unique set of urban morphological classifications
--              represented across the 100 Solapur sensor sites.
-- Expected Result: 9 distinct categorical zone names.
-- ----------------------------------------------------------------------------
SELECT DISTINCT 
    zone_type 
FROM locations 
ORDER BY zone_type ASC;


-- ----------------------------------------------------------------------------
-- QUERY 4: High-Density Ward Identification
-- Topic: Predicate Filtering (WHERE clause)
-- Explanation: Filters for densely populated urban localities where population
--              density exceeds 20,000 residents per square kilometer.
-- Expected Result: List of high-density stations ordered by population density.
-- ----------------------------------------------------------------------------
SELECT 
    location_id, 
    location_name, 
    zone_type, 
    population_density_per_km2 
FROM locations 
WHERE population_density_per_km2 > 20000 
ORDER BY population_density_per_km2 DESC;


-- ============================================================================
-- CATEGORY 2: FILTERING WITH BOOLEAN & RELATIONAL OPERATORS
-- ============================================================================

-- ----------------------------------------------------------------------------
-- QUERY 5: Severe Summer Heat & Aridity Conditions
-- Topic: Compound Boolean Logic (AND, OR)
-- Explanation: Identifies critical summer observation records where air temperature
--              reached 42°C or relative humidity dropped below 20%.
-- Expected Result: Time-series rows satisfying severe microclimate criteria.
-- ----------------------------------------------------------------------------
SELECT 
    record_id, 
    location_id, 
    observation_datetime, 
    season, 
    air_temperature_c, 
    relative_humidity_pct 
FROM weather_observations 
WHERE season = 'Summer' 
  AND (air_temperature_c >= 42.0 OR relative_humidity_pct <= 20.0) 
ORDER BY air_temperature_c DESC 
LIMIT 15;


-- ----------------------------------------------------------------------------
-- QUERY 6: High Surface Reflectance (Albedo) Zoning
-- Topic: Range Filtering (BETWEEN Operator)
-- Explanation: Locates monitoring sites possessing surface albedo between 0.20
--              and 0.30 (highly reflective urban materials / light pavements).
-- Expected Result: Stations within the specified reflectance band.
-- ----------------------------------------------------------------------------
SELECT 
    location_id, 
    zone_type, 
    surface_albedo, 
    base_impervious_surface_pct 
FROM land_cover 
WHERE surface_albedo BETWEEN 0.20 AND 0.30 
ORDER BY surface_albedo DESC;


-- ----------------------------------------------------------------------------
-- QUERY 7: Critical Commercial & Industrial Ward Vulnerability
-- Topic: Set Membership (IN Operator)
-- Explanation: Filters for stations located within high-activity zones (Commercial,
--              Industrial, Transport) to evaluate demographic heat vulnerability.
-- Expected Result: Target zone records ranked by demographic vulnerability score.
-- ----------------------------------------------------------------------------
SELECT 
    location_id, 
    location_name, 
    zone_type, 
    vulnerable_population_index 
FROM locations 
WHERE zone_type IN ('Commercial', 'Industrial', 'Transport') 
ORDER BY vulnerable_population_index DESC 
LIMIT 15;


-- ----------------------------------------------------------------------------
-- QUERY 8: Existing Cooling Infrastructure Inventory
-- Topic: Pattern Matching (LIKE) and Null Validation (IS NOT NULL)
-- Explanation: Identifies localities containing 'Nagar' in their name that already
--              possess active urban cooling infrastructure assets.
-- Expected Result: Locality names matching pattern with defined infrastructure.
-- ----------------------------------------------------------------------------
SELECT 
    location_id, 
    location_name, 
    cooling_infrastructure_present, 
    cooling_infrastructure_type 
FROM locations 
WHERE location_name LIKE '%Nagar%' 
  AND cooling_infrastructure_type IS NOT NULL;


-- ============================================================================
-- CATEGORY 3: AGGREGATE FUNCTIONS (DESCRIPTIVE CLIMATE STATISTICS)
-- ============================================================================

-- ----------------------------------------------------------------------------
-- QUERY 9: Municipal Atmospheric Baseline
-- Topic: Aggregate Functions (COUNT, MIN, MAX, AVG)
-- Explanation: Computes city-wide statistical aggregates for air temperature
--              and humidity across all 150,000 meteorological records.
-- Expected Result: 1 summary row containing min, max, and mean metrics.
-- ----------------------------------------------------------------------------
SELECT 
    COUNT(*) AS total_observations, 
    MIN(air_temperature_c) AS min_air_temp, 
    MAX(air_temperature_c) AS max_air_temp, 
    ROUND(AVG(air_temperature_c), 2) AS avg_air_temp, 
    ROUND(AVG(relative_humidity_pct), 2) AS avg_humidity 
FROM weather_observations;


-- ----------------------------------------------------------------------------
-- QUERY 10: Satellite Spectral & Thermal Extremes
-- Topic: Remote Sensing Metric Aggregation
-- Explanation: Evaluates city-wide minimum, maximum, and average values for
--              Normalized Difference Vegetation Index (NDVI) and Land Surface Temp.
-- Expected Result: 1 summary row with spectral index ranges and surface temp.
-- ----------------------------------------------------------------------------
SELECT 
    MIN(ndvi) AS lowest_ndvi, 
    MAX(ndvi) AS highest_ndvi, 
    ROUND(AVG(ndvi), 3) AS mean_ndvi, 
    MIN(land_surface_temperature_c) AS min_lst, 
    MAX(land_surface_temperature_c) AS max_lst, 
    ROUND(AVG(land_surface_temperature_c), 2) AS mean_lst 
FROM surface_observations;


-- ----------------------------------------------------------------------------
-- QUERY 11: Annual Meteorological Totals & Wind Regime (Year 2024)
-- Topic: SUM and Statistical Aggregates with Filter
-- Explanation: Aggregates cumulative annual precipitation, average wind speed,
--              and peak solar radiation recorded across Solapur in 2024.
-- Expected Result: Single aggregated row for the 2024 calendar year.
-- ----------------------------------------------------------------------------
SELECT 
    ROUND(SUM(precipitation_mm), 1) AS cumulative_rainfall_mm, 
    ROUND(AVG(wind_speed_mps), 2) AS avg_wind_speed_mps, 
    ROUND(MAX(solar_radiation_w_m2), 1) AS peak_solar_radiation 
FROM weather_observations 
WHERE year = 2024;


-- ============================================================================
-- CATEGORY 4: GROUP BY AND HAVING CLAUSES (SPATIAL & SEASONAL ANALYSIS)
-- ============================================================================

-- ----------------------------------------------------------------------------
-- QUERY 12: Climatological Season Profile
-- Topic: GROUP BY Categorical Attribute
-- Explanation: Aggregates temperature, relative humidity, and solar radiation
--              across Maharashtra's four meteorological seasons.
-- Expected Result: 4 rows corresponding to Summer, Monsoon, Post-Monsoon, Winter.
-- ----------------------------------------------------------------------------
SELECT 
    season, 
    COUNT(*) AS observation_count, 
    ROUND(AVG(air_temperature_c), 2) AS avg_temp_c, 
    ROUND(AVG(relative_humidity_pct), 1) AS avg_humidity_pct, 
    ROUND(AVG(solar_radiation_w_m2), 1) AS avg_solar_rad 
FROM weather_observations 
GROUP BY season 
ORDER BY avg_temp_c DESC;


-- ----------------------------------------------------------------------------
-- QUERY 13: Morphological Zone Thermal Signature
-- Topic: Multi-Table GROUP BY Aggregation
-- Explanation: Analyzes Land Surface Temperature and vegetation percentage
--              grouped by urban morphological zone type.
-- Expected Result: 9 rows showing surface temperature variation by land-use zone.
-- ----------------------------------------------------------------------------
SELECT 
    l.zone_type, 
    COUNT(DISTINCT s.location_id) AS station_count, 
    ROUND(AVG(s.land_surface_temperature_c), 2) AS avg_surface_temp, 
    ROUND(AVG(s.vegetation_cover_pct), 1) AS avg_veg_pct, 
    ROUND(AVG(s.impervious_surface_pct), 1) AS avg_impervious_pct 
FROM surface_observations s 
JOIN locations l ON s.location_id = l.location_id 
GROUP BY l.zone_type 
ORDER BY avg_surface_temp DESC;


-- ----------------------------------------------------------------------------
-- QUERY 14: Critical Urban Heat Island Severity Zones
-- Topic: GROUP BY with HAVING Clause
-- Explanation: Identifies zone types experiencing severe average Urban Heat
--              Island (UHI) intensity exceeding 3.0°C above baseline.
-- Expected Result: Filtered zone groups with high thermal anomaly.
-- ----------------------------------------------------------------------------
SELECT 
    l.zone_type, 
    ROUND(AVG(h.urban_heat_island_intensity_c), 2) AS avg_uhi_intensity, 
    ROUND(AVG(h.heat_exposure_index), 1) AS avg_heat_exposure, 
    COUNT(*) AS total_records 
FROM heat_assessments h 
JOIN locations l ON h.location_id = l.location_id 
GROUP BY l.zone_type 
HAVING AVG(h.urban_heat_island_intensity_c) > 3.0 
ORDER BY avg_uhi_intensity DESC;


-- ----------------------------------------------------------------------------
-- QUERY 15: Stations with Chronic 'Very High' Thermal Risk
-- Topic: GROUP BY Station with HAVING Frequency Threshold
-- Explanation: Pinpoints specific monitoring stations experiencing over 200 days
--              classified in the public health 'Very High' heat risk tier.
-- Expected Result: Ranked stations exhibiting persistent extreme thermal danger.
-- ----------------------------------------------------------------------------
SELECT 
    l.location_id, 
    l.location_name, 
    l.zone_type, 
    COUNT(*) AS very_high_risk_days 
FROM heat_assessments h 
JOIN locations l ON h.location_id = l.location_id 
WHERE h.heat_risk_category = 'Very High' 
GROUP BY l.location_id, l.location_name, l.zone_type 
HAVING COUNT(*) > 200 
ORDER BY very_high_risk_days DESC 
LIMIT 10;


-- ============================================================================
-- CATEGORY 5: JOIN OPERATIONS (RELATIONAL INTEGRITY IN ACTION)
-- ============================================================================

-- ----------------------------------------------------------------------------
-- QUERY 16: Station Morphological Profile
-- Topic: INNER JOIN (1-to-1 Dimension Extension)
-- Explanation: Joins station locations with their physical land cover baseline
--              to evaluate urban imperviousness and tree canopy cover.
-- Expected Result: 10 rows showing combined station metadata and surface metrics.
-- ----------------------------------------------------------------------------
SELECT 
    l.location_id, 
    l.location_name, 
    l.zone_type, 
    lc.base_vegetation_cover_pct, 
    lc.base_impervious_surface_pct, 
    lc.surface_albedo 
FROM locations l 
INNER JOIN land_cover lc ON l.location_id = lc.location_id 
ORDER BY lc.base_impervious_surface_pct DESC 
LIMIT 10;


-- ----------------------------------------------------------------------------
-- QUERY 17: Tree Canopy Deficit in Unprotected Sites
-- Topic: LEFT JOIN with NULL / Conditional Filter
-- Explanation: Retrieves stations without active cooling infrastructure,
--              displaying their baseline tree canopy cover to prioritize planting.
-- Expected Result: Sites lacking cooling assets, sorted by lowest tree canopy.
-- ----------------------------------------------------------------------------
SELECT 
    l.location_id, 
    l.location_name, 
    l.zone_type, 
    l.cooling_infrastructure_present, 
    lc.base_tree_canopy_cover_pct 
FROM locations l 
LEFT JOIN land_cover lc ON l.location_id = lc.location_id 
WHERE l.cooling_infrastructure_present = FALSE 
ORDER BY lc.base_tree_canopy_cover_pct ASC 
LIMIT 10;


-- ----------------------------------------------------------------------------
-- QUERY 18: Surface vs. Air Temperature Delta Analysis
-- Topic: 3-Table Multi-Way JOIN
-- Explanation: Joins weather observations, remote sensing surface observations,
--              and station metadata to calculate thermal skin-air difference.
-- Expected Result: 10 rows displaying surface-air gradient for peak summer date.
-- ----------------------------------------------------------------------------
SELECT 
    w.record_id, 
    l.location_name, 
    l.zone_type, 
    w.observation_date, 
    w.air_temperature_c, 
    s.land_surface_temperature_c, 
    ROUND(s.land_surface_temperature_c - w.air_temperature_c, 2) AS surface_air_delta, 
    h.heat_risk_category 
FROM weather_observations w 
JOIN surface_observations s ON w.record_id = s.record_id 
JOIN heat_assessments h ON w.record_id = h.record_id 
JOIN locations l ON w.location_id = l.location_id 
WHERE w.observation_date = '2024-05-15' 
ORDER BY surface_air_delta DESC 
LIMIT 10;


-- ----------------------------------------------------------------------------
-- QUERY 19: Holistic Cooling Intervention Decision Dashboard
-- Topic: 4-Table Enterprise Relational JOIN
-- Explanation: Synthesizes atmospheric, surface, risk, and intervention tables
--              to justify municipal cooling actions for severe summer days.
-- Expected Result: 10 prioritized interventions with modeled cooling potentials.
-- ----------------------------------------------------------------------------
SELECT 
    l.location_name, 
    l.zone_type, 
    w.observation_date, 
    w.air_temperature_c, 
    s.land_surface_temperature_c, 
    h.urban_heat_island_intensity_c, 
    i.recommended_intervention, 
    i.cooling_priority_score, 
    i.estimated_cooling_potential_c 
FROM interventions i 
JOIN locations l ON i.location_id = l.location_id 
JOIN weather_observations w ON i.record_id = w.record_id 
JOIN surface_observations s ON i.record_id = s.record_id 
JOIN heat_assessments h ON i.record_id = h.record_id 
WHERE i.cooling_priority_score >= 85.0 
  AND w.season = 'Summer' 
ORDER BY i.cooling_priority_score DESC 
LIMIT 10;


-- ============================================================================
-- CATEGORY 6: SUBQUERIES (SCALAR, IN, AND CORRELATED)
-- ============================================================================

-- ----------------------------------------------------------------------------
-- QUERY 20: Extreme Temperature Exceedance Against City Mean
-- Topic: Scalar Subquery in WHERE & SELECT Clauses
-- Explanation: Uses scalar subqueries to compute municipal mean air temperature
--              and isolates readings exceeding the 5-year average by at least 10°C.
-- Expected Result: Records exhibiting significant positive thermal anomalies.
-- ----------------------------------------------------------------------------
SELECT 
    record_id, 
    location_id, 
    observation_datetime, 
    air_temperature_c, 
    (SELECT ROUND(AVG(air_temperature_c), 2) FROM weather_observations) AS city_wide_mean_temp, 
    ROUND(air_temperature_c - (SELECT AVG(air_temperature_c) FROM weather_observations), 2) AS anomaly_c 
FROM weather_observations 
WHERE air_temperature_c >= (SELECT AVG(air_temperature_c) + 10 FROM weather_observations) 
ORDER BY air_temperature_c DESC 
LIMIT 10;


-- ----------------------------------------------------------------------------
-- QUERY 21: High-Density Zone Membership Subquery
-- Topic: Subquery with IN Operator
-- Explanation: Finds all stations located in zone types whose average ward
--              density exceeds 15,000 residents per square kilometer.
-- Expected Result: Stations belonging to high-density morphological zones.
-- ----------------------------------------------------------------------------
SELECT 
    location_id, 
    location_name, 
    zone_type, 
    population_density_per_km2 
FROM locations 
WHERE zone_type IN (
    SELECT zone_type 
    FROM locations 
    GROUP BY zone_type 
    HAVING AVG(population_density_per_km2) > 15000
) 
ORDER BY population_density_per_km2 DESC 
LIMIT 15;


-- ----------------------------------------------------------------------------
-- QUERY 22: Identification of Stations Reaching Extreme Heatwave Thresholds
-- Topic: Correlated Subquery with EXISTS Operator
-- Explanation: Uses EXISTS to retrieve station details for locations that recorded
--              at least one extreme heatwave day (Air Temp >= 44.0°C).
-- Expected Result: Unique monitoring stations experiencing severe heatwaves.
-- ----------------------------------------------------------------------------
SELECT 
    l.location_id, 
    l.location_name, 
    l.zone_type, 
    l.vulnerable_population_index 
FROM locations l 
WHERE EXISTS (
    SELECT 1 
    FROM weather_observations w 
    WHERE w.location_id = l.location_id 
      AND w.air_temperature_c >= 44.0
) 
ORDER BY l.vulnerable_population_index DESC 
LIMIT 10;


-- ============================================================================
-- CATEGORY 7: ADVANCED SQL (CTEs, WINDOW FUNCTIONS, VIEWS, CASE)
-- ============================================================================

-- ----------------------------------------------------------------------------
-- QUERY 23: Zone-Wise Summer Thermal Ranking
-- Topic: Common Table Expression (CTE) & DENSE_RANK() Window Function
-- Explanation: Partitions summer 2024 observations by urban zone and ranks the top
--              2 hottest monitoring stations per zone using DENSE_RANK().
-- Expected Result: Ranked stations grouped by zone with relative thermal standing.
-- ----------------------------------------------------------------------------
WITH ZoneSummerThermal AS (
    SELECT 
        l.zone_type, 
        l.location_id, 
        l.location_name, 
        ROUND(AVG(w.air_temperature_c), 2) AS mean_summer_temp, 
        ROUND(AVG(s.land_surface_temperature_c), 2) AS mean_summer_lst 
    FROM weather_observations w 
    JOIN surface_observations s ON w.record_id = s.record_id 
    JOIN locations l ON w.location_id = l.location_id 
    WHERE w.year = 2024 
      AND w.season = 'Summer' 
    GROUP BY l.zone_type, l.location_id, l.location_name
),
RankedStations AS (
    SELECT 
        zone_type, 
        location_name, 
        mean_summer_temp, 
        mean_summer_lst, 
        DENSE_RANK() OVER (PARTITION BY zone_type ORDER BY mean_summer_temp DESC) AS thermal_rank_in_zone 
    FROM ZoneSummerThermal
)
SELECT 
    zone_type, 
    location_name, 
    mean_summer_temp, 
    mean_summer_lst, 
    thermal_rank_in_zone 
FROM RankedStations 
WHERE thermal_rank_in_zone <= 2 
ORDER BY zone_type, thermal_rank_in_zone;


-- ----------------------------------------------------------------------------
-- QUERY 24: Municipal Heat Vulnerability Tiering
-- Topic: Conditional Classification (CASE Statement)
-- Explanation: Assigns each station to a municipal action tier based on combined
--              population density and demographic vulnerability scores.
-- Expected Result: Stations classified into Tier 1 (Extreme), Tier 2, or Tier 3.
-- ----------------------------------------------------------------------------
SELECT 
    location_id, 
    location_name, 
    zone_type, 
    population_density_per_km2, 
    vulnerable_population_index, 
    CASE 
        WHEN population_density_per_km2 > 25000 AND vulnerable_population_index >= 70.0 
            THEN 'Tier 1 - Extreme Vulnerability' 
        WHEN population_density_per_km2 > 15000 OR vulnerable_population_index >= 50.0 
            THEN 'Tier 2 - Moderate Vulnerability' 
        ELSE 'Tier 3 - Low Vulnerability' 
    END AS municipal_priority_tier 
FROM locations 
ORDER BY population_density_per_km2 DESC 
LIMIT 12;


-- ----------------------------------------------------------------------------
-- QUERY 25: Public Health Heat Warning Operational View
-- Topic: Relational View Creation & Querying
-- Explanation: Creates an analytical view synthesizing operational metrics
--              for municipal dashboards, then queries active high-risk records.
-- Expected Result: View creation statement followed by sample view rows.
-- ----------------------------------------------------------------------------
CREATE OR REPLACE VIEW v_heat_health_dashboard AS 
SELECT 
    w.record_id, 
    l.location_name, 
    l.zone_type, 
    w.observation_date, 
    w.season, 
    w.air_temperature_c, 
    s.land_surface_temperature_c, 
    h.urban_heat_island_intensity_c, 
    h.heat_risk_category, 
    i.recommended_intervention, 
    i.cooling_priority_score 
FROM weather_observations w 
JOIN surface_observations s ON w.record_id = s.record_id 
JOIN heat_assessments h ON w.record_id = h.record_id 
JOIN interventions i ON w.record_id = i.record_id 
JOIN locations l ON w.location_id = l.location_id;

SELECT * 
FROM v_heat_health_dashboard 
WHERE observation_date = '2025-05-20' 
  AND heat_risk_category = 'Very High' 
LIMIT 10;


-- ============================================================================
-- CATEGORY 8: HEATSHIELD DOMAIN-SPECIFIC DEMONSTRATION QUERIES
-- ============================================================================

-- ----------------------------------------------------------------------------
-- QUERY 26: Top 10 Urgent Municipal Cooling Hotspots
-- Topic: Multi-Criteria Decision Making (MCDM) Intervention Prioritization
-- Explanation: Identifies the 10 most critical urban hotspots requiring immediate
--              cooling action based on high Cooling Priority Score (>= 70) and shade gap.
-- Expected Result: Top 10 prioritized locations with recommended interventions.
-- ----------------------------------------------------------------------------
SELECT 
    l.location_id, 
    l.location_name, 
    l.zone_type, 
    l.population_density_per_km2, 
    ROUND(AVG(i.cooling_priority_score), 1) AS avg_cooling_priority, 
    ROUND(AVG(i.shade_gap_index), 1) AS avg_shade_gap, 
    ROUND(AVG(i.green_cover_deficit_pct), 1) AS avg_green_deficit, 
    i.recommended_intervention, 
    ROUND(AVG(i.estimated_cooling_potential_c), 2) AS potential_cooling_c 
FROM interventions i 
JOIN locations l ON i.location_id = l.location_id 
GROUP BY l.location_id, l.location_name, l.zone_type, l.population_density_per_km2, i.recommended_intervention 
HAVING AVG(i.cooling_priority_score) >= 70.0 
ORDER BY avg_cooling_priority DESC 
LIMIT 10;


-- ----------------------------------------------------------------------------
-- QUERY 27: Biophysical Cooling Efficiency: Albedo vs. Vegetative Canopy
-- Topic: Cross-Tabular Environmental Analysis
-- Explanation: Analyzes how combinations of high vs. low surface albedo and tree
--              canopy density influence radiative Land Surface Temperature (LST).
-- Expected Result: 4 matrix quadrants showing empirical cooling effects of canopy and albedo.
-- ----------------------------------------------------------------------------
SELECT 
    CASE 
        WHEN lc.surface_albedo >= 0.20 THEN 'High Albedo (>= 0.20)' 
        ELSE 'Low Albedo (< 0.20)' 
    END AS albedo_class, 
    CASE 
        WHEN lc.base_tree_canopy_cover_pct >= 20.0 THEN 'Dense Canopy (>= 20%)' 
        ELSE 'Sparse Canopy (< 20%)' 
    END AS canopy_class, 
    COUNT(*) AS record_count, 
    ROUND(AVG(s.land_surface_temperature_c), 2) AS mean_surface_temp, 
    ROUND(AVG(w.air_temperature_c), 2) AS mean_air_temp, 
    ROUND(AVG(h.urban_heat_island_intensity_c), 2) AS mean_uhi_intensity 
FROM land_cover lc 
JOIN surface_observations s ON lc.location_id = s.location_id 
JOIN weather_observations w ON s.record_id = w.record_id 
JOIN heat_assessments h ON s.record_id = h.record_id 
WHERE w.season = 'Summer' 
GROUP BY 1, 2 
ORDER BY mean_surface_temp ASC;


-- ----------------------------------------------------------------------------
-- QUERY 28: 5-Year Climatological Heatwave Progression (2021-2025)
-- Topic: Multi-Year Longitudinal Heat Trend Analysis
-- Explanation: Evaluates annual temperature trajectories, absolute peaks, and the
--              annual count of severe heat hours (>= 40°C and >= 43°C).
-- Expected Result: 5 rows tracking annual warming dynamics and threshold exceedances.
-- ----------------------------------------------------------------------------
SELECT 
    year, 
    COUNT(*) AS total_annual_readings, 
    ROUND(AVG(air_temperature_c), 2) AS annual_mean_temp, 
    ROUND(MAX(air_temperature_c), 2) AS annual_absolute_max_temp, 
    SUM(CASE WHEN air_temperature_c >= 40.0 THEN 1 ELSE 0 END) AS extreme_heat_hours_ge_40c, 
    SUM(CASE WHEN air_temperature_c >= 43.0 THEN 1 ELSE 0 END) AS severe_heatwave_hours_ge_43c 
FROM weather_observations 
GROUP BY year 
ORDER BY year ASC;

-- ============================================================================
-- END OF QUERY SUITE (28 VERIFIED QUERIES)
-- ============================================================================
