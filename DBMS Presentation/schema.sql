-- ============================================================================
-- HEATSHIELD: URBAN HEAT ISLAND & COOLING INTELLIGENCE RELATIONAL DATABASE
-- Academic Course: Database Management Systems (SC2110) | Total Marks: 20
-- Academic Institution: MIT Vishwaprayag University (MIT-VPU), Solapur
-- Team: TF-141 | Backend & Database Lead: Bhavin Shankur (SCFU425014)
-- Target Dialect: MySQL 8.0+ / 9.x (InnoDB Storage Engine)
-- Normalization Standard: Boyce-Codd Normal Form (BCNF) / Third Normal Form (3NF)
-- ============================================================================

-- Disable foreign key checks temporarily during schema deployment
SET FOREIGN_KEY_CHECKS = 0;
SET SQL_MODE = 'STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION';

-- ----------------------------------------------------------------------------
-- DATABASE CREATION
-- ----------------------------------------------------------------------------
CREATE DATABASE IF NOT EXISTS heatshield_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE heatshield_db;

-- Drop existing tables in reverse dependency order if resetting
DROP TABLE IF EXISTS interventions;
DROP TABLE IF EXISTS heat_assessments;
DROP TABLE IF EXISTS surface_observations;
DROP TABLE IF EXISTS weather_observations;
DROP TABLE IF EXISTS land_cover;
DROP TABLE IF EXISTS locations;
DROP TABLE IF EXISTS heatshield_master;

