#!/usr/bin/env python3
"""
===============================================================================
HeatShield: Database Management Systems (SC2110) - Academic Project (TF-141)
Script: validate_dataset.py
Purpose:
  1. Verify table row counts and primary key uniqueness.
  2. Verify foreign key referential integrity across all 6 normalized tables.
  3. Validate domain constraints, numerical ranges, and geographic boundaries.
  4. Ensure zero illegal null values or duplicate records.
  5. Print an exhaustive academic verification audit for instructor review.
===============================================================================
"""

import os
import sys
import pandas as pd
import numpy as np

def validate_normalized_database(dataset_dir=None):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    if dataset_dir is None:
        dataset_dir = os.path.abspath(os.path.join(script_dir, "..", "dataset"))

    print("=" * 80)
    print("HEATSHIELD DBMS AUDIT: COMPREHENSIVE DATASET & INTEGRITY VALIDATION")
    print(f"Target Directory: {dataset_dir}")
    print("=" * 80)

    tables = [
        "locations",
        "land_cover",
        "weather_observations",
        "surface_observations",
        "heat_assessments",
        "interventions"
    ]

    dfs = {}
    missing_files = []

    for tbl in tables:
        path = os.path.join(dataset_dir, f"{tbl}.csv")
        if not os.path.exists(path):
            missing_files.append(f"{tbl}.csv")
        else:
            print(f"[Loading] {tbl}.csv ...")
            dfs[tbl] = pd.read_csv(path)

    if missing_files:
        print(f"\nERROR: Missing normalized CSV files: {missing_files}")
        print("Please run scripts/prepare_dataset.py first to generate the normalized tables.")
        return False

    all_passed = True
    audit_results = []

    def record_check(test_name, status, details):
        nonlocal all_passed
        if not status:
            all_passed = False
        audit_results.append((test_name, "PASS" if status else "FAIL", details))

    print("\n" + "=" * 80)
    print("STAGE 1: ROW COUNTS & PRIMARY KEY UNIQUENESS CHECKS")
    print("-" * 80)

    # 1. Locations Table
    loc_count = len(dfs["locations"])
    loc_unique = dfs["locations"]["location_id"].nunique()
    status = (loc_count == 100 and loc_unique == 100)
    record_check("locations (Row Count & PK Uniqueness)", status, f"Count: {loc_count}, Unique PKs: {loc_unique} (Expected: 100)")

    # 2. Land Cover Table
    lc_count = len(dfs["land_cover"])
    lc_unique = dfs["land_cover"]["location_id"].nunique()
    status = (lc_count == 100 and lc_unique == 100)
    record_check("land_cover (Row Count & PK Uniqueness)", status, f"Count: {lc_count}, Unique PKs: {lc_unique} (Expected: 100)")

    # 3. Weather Observations
    w_count = len(dfs["weather_observations"])
    w_unique = dfs["weather_observations"]["record_id"].nunique()
    status = (w_count == 150000 and w_unique == 150000)
    record_check("weather_observations (Row Count & PK Uniqueness)", status, f"Count: {w_count:,}, Unique PKs: {w_unique:,} (Expected: 150,000)")

    # 4. Surface Observations
    s_count = len(dfs["surface_observations"])
    s_unique = dfs["surface_observations"]["record_id"].nunique()
    status = (s_count == 150000 and s_unique == 150000)
    record_check("surface_observations (Row Count & PK Uniqueness)", status, f"Count: {s_count:,}, Unique PKs: {s_unique:,} (Expected: 150,000)")

    # 5. Heat Assessments
    a_count = len(dfs["heat_assessments"])
    a_unique = dfs["heat_assessments"]["record_id"].nunique()
    status = (a_count == 150000 and a_unique == 150000)
    record_check("heat_assessments (Row Count & PK Uniqueness)", status, f"Count: {a_count:,}, Unique PKs: {a_unique:,} (Expected: 150,000)")

    # 6. Interventions
    i_count = len(dfs["interventions"])
    i_unique = dfs["interventions"]["record_id"].nunique()
    status = (i_count == 150000 and i_unique == 150000)
    record_check("interventions (Row Count & PK Uniqueness)", status, f"Count: {i_count:,}, Unique PKs: {i_unique:,} (Expected: 150,000)")

    # 7. Composite Candidate Key Uniqueness on Weather
    comp_unique = dfs["weather_observations"].groupby(["location_id", "observation_datetime"]).ngroups
    status = (comp_unique == 150000)
    record_check("weather_observations Composite Key (location_id, datetime)", status, f"Unique Pairs: {comp_unique:,} (Expected: 150,000)")

    print("\n" + "=" * 80)
    print("STAGE 2: REFERENTIAL INTEGRITY (FOREIGN KEY AUDIT)")
    print("-" * 80)

    valid_loc_ids = set(dfs["locations"]["location_id"])
    valid_record_ids = set(dfs["weather_observations"]["record_id"])

    # FK 1: land_cover -> locations
    orphaned_lc = set(dfs["land_cover"]["location_id"]) - valid_loc_ids
    record_check("land_cover.location_id -> locations.location_id", len(orphaned_lc) == 0, f"Orphaned Records: {len(orphaned_lc)}")

    # FK 2: weather_observations -> locations
    orphaned_w_loc = set(dfs["weather_observations"]["location_id"]) - valid_loc_ids
    record_check("weather_observations.location_id -> locations.location_id", len(orphaned_w_loc) == 0, f"Orphaned Records: {len(orphaned_w_loc)}")

    # FK 3: surface_observations -> locations
    orphaned_s_loc = set(dfs["surface_observations"]["location_id"]) - valid_loc_ids
    record_check("surface_observations.location_id -> locations.location_id", len(orphaned_s_loc) == 0, f"Orphaned Records: {len(orphaned_s_loc)}")

    # FK 4: surface_observations -> weather_observations
    orphaned_s_rec = set(dfs["surface_observations"]["record_id"]) - valid_record_ids
    record_check("surface_observations.record_id -> weather.record_id", len(orphaned_s_rec) == 0, f"Orphaned Records: {len(orphaned_s_rec)}")

    # FK 5: heat_assessments -> locations
    orphaned_a_loc = set(dfs["heat_assessments"]["location_id"]) - valid_loc_ids
    record_check("heat_assessments.location_id -> locations.location_id", len(orphaned_a_loc) == 0, f"Orphaned Records: {len(orphaned_a_loc)}")

    # FK 6: heat_assessments -> weather_observations
    orphaned_a_rec = set(dfs["heat_assessments"]["record_id"]) - valid_record_ids
    record_check("heat_assessments.record_id -> weather.record_id", len(orphaned_a_rec) == 0, f"Orphaned Records: {len(orphaned_a_rec)}")

    # FK 7: interventions -> locations
    orphaned_i_loc = set(dfs["interventions"]["location_id"]) - valid_loc_ids
    record_check("interventions.location_id -> locations.location_id", len(orphaned_i_loc) == 0, f"Orphaned Records: {len(orphaned_i_loc)}")

    # FK 8: interventions -> weather_observations
    orphaned_i_rec = set(dfs["interventions"]["record_id"]) - valid_record_ids
    record_check("interventions.record_id -> weather.record_id", len(orphaned_i_rec) == 0, f"Orphaned Records: {len(orphaned_i_rec)}")

    print("\n" + "=" * 80)
    print("STAGE 3: DOMAIN CONSTRAINTS, VALUE RANGES & CONSISTENCY")
    print("-" * 80)

    # Check 1: Solapur Geographic Coordinates
    lat = dfs["locations"]["latitude"]
    lon = dfs["locations"]["longitude"]
    lat_ok = (lat >= 17.50) & (lat <= 17.85)
    lon_ok = (lon >= 75.75) & (lon <= 76.10)
    status = lat_ok.all() and lon_ok.all()
    record_check("Geographic Coordinates (Solapur Urban Bounds)", status, f"Lat Range: [{lat.min():.4f}, {lat.max():.4f}], Lon Range: [{lon.min():.4f}, {lon.max():.4f}]")

    # Check 2: Relative Humidity Range [0, 100]
    rh = dfs["weather_observations"]["relative_humidity_pct"]
    rh_ok = (rh >= 0) & (rh <= 100)
    record_check("Weather: Relative Humidity (0-100%)", rh_ok.all(), f"Min: {rh.min()}%, Max: {rh.max()}%")

    # Check 3: Temperature Consistency (min <= air <= max)
    w = dfs["weather_observations"]
    temp_hier_ok = (w["min_air_temperature_c"] <= w["air_temperature_c"]) & (w["air_temperature_c"] <= w["max_air_temperature_c"])
    violations = len(w[~temp_hier_ok])
    record_check("Weather: Temperature Hierarchy (min <= air <= max)", violations == 0, f"Violations: {violations}")

    # Check 4: NDVI Range [-1.0, 1.0]
    ndvi = dfs["surface_observations"]["ndvi"]
    ndvi_ok = (ndvi >= -1.0) & (ndvi <= 1.0)
    record_check("Surface: NDVI Spectral Index (-1 to +1)", ndvi_ok.all(), f"Min: {ndvi.min():.3f}, Max: {ndvi.max():.3f}")

    # Check 5: Albedo Range [0.0, 1.0]
    albedo = dfs["land_cover"]["surface_albedo"]
    albedo_ok = (albedo >= 0.0) & (albedo <= 1.0)
    record_check("Land Cover: Surface Albedo (0.0 to 1.0)", albedo_ok.all(), f"Min: {albedo.min():.2f}, Max: {albedo.max():.2f}")

    # Check 6: Cooling Priority Score Range [0, 100]
    cps = dfs["interventions"]["cooling_priority_score"]
    cps_ok = (cps >= 0) & (cps <= 100)
    record_check("Interventions: Cooling Priority Score (0 to 100)", cps_ok.all(), f"Min: {cps.min():.1f}, Max: {cps.max():.1f}")

    # Check 7: Heat Risk Categories Allowed Set
    allowed_categories = {"Low", "Moderate", "High", "Very High"}
    actual_cats = set(dfs["heat_assessments"]["heat_risk_category"].unique())
    record_check("Heat Assessments: Risk Tiers", actual_cats.issubset(allowed_categories), f"Categories Found: {actual_cats}")

    # Check 8: Null values in required fields (allowing conditional null for cooling_infrastructure_type when present is False)
    unexpected_nulls = {}
    for name, df in dfs.items():
        if name == "locations":
            # cooling_infrastructure_type is allowed to be null only when cooling_infrastructure_present is False
            illegal_nulls = df[df["cooling_infrastructure_present"] == True]["cooling_infrastructure_type"].isnull().sum()
            other_nulls = df.drop(columns=["cooling_infrastructure_type"]).isnull().sum().sum()
            unexpected_nulls[name] = illegal_nulls + other_nulls
        else:
            unexpected_nulls[name] = df.isnull().sum().sum()

    status = all(v == 0 for v in unexpected_nulls.values())
    record_check("Zero Illegal Nulls (Conditional NULL for Infrastructure)", status, f"Unexpected null counts: {unexpected_nulls}")

    print("\n" + "=" * 80)
    print("FINAL VALIDATION AUDIT SUMMARY")
    print("=" * 80)
    print(f"{'Verification Check / Constraint':<55} | {'Result':<6} | {'Details'}")
    print("-" * 80)
    for name, res, det in audit_results:
        print(f"{name:<55} | {res:<6} | {det}")
    print("=" * 80)

    if all_passed:
        print("\n>>> AUDIT PASSED: ALL INTEGRITY & NORMALIZATION CONSTRAINTS SATISFIED! <<<")
    else:
        print("\n>>> AUDIT FAILED: ONE OR MORE INTEGRITY CHECKS FAILED! <<<")

    return all_passed

if __name__ == "__main__":
    validate_normalized_database()
