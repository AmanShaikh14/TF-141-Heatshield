#!/usr/bin/env python3
"""
HeatShield (TF-141) — EDADV Data Cleaning & Preprocessing Module
==================================================================
Beginner-friendly, reproducible Python & Pandas preprocessing script for the
Solapur synthetic urban heat dataset.

What this module does:
  1. Loads the raw Solapur synthetic heat dataset without modifying it.
  2. Displays dataset shape, column names, and initial data types.
  3. Checks missing values (and hidden missing tokens) in every column.
  4. Checks and removes duplicate rows / duplicate record IDs if present.
  5. Identifies and fixes incorrect or inconsistent data types.
  6. Handles missing values safely (imputation instead of deleting rows).
  7. Generates a Before-and-After Data Quality Summary (console + CSV/JSON).
  8. Saves the cleaned dataset into `edadv/outputs/heatshield_cleaned.csv`.

Usage (run from the repository root):
  python edadv/preprocess_dataset.py
  python edadv/preprocess_dataset.py --input "Datasets/datasets/Heat Shield Master Dataset.csv"
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

# Allow running either as `python edadv/preprocess_dataset.py` or `python -m edadv.preprocess_dataset`
REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

# Reuse canonical validation rules from the existing audit module (no duplication!)
from edadv.audit_dataset import MISSING_TOKENS, PHYSICAL_RANGES, SOLAPUR_ENVELOPE

# ---------------------------------------------------------------------------
# Expected Schema Definition (57 Columns)
# ---------------------------------------------------------------------------
DATETIME_COLUMNS = ["observation_datetime", "observation_date"]
BOOLEAN_COLUMNS = ["is_synthetic", "cooling_infrastructure_present"]
INTEGER_COLUMNS = [
    "year",
    "month",
    "day",
    "elevation_m",
    "population_density_per_km2",
    "distance_to_green_space_m",
    "distance_to_water_m",
]
FLOAT_COLUMNS = [
    "latitude",
    "longitude",
    "air_temperature_c",
    "max_air_temperature_c",
    "min_air_temperature_c",
    "relative_humidity_pct",
    "wind_speed_mps",
    "wind_direction_deg",
    "solar_radiation_w_m2",
    "precipitation_mm",
    "cloud_cover_pct",
    "atmospheric_pressure_hpa",
    "land_surface_temperature_c",
    "surface_temperature_anomaly_c",
    "ndvi",
    "ndbi",
    "ndwi",
    "vegetation_cover_pct",
    "impervious_surface_pct",
    "building_density_index",
    "road_density_km_per_km2",
    "tree_canopy_cover_pct",
    "shade_availability_pct",
    "surface_albedo",
    "pedestrian_activity_index",
    "traffic_intensity_index",
    "built_up_intensity_index",
    "heat_exposure_index",
    "vulnerable_population_index",
    "urban_heat_island_intensity_c",
    "shade_gap_index",
    "green_cover_deficit_pct",
    "cooling_priority_score",
    "estimated_cooling_potential_c",
]
TEXT_COLUMNS = [
    "record_id",
    "location_id",
    "season",
    "data_source_type",
    "city",
    "state",
    "country",
    "location_name",
    "zone_type",
    "cooling_infrastructure_type",
    "heat_risk_category",
    "recommended_intervention",
]

# Columns where literal "None" is a meaningful category (not a missing value)
LITERAL_NONE_VALID_COLUMNS = {"cooling_infrastructure_type"}


def resolve_default_dataset(root: Path) -> Path:
    """Locate the existing Solapur synthetic master CSV without modifying it."""
    candidates = [
        root / "Datasets" / "datasets" / "Heat Shield Master Dataset.csv",
        root / "Heat Shield Master Dataset(2).csv",
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    raise FileNotFoundError(
        "Could not find the Solapur master dataset. Pass --input <path/to/csv>."
    )


def compute_sha256(file_path: Path) -> str:
    """Compute SHA-256 checksum to verify the original dataset stays untouched."""
    digest = hashlib.sha256()
    with file_path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_raw_dataset(csv_path: Path) -> pd.DataFrame:
    """
    Load the raw CSV into a Pandas DataFrame.

    IMPORTANT: We pass `keep_default_na=False` so Pandas does NOT convert the
    valid category `'None'` in `cooling_infrastructure_type` (84,000 rows) into
    NaN. Real missing tokens are inspected explicitly in a dedicated step.
    """
    return pd.read_csv(csv_path, encoding="utf-8-sig", keep_default_na=False)


def expected_type_label(column: str) -> str:
    """Return the expected logical data type for a known HeatShield column."""
    if column in DATETIME_COLUMNS:
        return "datetime"
    if column in BOOLEAN_COLUMNS:
        return "boolean"
    if column in INTEGER_COLUMNS:
        return "integer"
    if column in FLOAT_COLUMNS:
        return "float"
    return "string"


def is_dtype_consistent(series: pd.Series, target: str) -> bool:
    """Check whether a Pandas Series already matches its expected logical type."""
    if target == "datetime":
        return pd.api.types.is_datetime64_any_dtype(series)
    if target == "boolean":
        return pd.api.types.is_bool_dtype(series)
    if target == "integer":
        return pd.api.types.is_integer_dtype(series)
    if target == "float":
        return pd.api.types.is_float_dtype(series)
    if target == "string":
        return pd.api.types.is_string_dtype(series) or pd.api.types.is_object_dtype(series)
    return True


def count_missing_like(series: pd.Series, column: str) -> int:
    """
    Count both actual Pandas NaNs and text missing tokens (e.g. '', 'na', 'null').
    Preserves literal 'None' when it is a documented valid category.
    """
    na_count = int(series.isna().sum())
    if pd.api.types.is_string_dtype(series) or pd.api.types.is_object_dtype(series):
        non_null = series.dropna().astype(str).str.strip().str.lower()
        tokens = set(MISSING_TOKENS)
        if column not in LITERAL_NONE_VALID_COLUMNS:
            tokens.add("none")
        token_count = int(non_null.isin(tokens).sum())
        return na_count + token_count
    return na_count


def display_overview(df: pd.DataFrame, label: str) -> None:
    """Print dataset shape, column names, and current data types."""
    print(f"\n{'=' * 72}")
    print(f"{label}")
    print(f"{'=' * 72}")
    print(f"Shape: {df.shape[0]:,} rows x {df.shape[1]} columns")
    print(f"Memory usage: {df.memory_usage(deep=True).sum() / (1024 * 1024):.2f} MB")
    print("\nColumns and Data Types:")
    for idx, (col, dtype) in enumerate(df.dtypes.items(), start=1):
        print(f"  {idx:02d}. {col:<34s} | dtype: {str(dtype)}")


def inspect_missing_and_types(df: pd.DataFrame) -> pd.DataFrame:
    """
    Inspect every column for missing values and data-type mismatches.
    Returns a per-column diagnostic DataFrame.
    """
    rows: list[dict[str, Any]] = []
    for col in df.columns:
        target = expected_type_label(col)
        actual_dtype = str(df[col].dtype)
        missing_count = count_missing_like(df[col], col)
        consistent = is_dtype_consistent(df[col], target)
        rows.append(
            {
                "column": col,
                "actual_dtype": actual_dtype,
                "expected_type": target,
                "dtype_consistent": consistent,
                "missing_count": missing_count,
                "missing_pct": round(missing_count * 100.0 / len(df), 4) if len(df) else 0.0,
            }
        )
    return pd.DataFrame(rows)


def collect_quality_snapshot(df: pd.DataFrame, audit_df: pd.DataFrame, stage: str) -> dict[str, Any]:
    """Summarize dataset quality metrics at a given stage (before or after cleaning)."""
    exact_dups = int(df.duplicated().sum())
    dup_record_ids = int(df["record_id"].duplicated().sum()) if "record_id" in df.columns else 0
    dup_station_dates = (
        int(df.duplicated(subset=["location_id", "observation_date"]).sum())
        if {"location_id", "observation_date"}.issubset(df.columns)
        else 0
    )

    # Count physical range violations using canonical bounds from edadv/audit_dataset.py
    range_violations = 0
    for col, (low, high) in PHYSICAL_RANGES.items():
        if col in df.columns:
            numeric_col = pd.to_numeric(df[col], errors="coerce")
            invalid = numeric_col.notna() & ((numeric_col < low) | (numeric_col > high))
            range_violations += int(invalid.sum())

    # Check Solapur coordinate envelope and thermal hierarchy (min <= air <= max)
    outside_envelope = 0
    if {"latitude", "longitude"}.issubset(df.columns):
        lat = pd.to_numeric(df["latitude"], errors="coerce")
        lon = pd.to_numeric(df["longitude"], errors="coerce")
        lat_lo, lat_hi = SOLAPUR_ENVELOPE["latitude"]
        lon_lo, lon_hi = SOLAPUR_ENVELOPE["longitude"]
        outside_envelope = int(((lat < lat_lo) | (lat > lat_hi) | (lon < lon_lo) | (lon > lon_hi)).sum())

    hierarchy_violations = 0
    if {"min_air_temperature_c", "air_temperature_c", "max_air_temperature_c"}.issubset(df.columns):
        tmin = pd.to_numeric(df["min_air_temperature_c"], errors="coerce")
        tair = pd.to_numeric(df["air_temperature_c"], errors="coerce")
        tmax = pd.to_numeric(df["max_air_temperature_c"], errors="coerce")
        hierarchy_violations = int(((tmin > tair) | (tair > tmax)).sum())

    total_missing = int(audit_df["missing_count"].sum())
    cols_with_missing = int((audit_df["missing_count"] > 0).sum())
    inconsistent_dtypes = int((~audit_df["dtype_consistent"]).sum())

    return {
        "stage": stage,
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "total_missing_cells": total_missing,
        "columns_with_missing": cols_with_missing,
        "exact_duplicate_rows": exact_dups,
        "duplicate_record_ids": dup_record_ids,
        "duplicate_station_date_pairs": dup_station_dates,
        "inconsistent_dtype_columns": inconsistent_dtypes,
        "physical_range_violations": range_violations,
        "outside_solapur_envelope": outside_envelope,
        "temp_hierarchy_violations": hierarchy_violations,
        "memory_mb": round(float(df.memory_usage(deep=True).sum() / (1024 * 1024)), 2),
    }


def normalize_missing_tokens_and_text(df: pd.DataFrame) -> pd.DataFrame:
    """
    Strip surrounding whitespace from text columns and convert true missing
    string tokens into np.nan without altering valid 'None' categories.
    """
    cleaned = df.copy()
    for col in cleaned.columns:
        if pd.api.types.is_string_dtype(cleaned[col]) or pd.api.types.is_object_dtype(cleaned[col]):
            series = cleaned[col].astype(str).str.strip()
            tokens = set(MISSING_TOKENS)
            if col not in LITERAL_NONE_VALID_COLUMNS:
                tokens.add("none")
            is_missing_token = series.str.lower().isin(tokens)
            cleaned[col] = series.where(~is_missing_token, other=np.nan)
    return cleaned


def remove_duplicate_records(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """
    Detect and remove exact duplicate rows and duplicate `record_id` keys.
    Resets the DataFrame index cleanly after removal.
    """
    before_rows = len(df)
    exact_removed = int(df.duplicated().sum())
    deduped = df.drop_duplicates(keep="first")

    id_removed = 0
    if "record_id" in deduped.columns:
        id_removed = int(deduped["record_id"].duplicated().sum())
        if id_removed > 0:
            deduped = deduped.drop_duplicates(subset=["record_id"], keep="first")

    deduped = deduped.reset_index(drop=True)
    return deduped, {
        "rows_before": before_rows,
        "exact_duplicates_removed": exact_removed,
        "duplicate_record_ids_removed": id_removed,
        "rows_after": len(deduped),
    }


def fix_column_data_types(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convert columns with incorrect or inconsistent types into their proper
    Pandas types (datetime64[ns, UTC], bool, int64/Int64, float64, string).
    """
    typed = df.copy()

    # 1. Datetime parsing
    if "observation_datetime" in typed.columns:
        typed["observation_datetime"] = pd.to_datetime(
            typed["observation_datetime"], utc=True, errors="coerce"
        )
    if "observation_date" in typed.columns:
        typed["observation_date"] = pd.to_datetime(
            typed["observation_date"], errors="coerce"
        ).dt.normalize()

    # 2. Boolean parsing (handles True/False, 'true'/'false', 1/0 safely)
    bool_map = {
        "true": True,
        "1": True,
        "yes": True,
        "false": False,
        "0": False,
        "no": False,
    }
    for col in BOOLEAN_COLUMNS:
        if col in typed.columns and not pd.api.types.is_bool_dtype(typed[col]):
            mapped = typed[col].astype(str).str.strip().str.lower().map(bool_map)
            typed[col] = mapped.astype("boolean")

    # 3. Numeric coercion (integers & floats)
    for col in INTEGER_COLUMNS:
        if col in typed.columns:
            numeric = pd.to_numeric(typed[col], errors="coerce")
            typed[col] = numeric.round().astype("Int64") if numeric.isna().any() else numeric.astype("int64")

    for col in FLOAT_COLUMNS:
        if col in typed.columns:
            typed[col] = pd.to_numeric(typed[col], errors="coerce").astype("float64")

    # 4. Standardize categorical/text columns as clean Pandas string dtype
    for col in TEXT_COLUMNS:
        if col in typed.columns and not pd.api.types.is_string_dtype(typed[col]):
            typed[col] = typed[col].astype("string")

    return typed