-- ============================================================================
-- PART 1: OPTIONAL MASTER STAGING TABLE (ETL / DIRECT IMPORT COMPATIBILITY)
-- ============================================================================
CREATE TABLE IF NOT EXISTS heatshield_master (
    record_id VARCHAR(30) PRIMARY KEY,
    location_id VARCHAR(20) NOT NULL,
    observation_datetime DATETIME NOT NULL,
    observation_date DATE NOT NULL,
    year SMALLINT NOT NULL,
    month TINYINT NOT NULL,
    day TINYINT NOT NULL,
    season VARCHAR(20) NOT NULL,
    data_source_type VARCHAR(50) NOT NULL DEFAULT 'Synthetic simulation',
    is_synthetic BOOLEAN NOT NULL DEFAULT TRUE,

    city VARCHAR(50) NOT NULL DEFAULT 'Solapur',
    state VARCHAR(50) NOT NULL DEFAULT 'Maharashtra',
    country VARCHAR(50) NOT NULL DEFAULT 'India',
    latitude DECIMAL(9, 6) NOT NULL,
    longitude DECIMAL(9, 6) NOT NULL,
    location_name VARCHAR(120) NOT NULL,
    zone_type VARCHAR(30) NOT NULL,
    elevation_m SMALLINT NOT NULL,
    population_density_per_km2 INT NOT NULL,
    distance_to_green_space_m INT NOT NULL,

    air_temperature_c DECIMAL(5, 2) NOT NULL,
    max_air_temperature_c DECIMAL(5, 2) NOT NULL,
    min_air_temperature_c DECIMAL(5, 2) NOT NULL,
    relative_humidity_pct DECIMAL(4, 1) NOT NULL,
    wind_speed_mps DECIMAL(4, 2) NOT NULL,
    wind_direction_deg DECIMAL(4, 1) NOT NULL,
    solar_radiation_w_m2 DECIMAL(6, 1) NOT NULL,
    precipitation_mm DECIMAL(5, 1) NOT NULL,
    cloud_cover_pct DECIMAL(4, 1) NOT NULL,
    atmospheric_pressure_hpa DECIMAL(6, 1) NOT NULL,

    land_surface_temperature_c DECIMAL(5, 2) NOT NULL,
    surface_temperature_anomaly_c DECIMAL(5, 2) NOT NULL,
    ndvi DECIMAL(4, 3) NOT NULL,
    ndbi DECIMAL(4, 3) NOT NULL,
    ndwi DECIMAL(4, 3) NOT NULL,
    vegetation_cover_pct DECIMAL(4, 1) NOT NULL,
    impervious_surface_pct DECIMAL(4, 1) NOT NULL,
    building_density_index DECIMAL(3, 2) NOT NULL,
    road_density_km_per_km2 DECIMAL(4, 1) NOT NULL,
    tree_canopy_cover_pct DECIMAL(4, 1) NOT NULL,
    shade_availability_pct DECIMAL(4, 1) NOT NULL,
    surface_albedo DECIMAL(3, 2) NOT NULL,
    distance_to_water_m INT NOT NULL,

    pedestrian_activity_index DECIMAL(4, 1) NOT NULL,
    traffic_intensity_index DECIMAL(4, 1) NOT NULL,
    built_up_intensity_index DECIMAL(4, 1) NOT NULL,
    heat_exposure_index DECIMAL(4, 1) NOT NULL,
    vulnerable_population_index DECIMAL(4, 1) NOT NULL,
    cooling_infrastructure_present BOOLEAN NOT NULL,
    cooling_infrastructure_type VARCHAR(50) NULL DEFAULT NULL,

    urban_heat_island_intensity_c DECIMAL(4, 2) NOT NULL,
    heat_risk_category VARCHAR(20) NOT NULL,
    shade_gap_index DECIMAL(4, 1) NOT NULL,
    green_cover_deficit_pct DECIMAL(4, 1) NOT NULL,
    cooling_priority_score DECIMAL(4, 1) NOT NULL,
    recommended_intervention VARCHAR(120) NOT NULL,
    estimated_cooling_potential_c DECIMAL(4, 2) NOT NULL,

    INDEX idx_staging_loc (location_id),
    INDEX idx_staging_time (observation_datetime)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ============================================================================
-- PART 2: 3NF / BCNF NORMALIZED RELATIONAL MODEL (6 TABLES)
-- ============================================================================

-- ----------------------------------------------------------------------------
-- TABLE 1: locations (Geospatial Station Dimension)
-- Business Role: Stable microclimate monitoring stations across Solapur.
-- Total Cardinality: 100 Rows
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS locations (
    location_id VARCHAR(20) NOT NULL,
    location_name VARCHAR(120) NOT NULL,
    zone_type VARCHAR(30) NOT NULL,
    city VARCHAR(50) NOT NULL DEFAULT 'Solapur',
    state VARCHAR(50) NOT NULL DEFAULT 'Maharashtra',
    country VARCHAR(50) NOT NULL DEFAULT 'India',
    latitude DECIMAL(9, 6) NOT NULL,
    longitude DECIMAL(9, 6) NOT NULL,
    elevation_m SMALLINT NOT NULL,
    population_density_per_km2 INT NOT NULL,
    distance_to_green_space_m INT NOT NULL,
    distance_to_water_m INT NOT NULL,
    cooling_infrastructure_present BOOLEAN NOT NULL,
    cooling_infrastructure_type VARCHAR(50) NULL DEFAULT NULL,
    vulnerable_population_index DECIMAL(4, 1) NOT NULL,

    -- Constraints
    CONSTRAINT pk_locations PRIMARY KEY (location_id),
    CONSTRAINT uq_locations_name UNIQUE (location_name),
    CONSTRAINT chk_loc_lat CHECK (latitude BETWEEN 17.500000 AND 17.850000),
    CONSTRAINT chk_loc_lon CHECK (longitude BETWEEN 75.750000 AND 76.100000),
    CONSTRAINT chk_loc_elevation CHECK (elevation_m BETWEEN 300 AND 800),
    CONSTRAINT chk_loc_pop_density CHECK (population_density_per_km2 >= 0),
    CONSTRAINT chk_loc_dist_green CHECK (distance_to_green_space_m >= 0),
    CONSTRAINT chk_loc_dist_water CHECK (distance_to_water_m >= 0),
    CONSTRAINT chk_loc_vuln_idx CHECK (vulnerable_population_index BETWEEN 0.0 AND 100.0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE INDEX idx_locations_zone ON locations (zone_type);
CREATE INDEX idx_locations_coords ON locations (latitude, longitude);


-- ----------------------------------------------------------------------------
-- TABLE 2: land_cover (Morphological & Biophysical Baseline Dimension)
-- Business Role: Fixed land cover, canopy, albedo, and road density per site.
-- Total Cardinality: 100 Rows
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS land_cover (
    location_id VARCHAR(20) NOT NULL,
    zone_type VARCHAR(30) NOT NULL,
    base_vegetation_cover_pct DECIMAL(4, 1) NOT NULL,
    base_impervious_surface_pct DECIMAL(4, 1) NOT NULL,
    base_building_density_index DECIMAL(3, 2) NOT NULL,
    base_road_density_km_per_km2 DECIMAL(4, 1) NOT NULL,
    base_tree_canopy_cover_pct DECIMAL(4, 1) NOT NULL,
    surface_albedo DECIMAL(3, 2) NOT NULL,

    -- Constraints
    CONSTRAINT pk_land_cover PRIMARY KEY (location_id),
    CONSTRAINT fk_landcover_location FOREIGN KEY (location_id) 
        REFERENCES locations (location_id) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT chk_lc_veg CHECK (base_vegetation_cover_pct BETWEEN 0.0 AND 100.0),
    CONSTRAINT chk_lc_imp CHECK (base_impervious_surface_pct BETWEEN 0.0 AND 100.0),
    CONSTRAINT chk_lc_bldg CHECK (base_building_density_index BETWEEN 0.00 AND 1.00),
    CONSTRAINT chk_lc_road CHECK (base_road_density_km_per_km2 >= 0.0),
    CONSTRAINT chk_lc_tree CHECK (base_tree_canopy_cover_pct BETWEEN 0.0 AND 100.0),
    CONSTRAINT chk_lc_albedo CHECK (surface_albedo BETWEEN 0.00 AND 1.00)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE INDEX idx_landcover_zone ON land_cover (zone_type);


-- ----------------------------------------------------------------------------
-- TABLE 3: weather_observations (Meteorological Time-Series Fact Table)
-- Business Role: Ambient air temperature, humidity, wind, and radiation dynamics.
-- Total Cardinality: 150,000 Rows
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS weather_observations (
    record_id VARCHAR(30) NOT NULL,
    location_id VARCHAR(20) NOT NULL,
    observation_datetime DATETIME NOT NULL,
    observation_date DATE NOT NULL,
    year SMALLINT NOT NULL,
    month TINYINT NOT NULL,
    day TINYINT NOT NULL,
    season VARCHAR(20) NOT NULL,
    air_temperature_c DECIMAL(5, 2) NOT NULL,
    max_air_temperature_c DECIMAL(5, 2) NOT NULL,
    min_air_temperature_c DECIMAL(5, 2) NOT NULL,
    relative_humidity_pct DECIMAL(4, 1) NOT NULL,
    wind_speed_mps DECIMAL(4, 2) NOT NULL,
    wind_direction_deg DECIMAL(4, 1) NOT NULL,
    solar_radiation_w_m2 DECIMAL(6, 1) NOT NULL,
    precipitation_mm DECIMAL(5, 1) NOT NULL,
    cloud_cover_pct DECIMAL(4, 1) NOT NULL,
    atmospheric_pressure_hpa DECIMAL(6, 1) NOT NULL,

    -- Constraints
    CONSTRAINT pk_weather PRIMARY KEY (record_id),
    CONSTRAINT fk_weather_location FOREIGN KEY (location_id) 
        REFERENCES locations (location_id) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT uq_weather_station_time UNIQUE (location_id, observation_datetime),
    CONSTRAINT chk_weather_rh CHECK (relative_humidity_pct BETWEEN 0.0 AND 100.0),
    CONSTRAINT chk_weather_cloud CHECK (cloud_cover_pct BETWEEN 0.0 AND 100.0),
    CONSTRAINT chk_weather_wind CHECK (wind_speed_mps >= 0.0),
    CONSTRAINT chk_weather_solar CHECK (solar_radiation_w_m2 >= 0.0),
    CONSTRAINT chk_weather_precip CHECK (precipitation_mm >= 0.0),
    CONSTRAINT chk_weather_temp_hierarchy CHECK (
        min_air_temperature_c <= air_temperature_c AND 
        air_temperature_c <= max_air_temperature_c
    ),
    CONSTRAINT chk_weather_season CHECK (season IN ('Summer', 'Monsoon', 'Post-Monsoon', 'Winter'))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE INDEX idx_weather_loc_time ON weather_observations (location_id, observation_datetime);
CREATE INDEX idx_weather_date ON weather_observations (observation_date);
CREATE INDEX idx_weather_season ON weather_observations (season);
CREATE INDEX idx_weather_temp ON weather_observations (air_temperature_c);


-- ----------------------------------------------------------------------------
-- TABLE 4: surface_observations (Satellite Remote Sensing & Spectral Fact Table)
-- Business Role: Radiative Land Surface Temperature (LST), NDVI, NDBI, NDWI.
-- Total Cardinality: 150,000 Rows
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS surface_observations (
    record_id VARCHAR(30) NOT NULL,
    location_id VARCHAR(20) NOT NULL,
    observation_datetime DATETIME NOT NULL,
    land_surface_temperature_c DECIMAL(5, 2) NOT NULL,
    surface_temperature_anomaly_c DECIMAL(5, 2) NOT NULL,
    ndvi DECIMAL(4, 3) NOT NULL,
    ndbi DECIMAL(4, 3) NOT NULL,
    ndwi DECIMAL(4, 3) NOT NULL,
    vegetation_cover_pct DECIMAL(4, 1) NOT NULL,
    impervious_surface_pct DECIMAL(4, 1) NOT NULL,
    building_density_index DECIMAL(3, 2) NOT NULL,
    road_density_km_per_km2 DECIMAL(4, 1) NOT NULL,
    tree_canopy_cover_pct DECIMAL(4, 1) NOT NULL,
    shade_availability_pct DECIMAL(4, 1) NOT NULL,
    surface_albedo DECIMAL(3, 2) NOT NULL,

    -- Constraints
    CONSTRAINT pk_surface PRIMARY KEY (record_id),
    CONSTRAINT fk_surface_location FOREIGN KEY (location_id) 
        REFERENCES locations (location_id) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_surface_record FOREIGN KEY (record_id) 
        REFERENCES weather_observations (record_id) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT chk_surface_ndvi CHECK (ndvi BETWEEN -1.000 AND 1.000),
    CONSTRAINT chk_surface_ndbi CHECK (ndbi BETWEEN -1.000 AND 1.000),
    CONSTRAINT chk_surface_ndwi CHECK (ndwi BETWEEN -1.000 AND 1.000),
    CONSTRAINT chk_surface_veg CHECK (vegetation_cover_pct BETWEEN 0.0 AND 100.0),
    CONSTRAINT chk_surface_imp CHECK (impervious_surface_pct BETWEEN 0.0 AND 100.0),
    CONSTRAINT chk_surface_shade CHECK (shade_availability_pct BETWEEN 0.0 AND 100.0),
    CONSTRAINT chk_surface_albedo CHECK (surface_albedo BETWEEN 0.00 AND 1.00)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE INDEX idx_surface_loc_time ON surface_observations (location_id, observation_datetime);
CREATE INDEX idx_surface_lst ON surface_observations (land_surface_temperature_c);
CREATE INDEX idx_surface_ndvi ON surface_observations (ndvi);


-- ----------------------------------------------------------------------------
-- TABLE 5: heat_assessments (Public Health Exposure & Thermal Risk Fact Table)
-- Business Role: Urban Heat Island (UHI) intensity, Heat Exposure Index, Risk Tiers.
-- Total Cardinality: 150,000 Rows
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS heat_assessments (
    record_id VARCHAR(30) NOT NULL,
    location_id VARCHAR(20) NOT NULL,
    observation_datetime DATETIME NOT NULL,
    urban_heat_island_intensity_c DECIMAL(4, 2) NOT NULL,
    pedestrian_activity_index DECIMAL(4, 1) NOT NULL,
    traffic_intensity_index DECIMAL(4, 1) NOT NULL,
    built_up_intensity_index DECIMAL(4, 1) NOT NULL,
    heat_exposure_index DECIMAL(4, 1) NOT NULL,
    vulnerable_population_index DECIMAL(4, 1) NOT NULL,
    heat_risk_category VARCHAR(20) NOT NULL,

    -- Constraints
    CONSTRAINT pk_heat_assessments PRIMARY KEY (record_id),
    CONSTRAINT fk_assess_location FOREIGN KEY (location_id) 
        REFERENCES locations (location_id) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_assess_record FOREIGN KEY (record_id) 
        REFERENCES weather_observations (record_id) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT chk_assess_risk CHECK (heat_risk_category IN ('Low', 'Moderate', 'High', 'Very High')),
    CONSTRAINT chk_assess_hei CHECK (heat_exposure_index BETWEEN 0.0 AND 100.0),
    CONSTRAINT chk_assess_vuln CHECK (vulnerable_population_index BETWEEN 0.0 AND 100.0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE INDEX idx_assess_risk ON heat_assessments (heat_risk_category);
CREATE INDEX idx_assess_uhi ON heat_assessments (urban_heat_island_intensity_c);
CREATE INDEX idx_assess_hei ON heat_assessments (heat_exposure_index);


-- ----------------------------------------------------------------------------
-- TABLE 6: interventions (Cooling Priority & Urban Planning Fact Table)
-- Business Role: Multi-Criteria Decision Making (MCDM) Cooling Score & Interventions.
-- Total Cardinality: 150,000 Rows
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS interventions (
    record_id VARCHAR(30) NOT NULL,
    location_id VARCHAR(20) NOT NULL,
    observation_datetime DATETIME NOT NULL,
    shade_gap_index DECIMAL(4, 1) NOT NULL,
    green_cover_deficit_pct DECIMAL(4, 1) NOT NULL,
    cooling_priority_score DECIMAL(4, 1) NOT NULL,
    recommended_intervention VARCHAR(120) NOT NULL,
    estimated_cooling_potential_c DECIMAL(4, 2) NOT NULL,

    -- Constraints
    CONSTRAINT pk_interventions PRIMARY KEY (record_id),
    CONSTRAINT fk_interv_location FOREIGN KEY (location_id) 
        REFERENCES locations (location_id) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT fk_interv_record FOREIGN KEY (record_id) 
        REFERENCES weather_observations (record_id) 
        ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT chk_interv_cps CHECK (cooling_priority_score BETWEEN 0.0 AND 100.0),
    CONSTRAINT chk_interv_gap CHECK (shade_gap_index BETWEEN 0.0 AND 100.0),
    CONSTRAINT chk_interv_deficit CHECK (green_cover_deficit_pct BETWEEN 0.0 AND 100.0),
    CONSTRAINT chk_interv_cool_pot CHECK (estimated_cooling_potential_c >= 0.00)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE INDEX idx_interv_score ON interventions (cooling_priority_score);
CREATE INDEX idx_interv_action ON interventions (recommended_intervention);

-- Re-enable foreign key checks
SET FOREIGN_KEY_CHECKS = 1;

-- ============================================================================
-- END OF SCHEMA DEFINITION
-- ============================================================================
