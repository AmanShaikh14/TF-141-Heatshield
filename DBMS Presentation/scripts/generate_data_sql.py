import os
import pandas as pd

script_dir = os.path.dirname(os.path.abspath(__file__))
presentation_dir = os.path.abspath(os.path.join(script_dir, ".."))
dataset_dir = os.path.join(presentation_dir, "dataset")
out_path = os.path.join(presentation_dir, "data.sql")

df_loc = pd.read_csv(os.path.join(dataset_dir, "locations.csv"))
df_lc = pd.read_csv(os.path.join(dataset_dir, "land_cover.csv"))

lines = []
lines.append("-- ============================================================================")
lines.append("-- HEATSHIELD: COMPLETE DATASET INSERTION & POPULATION SCRIPT")
lines.append("-- Academic Course: Database Management Systems (SC2110) | Total Marks: 20")
lines.append("-- Team: TF-141 | Backend & Database: Bhavin Shankur (SCFU425014)")
lines.append("-- Target Dialect: MySQL 8.0+ / 9.x | Database: heatshield_db")
lines.append("-- ============================================================================\n")
lines.append("USE heatshield_db;\n")
lines.append("SET FOREIGN_KEY_CHECKS = 0;")
lines.append("SET AUTOCOMMIT = 0;")
lines.append("START TRANSACTION;\n")

# 1. Locations
lines.append("-- ============================================================================")
lines.append("-- PART 1: COMPLETE LOCATIONS DIMENSION INSERTION (ALL 100 STATIONS)")
lines.append("-- ============================================================================")
lines.append("INSERT INTO locations (")
lines.append("    location_id, location_name, zone_type, city, state, country,")
lines.append("    latitude, longitude, elevation_m, population_density_per_km2,")
lines.append("    distance_to_green_space_m, distance_to_water_m,")
lines.append("    cooling_infrastructure_present, cooling_infrastructure_type,")
lines.append("    vulnerable_population_index")
lines.append(") VALUES")

loc_vals = []
for _, row in df_loc.iterrows():
    infra_type = f"'{row['cooling_infrastructure_type']}'" if pd.notna(row['cooling_infrastructure_type']) and str(row['cooling_infrastructure_type']).strip() != 'None' else "NULL"
    name_escaped = str(row['location_name']).replace("'", "''")
    loc_vals.append(
        f"('{row['location_id']}', '{name_escaped}', '{row['zone_type']}', "
        f"'{row['city']}', '{row['state']}', '{row['country']}', "
        f"{row['latitude']:.6f}, {row['longitude']:.6f}, {int(row['elevation_m'])}, {int(row['population_density_per_km2'])}, "
        f"{int(row['distance_to_green_space_m'])}, {int(row['distance_to_water_m'])}, "
        f"{1 if row['cooling_infrastructure_present'] else 0}, {infra_type}, {row['vulnerable_population_index']:.1f})"
    )
lines.append(",\n".join(loc_vals) + ";\n")
lines.append("COMMIT;\n")

# 2. Land Cover
lines.append("-- ============================================================================")
lines.append("-- PART 2: COMPLETE LAND COVER BASELINE INSERTION (ALL 100 LOCATIONS)")
lines.append("-- ============================================================================")
lines.append("INSERT INTO land_cover (")
lines.append("    location_id, zone_type, base_vegetation_cover_pct,")
lines.append("    base_impervious_surface_pct, base_building_density_index,")
lines.append("    base_road_density_km_per_km2, base_tree_canopy_cover_pct,")
lines.append("    surface_albedo")
lines.append(") VALUES")

lc_vals = []
for _, row in df_lc.iterrows():
    lc_vals.append(
        f"('{row['location_id']}', '{row['zone_type']}', {row['base_vegetation_cover_pct']:.1f}, "
        f"{row['base_impervious_surface_pct']:.1f}, {row['base_building_density_index']:.2f}, "
        f"{row['base_road_density_km_per_km2']:.1f}, {row['base_tree_canopy_cover_pct']:.1f}, "
        f"{row['surface_albedo']:.2f})"
    )
lines.append(",\n".join(lc_vals) + ";\n")
lines.append("COMMIT;\n")

# 3. Fast Load commands for all 150,000 records
lines.append("-- ============================================================================")
lines.append("-- PART 3: COMPLETE FACT TABLES POPULATION (150,000 OBSERVATION RECORDS)")
lines.append("-- METHOD A: HIGH-SPEED NATIVE MYSQL LOAD DATA LOCAL INFILE")
lines.append("-- Note: Adjust relative path to dataset/ directory based on execution context.")
lines.append("-- ============================================================================\n")