def handle_missing_values(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    """
    Handle missing values safely WITHOUT deleting valid records:
      - Recover missing year/month/day or observation_date from observation_datetime.
      - Impute numeric columns using zone_type median (fallback: global median).
      - Impute categorical/boolean columns using mode (fallback: 'Unknown' / False).
    """
    handled = df.copy()
    imputed_counts: dict[str, int] = {}

    # Recover date components from timestamp if any are missing
    if "observation_datetime" in handled.columns:
        dt = handled["observation_datetime"]
        if "observation_date" in handled.columns and handled["observation_date"].isna().any():
            missing_mask = handled["observation_date"].isna() & dt.notna()
            handled.loc[missing_mask, "observation_date"] = dt.loc[missing_mask].dt.tz_localize(None).dt.normalize()
            imputed_counts["observation_date"] = int(missing_mask.sum())
        for part, attr in (("year", "year"), ("month", "month"), ("day", "day")):
            if part in handled.columns and handled[part].isna().any():
                missing_mask = handled[part].isna() & dt.notna()
                handled.loc[missing_mask, part] = getattr(dt.loc[missing_mask].dt, attr)
                imputed_counts[part] = int(missing_mask.sum())

    # Impute numeric columns with zone-wise median, then global median
    for col in INTEGER_COLUMNS + FLOAT_COLUMNS:
        if col not in handled.columns:
            continue
        missing_before = int(handled[col].isna().sum())
        if missing_before == 0:
            continue
        if "zone_type" in handled.columns:
            zone_medians = handled.groupby("zone_type", observed=False)[col].transform("median")
            handled[col] = handled[col].fillna(zone_medians)
        global_median = handled[col].median()
        if pd.notna(global_median):
            handled[col] = handled[col].fillna(global_median)
        if col in INTEGER_COLUMNS and not handled[col].isna().any():
            handled[col] = handled[col].round().astype("int64")
        imputed_counts[col] = missing_before

    # Impute boolean columns with mode (and finalize strict bool if complete)
    for col in BOOLEAN_COLUMNS:
        if col not in handled.columns:
            continue
        missing_before = int(handled[col].isna().sum())
        if missing_before > 0:
            mode_vals = handled[col].dropna().mode()
            fill_val = bool(mode_vals.iloc[0]) if not mode_vals.empty else False
            handled[col] = handled[col].fillna(fill_val)
            imputed_counts[col] = missing_before
        if not handled[col].isna().any():
            handled[col] = handled[col].astype(bool)

    # Impute text columns with mode (or 'Unknown')
    for col in TEXT_COLUMNS:
        if col not in handled.columns:
            continue
        missing_before = int(handled[col].isna().sum())
        if missing_before > 0:
            mode_vals = handled[col].dropna().mode()
            fill_val = str(mode_vals.iloc[0]) if not mode_vals.empty else "Unknown"
            handled[col] = handled[col].fillna(fill_val)
            imputed_counts[col] = missing_before

    return handled, imputed_counts


def save_cleaned_dataset(df: pd.DataFrame, raw_path: Path, output_path: Path) -> Path:
    """
    Save the cleaned dataset to an existing EDADV output directory.
    Safety check prevents overwriting the original raw dataset.
    """
    if output_path.resolve() == raw_path.resolve():
        raise ValueError("Refusing to overwrite the original raw dataset!")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Format date/datetime columns cleanly for portable CSV storage
    to_export = df.copy()
    if "observation_datetime" in to_export.columns:
        to_export["observation_datetime"] = to_export["observation_datetime"].dt.strftime(
            "%Y-%m-%dT%H:%M:%SZ"
        )
    if "observation_date" in to_export.columns:
        to_export["observation_date"] = to_export["observation_date"].dt.strftime("%Y-%m-%d")

    to_export.to_csv(output_path, index=False, encoding="utf-8")
    return output_path


def print_before_after_report(
    before: dict[str, Any],
    after: dict[str, Any],
    before_audit: pd.DataFrame,
    after_audit: pd.DataFrame,
    dedup_stats: dict[str, int],
    imputed_counts: dict[str, int],
) -> None:
    """Display a clear, beginner-friendly Before-and-After Data Quality Summary."""
    print(f"\n{'=' * 72}")
    print("BEFORE-AND-AFTER DATA QUALITY SUMMARY")
    print(f"{'=' * 72}")
    metrics = [
        ("Rows", "rows"),
        ("Columns", "columns"),
        ("Total missing cells", "total_missing_cells"),
        ("Columns with missing values", "columns_with_missing"),
        ("Exact duplicate rows", "exact_duplicate_rows"),
        ("Duplicate record_ids", "duplicate_record_ids"),
        ("Duplicate station-date pairs", "duplicate_station_date_pairs"),
        ("Inconsistent dtype columns", "inconsistent_dtype_columns"),
        ("Physical range violations", "physical_range_violations"),
        ("Outside Solapur envelope", "outside_solapur_envelope"),
        ("Temp hierarchy violations", "temp_hierarchy_violations"),
        ("DataFrame memory (MB)", "memory_mb"),
    ]
    print(f"{'Metric':<34s} | {'Before':>12s} | {'After':>12s}")
    print("-" * 64)
    for label, key in metrics:
        print(f"{label:<34s} | {str(before[key]):>12s} | {str(after[key]):>12s}")

    converted = after_audit.merge(
        before_audit[["column", "actual_dtype", "dtype_consistent"]],
        on="column",
        suffixes=("_after", "_before"),
    )
    changed_types = converted[converted["actual_dtype_before"] != converted["actual_dtype_after"]]
    print(f"\nColumns standardized / type-converted ({len(changed_types)}):")
    for _, row in changed_types.iterrows():
        print(
            f"  - {row['column']:<32s}: {row['actual_dtype_before']} -> {row['actual_dtype_after']}"
        )

    print(
        f"\nDuplicates removed: {dedup_stats['exact_duplicates_removed']} exact rows, "
        f"{dedup_stats['duplicate_record_ids_removed']} duplicate IDs"
    )
    print(
        f"Missing values imputed (records preserved): "
        f"{sum(imputed_counts.values())} cells across {len(imputed_counts)} columns"
    )


def build_column_comparison_table(
    before_audit: pd.DataFrame, after_audit: pd.DataFrame
) -> pd.DataFrame:
    """Combine before and after per-column audits into one comparison DataFrame."""
    merged = before_audit.merge(
        after_audit, on=["column", "expected_type"], suffixes=("_before", "_after")
    )
    return merged[
        [
            "column",
            "expected_type",
            "actual_dtype_before",
            "dtype_consistent_before",
            "actual_dtype_after",
            "dtype_consistent_after",
            "missing_count_before",
            "missing_count_after",
        ]
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=None,
        help="Path to raw master CSV (auto-detected if omitted).",
    )
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=REPO_ROOT / "edadv" / "outputs" / "heatshield_cleaned.csv",
        help="Destination path for cleaned CSV inside an existing folder.",
    )
    parser.add_argument(
        "--summary-dir",
        type=Path,
        default=REPO_ROOT / "edadv" / "outputs",
        help="Directory to write before-and-after quality summary files.",
    )
    args = parser.parse_args()

    raw_path = args.input.resolve() if args.input else resolve_default_dataset(REPO_ROOT)
    if not raw_path.is_file():
        raise FileNotFoundError(f"Input dataset not found: {raw_path}")

    raw_sha256_before = compute_sha256(raw_path)
    print(f"[1/7] Loading raw dataset (read-only): {raw_path}")
    print(f"      Source SHA-256: {raw_sha256_before}")
    raw_df = load_raw_dataset(raw_path)

    # Step 2: Display dataset shape, columns, and initial dtypes
    display_overview(raw_df, "INITIAL RAW DATASET OVERVIEW")

    # Step 3 & 5 (Before): Inspect missing values & inconsistent data types
    print("\n[2/7] Inspecting missing values and data types across all 57 columns...")
    before_audit = inspect_missing_and_types(raw_df)
    before_snapshot = collect_quality_snapshot(raw_df, before_audit, stage="before_cleaning")

    mismatched_before = before_audit[~before_audit["dtype_consistent"]]
    print(f"      Columns with missing values: {before_snapshot['columns_with_missing']}")
    print(f"      Columns with incorrect/string-encoded dtypes: {len(mismatched_before)}")
    for _, row in mismatched_before.iterrows():
        print(
            f"        * {row['column']:<32s}: loaded as {row['actual_dtype']}, "
            f"expected {row['expected_type']}"
        )

    # Step 4: Normalize missing tokens & remove duplicate records if present
    print("\n[3/7] Normalizing text whitespace & checking duplicate records...")
    working_df = normalize_missing_tokens_and_text(raw_df)
    working_df, dedup_stats = remove_duplicate_records(working_df)
    print(
        f"      Exact duplicates removed: {dedup_stats['exact_duplicates_removed']} | "
        f"Duplicate record_ids removed: {dedup_stats['duplicate_record_ids_removed']}"
    )

    # Step 5: Fix incorrect or inconsistent data types
    print("\n[4/7] Converting datetime, boolean, integer, float, and string data types...")
    working_df = fix_column_data_types(working_df)

    # Step 6: Handle missing values without unnecessarily deleting records
    print("\n[5/7] Handling missing values safely (zone-median / mode imputation)...")
    cleaned_df, imputed_counts = handle_missing_values(working_df)
    print(f"      Total imputed cells: {sum(imputed_counts.values())} (0 records dropped)")

    # Step 7: Post-cleaning inspection & Before-vs-After summary
    print("\n[6/7] Generating before-and-after data quality summary...")
    after_audit = inspect_missing_and_types(cleaned_df)
    after_snapshot = collect_quality_snapshot(cleaned_df, after_audit, stage="after_cleaning")
    print_before_after_report(
        before_snapshot,
        after_snapshot,
        before_audit,
        after_audit,
        dedup_stats,
        imputed_counts,
    )

    comparison_df = build_column_comparison_table(before_audit, after_audit)
    args.summary_dir.mkdir(parents=True, exist_ok=True)
    summary_csv_path = args.summary_dir / "preprocessing_quality_summary.csv"
    summary_json_path = args.summary_dir / "preprocessing_quality_summary.json"
    comparison_df.to_csv(summary_csv_path, index=False, encoding="utf-8")

    # Step 8: Save cleaned dataset in the existing edadv/outputs/ folder
    print("\n[7/7] Saving cleaned dataset and quality reports...")
    saved_csv = save_cleaned_dataset(cleaned_df, raw_path, args.output_csv)

    raw_sha256_after = compute_sha256(raw_path)
    if raw_sha256_before != raw_sha256_after:
        raise RuntimeError("Original dataset checksum changed unexpectedly!")

    summary_payload = {
        "source_dataset": str(raw_path.relative_to(REPO_ROOT)),
        "source_sha256_verified_unchanged": raw_sha256_after,
        "cleaned_dataset": str(saved_csv.relative_to(REPO_ROOT)),
        "before": before_snapshot,
        "after": after_snapshot,
        "deduplication": dedup_stats,
        "imputed_cells_by_column": imputed_counts,
        "literal_none_preserved_in": sorted(LITERAL_NONE_VALID_COLUMNS),
    }
    summary_json_path.write_text(
        json.dumps(summary_payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    print(f"  [+] Cleaned CSV saved to      : {saved_csv}")
    print(f"  [+] Quality summary CSV       : {summary_csv_path}")
    print(f"  [+] Quality summary JSON      : {summary_json_path}")
    print(f"  [+] Original CSV untouched    : SHA-256 {raw_sha256_after}")
    print("\n[OK] EDADV data cleaning and preprocessing completed successfully!")


if __name__ == "__main__":
    main()
