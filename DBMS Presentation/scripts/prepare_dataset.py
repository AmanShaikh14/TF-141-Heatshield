#!/usr/bin/env python3
"""
===============================================================================
HeatShield: Database Management Systems (SC2110) - Academic Project (TF-141)
Script: prepare_dataset.py
Purpose:
  1. Load and validate the 57-column raw synthetic master dataset.
  2. Perform 3NF relational normalization into 6 distinct relational tables:
     - locations (100 rows)
     - land_cover (100 rows)
     - weather_observations (150,000 rows)
     - surface_observations (150,000 rows)
     - heat_assessments (150,000 rows)
     - interventions (150,000 rows)
  3. Export clean, normalized CSV files for database loading.
  4. Optionally generate SQL batch INSERT scripts for direct execution.
===============================================================================
"""

import os
import sys
import argparse
import pandas as pd
import numpy as np

def resolve_paths(custom_source=None, custom_output=None):
    """Resolve file paths relative to script location or command arguments."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(script_dir, "..", ".."))
    dbms_presentation_dir = os.path.abspath(os.path.join(script_dir, ".."))

    # Candidate source paths
    candidates = [
        custom_source,
        os.path.join(project_root, "Datasets", "datasets", "Heat Shield Master Dataset.csv"),
        os.path.join(project_root, "Heat Shield Master Dataset(2).csv"),
        os.path.join(project_root, "Heat Shield Master Dataset.csv"),
        os.path.join(dbms_presentation_dir, "dataset", "Heat Shield Master Dataset.csv")
    ]

    source_path = None
    for cand in candidates:
        if cand and os.path.exists(cand):
            source_path = cand
            break

    if not source_path:
        raise FileNotFoundError(
            "Could not locate 'Heat Shield Master Dataset.csv'. "
            "Please provide --source /path/to/dataset.csv"
        )

    output_dir = custom_output or os.path.join(dbms_presentation_dir, "dataset")
    os.makedirs(output_dir, exist_ok=True)

    return source_path, output_dir


def prepare_datasets(source_path, output_dir, export_sql_samples=True):
    print("=" * 80)
    print("HEATSHIELD DBMS ETL: NORMALIZING 150,000 RECORDS INTO 3NF RELATIONAL MODEL")
    print(f"Source Dataset: {source_path}")
    print(f"Output Directory: {output_dir}")
    print("=" * 80)

    # 1. Load Master Dataset
    print("\n[1/7] Loading master CSV dataset into memory...")
    df = pd.read_csv(source_path)
    total_rows = len(df)
    total_cols = len(df.columns)
    print(f"  -> Successfully loaded {total_rows:,} records with {total_cols} attributes.")

    # Standardize missing cooling_infrastructure_type
    df['cooling_infrastructure_type'] = df['cooling_infrastructure_type'].fillna('None')

    # Format datetime strings to standard SQL DATETIME (YYYY-MM-DD HH:MM:SS)
    df['observation_datetime'] = pd.to_datetime(df['observation_datetime']).dt.strftime('%Y-%m-%d %H:%M:%S')
    df['observation_date'] = pd.to_datetime(df['observation_date']).dt.strftime('%Y-%m-%d')

    # -------------------------------------------------------------------------
    # 2. Extract Table 1: locations (100 rows)
    # -------------------------------------------------------------------------
    print("\n[2/7] Extracting Entity 1: 'locations' (Station Dimension)...")
    loc_cols = [
        'location_id', 'location_name', 'zone_type', 'city', 'state', 'country',
        'latitude', 'longitude', 'elevation_m', 'population_density_per_km2',
        'distance_to_green_space_m', 'distance_to_water_m',
        'cooling_infrastructure_present', 'cooling_infrastructure_type',
        'vulnerable_population_index'
    ]
    df_locations = df[loc_cols].drop_duplicates(subset=['location_id']).copy()
    df_locations.sort_values(by='location_id', inplace=True)
    loc_csv = os.path.join(output_dir, "locations.csv")
    df_locations.to_csv(loc_csv, index=False)
    print(f"  -> Extracted {len(df_locations)} unique stations. Saved to: {loc_csv}")

    # -------------------------------------------------------------------------
    # 3. Extract Table 2: land_cover (100 rows)
    # -------------------------------------------------------------------------
    print("\n[3/7] Extracting Entity 2: 'land_cover' (Morphological Baseline)...")
    # Base morphological metrics averaged across time for stable location profile
    df_land_cover = df.groupby(['location_id', 'zone_type']).agg(
        base_vegetation_cover_pct=('vegetation_cover_pct', lambda x: round(x.mean(), 1)),
        base_impervious_surface_pct=('impervious_surface_pct', lambda x: round(x.mean(), 1)),
        base_building_density_index=('building_density_index', lambda x: round(x.mean(), 2)),
        base_road_density_km_per_km2=('road_density_km_per_km2', lambda x: round(x.mean(), 1)),
        base_tree_canopy_cover_pct=('tree_canopy_cover_pct', lambda x: round(x.mean(), 1)),
        surface_albedo=('surface_albedo', lambda x: round(x.mean(), 2))
    ).reset_index()
    df_land_cover.sort_values(by='location_id', inplace=True)
    lc_csv = os.path.join(output_dir, "land_cover.csv")
    df_land_cover.to_csv(lc_csv, index=False)
    print(f"  -> Extracted {len(df_land_cover)} morphological records. Saved to: {lc_csv}")

    # -------------------------------------------------------------------------
    # 4. Extract Table 3: weather_observations (150,000 rows)
    # -------------------------------------------------------------------------
    print("\n[4/7] Extracting Entity 3: 'weather_observations' (Meteorological Fact)...")
    weather_cols = [
        'record_id', 'location_id', 'observation_datetime', 'observation_date',
        'year', 'month', 'day', 'season', 'air_temperature_c',
        'max_air_temperature_c', 'min_air_temperature_c', 'relative_humidity_pct',
        'wind_speed_mps', 'wind_direction_deg', 'solar_radiation_w_m2',
        'precipitation_mm', 'cloud_cover_pct', 'atmospheric_pressure_hpa'
    ]
    df_weather = df[weather_cols].copy()
    weather_csv = os.path.join(output_dir, "weather_observations.csv")
    df_weather.to_csv(weather_csv, index=False)
    print(f"  -> Extracted {len(df_weather):,} weather records. Saved to: {weather_csv}")

    # -------------------------------------------------------------------------
    # 5. Extract Table 4: surface_observations (150,000 rows)
    # -------------------------------------------------------------------------
    print("\n[5/7] Extracting Entity 4: 'surface_observations' (Remote Sensing Fact)...")
    surface_cols = [
        'record_id', 'location_id', 'observation_datetime',
        'land_surface_temperature_c', 'surface_temperature_anomaly_c',
        'ndvi', 'ndbi', 'ndwi', 'vegetation_cover_pct',
        'impervious_surface_pct', 'building_density_index',
        'road_density_km_per_km2', 'tree_canopy_cover_pct',
        'shade_availability_pct', 'surface_albedo'
    ]
    df_surface = df[surface_cols].copy()
    surface_csv = os.path.join(output_dir, "surface_observations.csv")
    df_surface.to_csv(surface_csv, index=False)
    print(f"  -> Extracted {len(df_surface):,} surface records. Saved to: {surface_csv}")

    # -------------------------------------------------------------------------
    # 6. Extract Table 5: heat_assessments (150,000 rows)
    # -------------------------------------------------------------------------
    print("\n[6/7] Extracting Entity 5: 'heat_assessments' (Public Health Thermal Risk)...")
    assess_cols = [
        'record_id', 'location_id', 'observation_datetime',
        'urban_heat_island_intensity_c', 'pedestrian_activity_index',
        'traffic_intensity_index', 'built_up_intensity_index',
        'heat_exposure_index', 'vulnerable_population_index',
        'heat_risk_category'
    ]
    df_assess = df[assess_cols].copy()
    assess_csv = os.path.join(output_dir, "heat_assessments.csv")
    df_assess.to_csv(assess_csv, index=False)
    print(f"  -> Extracted {len(df_assess):,} assessment records. Saved to: {assess_csv}")

    # -------------------------------------------------------------------------
    # 7. Extract Table 6: interventions (150,000 rows)
    # -------------------------------------------------------------------------
    print("\n[7/7] Extracting Entity 6: 'interventions' (Cooling Decision Planning)...")
    interv_cols = [
        'record_id', 'location_id', 'observation_datetime',
        'shade_gap_index', 'green_cover_deficit_pct',
        'cooling_priority_score', 'recommended_intervention',
        'estimated_cooling_potential_c'
    ]
    df_interv = df[interv_cols].copy()
    interv_csv = os.path.join(output_dir, "interventions.csv")
    df_interv.to_csv(interv_csv, index=False)
    print(f"  -> Extracted {len(df_interv):,} intervention records. Saved to: {interv_csv}")

    # -------------------------------------------------------------------------
    # Summary Table
    # -------------------------------------------------------------------------
    print("\n" + "=" * 80)
    print("ETL TRANSFORMATION COMPLETED SUCCESSFULLY")
    print("=" * 80)
    summary_data = [
        ("locations", len(df_locations), len(loc_cols), "location_id (PK)", "Station Dimension"),
        ("land_cover", len(df_land_cover), len(df_land_cover.columns), "location_id (PK/FK)", "Morphological Baseline"),
        ("weather_observations", len(df_weather), len(weather_cols), "record_id (PK)", "Atmospheric Fact"),
        ("surface_observations", len(df_surface), len(surface_cols), "record_id (PK/FK)", "Satellite Remote Sensing Fact"),
        ("heat_assessments", len(df_assess), len(assess_cols), "record_id (PK/FK)", "Thermal Risk Fact"),
        ("interventions", len(df_interv), len(interv_cols), "record_id (PK/FK)", "Cooling Intervention Fact"),
    ]
    print(f"{'Table Name':<24} | {'Rows':<9} | {'Cols':<6} | {'Primary Key':<20} | {'Role'}")
    print("-" * 80)
    for name, rows, cols, pk, role in summary_data:
        print(f"{name:<24} | {rows:<9,} | {cols:<6} | {pk:<20} | {role}")
    print("=" * 80)

    return {
        "locations": len(df_locations),
        "land_cover": len(df_land_cover),
        "weather_observations": len(df_weather),
        "surface_observations": len(df_surface),
        "heat_assessments": len(df_assess),
        "interventions": len(df_interv)
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Prepare HeatShield 3NF Datasets")
    parser.add_argument("--source", help="Custom path to source master CSV", default=None)
    parser.add_argument("--output", help="Custom path to output directory", default=None)
    args = parser.parse_args()

    src, out = resolve_paths(args.source, args.output)
    prepare_datasets(src, out)