lines.append("""-- 3.1: weather_observations (150,000 Records)
LOAD DATA LOCAL INFILE 'dataset/weather_observations.csv'
INTO TABLE weather_observations
FIELDS TERMINATED BY ','
ENCLOSED BY '\"'
LINES TERMINATED BY '\\n'
IGNORE 1 ROWS
(record_id, location_id, observation_datetime, observation_date, year, month, day, season, 
 air_temperature_c, max_air_temperature_c, min_air_temperature_c, relative_humidity_pct, 
 wind_speed_mps, wind_direction_deg, solar_radiation_w_m2, precipitation_mm, cloud_cover_pct, atmospheric_pressure_hpa);
COMMIT;
""")

lines.append("""-- 3.2: surface_observations (150,000 Records)
LOAD DATA LOCAL INFILE 'dataset/surface_observations.csv'
INTO TABLE surface_observations
FIELDS TERMINATED BY ','
ENCLOSED BY '\"'
LINES TERMINATED BY '\\n'
IGNORE 1 ROWS
(record_id, location_id, observation_datetime, land_surface_temperature_c, surface_temperature_anomaly_c, 
 ndvi, ndbi, ndwi, vegetation_cover_pct, impervious_surface_pct, building_density_index, 
 road_density_km_per_km2, tree_canopy_cover_pct, shade_availability_pct, surface_albedo);
COMMIT;
""")

lines.append("""-- 3.3: heat_assessments (150,000 Records)
LOAD DATA LOCAL INFILE 'dataset/heat_assessments.csv'
INTO TABLE heat_assessments
FIELDS TERMINATED BY ','
ENCLOSED BY '\"'
LINES TERMINATED BY '\\n'
IGNORE 1 ROWS
(record_id, location_id, observation_datetime, urban_heat_island_intensity_c, pedestrian_activity_index, 
 traffic_intensity_index, built_up_intensity_index, heat_exposure_index, vulnerable_population_index, heat_risk_category);
COMMIT;
""")

lines.append("""-- 3.4: interventions (150,000 Records)
LOAD DATA LOCAL INFILE 'dataset/interventions.csv'
INTO TABLE interventions
FIELDS TERMINATED BY ','
ENCLOSED BY '\"'
LINES TERMINATED BY '\\n'
IGNORE 1 ROWS
(record_id, location_id, observation_datetime, shade_gap_index, green_cover_deficit_pct, 
 cooling_priority_score, recommended_intervention, estimated_cooling_potential_c);
COMMIT;
""")

lines.append("""-- ============================================================================
-- METHOD B: STAGING TABLE INGESTION & NORMALIZATION PIPELINE
-- If importing the raw unnormalized 57-column master CSV directly into MySQL:
-- ============================================================================
-- Step B.1: Load raw master into staging table
-- LOAD DATA LOCAL INFILE 'dataset/Heat Shield Master Dataset.csv'
-- INTO TABLE heatshield_master
-- FIELDS TERMINATED BY ',' ENCLOSED BY '\"' LINES TERMINATED BY '\\n' IGNORE 1 ROWS;

-- Step B.2: Populate Normalized Fact Tables from Staging Table
-- INSERT IGNORE INTO weather_observations (
--     record_id, location_id, observation_datetime, observation_date,
--     year, month, day, season, air_temperature_c, max_air_temperature_c,
--     min_air_temperature_c, relative_humidity_pct, wind_speed_mps,
--     wind_direction_deg, solar_radiation_w_m2, precipitation_mm,
--     cloud_cover_pct, atmospheric_pressure_hpa
-- )
-- SELECT record_id, location_id, observation_datetime, observation_date,
--     year, month, day, season, air_temperature_c, max_air_temperature_c,
--     min_air_temperature_c, relative_humidity_pct, wind_speed_mps,
--     wind_direction_deg, solar_radiation_w_m2, precipitation_mm,
--     cloud_cover_pct, atmospheric_pressure_hpa
-- FROM heatshield_master;

-- ============================================================================
-- METHOD C: AUTOMATED PYTHON BATCH INGESTION (RECOMMENDED FOR WINDOWS WORKBENCH)
-- Run in your Windows PowerShell terminal:
--     python scripts/import_dataset.py
-- This executes chunked batch inserts (5,000 rows/batch) bypassing all
-- local_infile MySQL server permission or path restrictions.
-- ============================================================================

SET FOREIGN_KEY_CHECKS = 1;
""")

with open(out_path, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print(f"data.sql created successfully at: {out_path} ({os.path.getsize(out_path):,} bytes)")
