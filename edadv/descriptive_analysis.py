#!/usr/bin/env python3
"""
HeatShield (TF-141) — EDADV Environmental Descriptive Statistical Analysis
=========================================================================
Beginner-friendly Python, Pandas, and NumPy module that computes descriptive
statistics for the core environmental and vegetation attributes of the
Solapur synthetic heat dataset.

Note on existing project files (avoiding duplication):
  - `edadv/run_phase2_eda.py` already generates the 41-column Phase 2 table
    (`edadv/outputs/descriptive_statistics.csv`) used by `validate_phase3.py`.
  - That Phase 2 table does NOT include Mode or Variance and uses stdlib+NumPy.
  - This module complements it without overwriting it: it uses Pandas + NumPy
    on the cleaned dataset (`edadv/outputs/heatshield_cleaned.csv`), adds
    Mode, Variance, and explicit 25th/50th/75th percentiles for the core
    environmental and vegetation variables, cross-checks against Phase 2
    values, and saves `edadv/outputs/environmental_descriptive_summary.csv`.

Usage (run from the repository root):
  python edadv/descriptive_analysis.py
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

# Allow running directly as `python edadv/descriptive_analysis.py`
REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

# Reuse dataset loading helpers from the preprocessing module (no duplicate logic)
from edadv.preprocess_dataset import load_raw_dataset, resolve_default_dataset

# ---------------------------------------------------------------------------
# Target Environmental & Vegetation Columns (Actual Dataset Column Names)
# ---------------------------------------------------------------------------
# Note: `wind_direction_deg` is intentionally excluded because wind direction
# is a circular angle (0-360 degrees), where linear mean/variance are misleading.
ENVIRONMENTAL_COLUMNS: list[tuple[str, str, str]] = [
    # (column_name, category_group, unit)
    ("air_temperature_c", "Air Temperature", "°C"),
    ("max_air_temperature_c", "Air Temperature", "°C"),
    ("min_air_temperature_c", "Air Temperature", "°C"),
    ("relative_humidity_pct", "Humidity", "%"),
    ("land_surface_temperature_c", "Land Surface Temperature", "°C"),
    ("surface_temperature_anomaly_c", "Land Surface Temperature", "°C"),
    ("urban_heat_island_intensity_c", "Land Surface Temperature", "°C"),
    ("wind_speed_mps", "Wind Speed", "m/s"),
    ("ndvi", "Vegetation", "unitless (-1 to 1)"),
    ("vegetation_cover_pct", "Vegetation", "%"),
    ("tree_canopy_cover_pct", "Vegetation", "%"),
    ("shade_availability_pct", "Vegetation", "%"),
    ("green_cover_deficit_pct", "Vegetation", "%"),
    ("distance_to_green_space_m", "Vegetation", "m"),
]


def resolve_input_csv(repo_root: Path, explicit_path: Path | None) -> Path:
    """
    Prefer the cleaned dataset produced by `edadv/preprocess_dataset.py` if it
    exists; otherwise fall back to the raw dataset via `resolve_default_dataset`.
    """
    if explicit_path is not None:
        return explicit_path.resolve()
    cleaned_candidate = repo_root / "edadv" / "outputs" / "heatshield_cleaned.csv"
    if cleaned_candidate.is_file():
        return cleaned_candidate
    return resolve_default_dataset(repo_root)


def compute_column_statistics(
    series: pd.Series, column_name: str, group: str, unit: str
) -> dict[str, object]:
    """
    Compute all required descriptive statistics for a single numerical column
    using Pandas and NumPy.
    """
    # Convert to numeric safely and drop any NaNs so calculations never fail
    numeric_series = pd.to_numeric(series, errors="coerce").dropna()
    values = numeric_series.to_numpy(dtype=np.float64)

    if len(values) == 0:
        raise ValueError(f"Column '{column_name}' has no valid numeric values.")

    # Mean & Median (central tendency)
    mean_val = float(np.mean(values))
    median_val = float(np.median(values))

    # Mode: Pandas `.mode()` returns all most-frequent values sorted ascending.
    # We keep the primary mode plus the tie count for transparency.
    mode_series = numeric_series.mode()
    primary_mode = float(mode_series.iloc[0]) if not mode_series.empty else None
    mode_ties = int(len(mode_series))

    # Minimum & Maximum (range boundaries)
    min_val = float(np.min(values))
    max_val = float(np.max(values))

    # Sample Standard Deviation & Sample Variance (ddof=1 matches Pandas default)
    std_val = float(np.std(values, ddof=1))
    var_val = float(np.var(values, ddof=1))

    # 25th, 50th (Median), and 75th Percentiles using NumPy
    p25, p50, p75 = [float(x) for x in np.percentile(values, [25, 50, 75])]

    return {
        "column": column_name,
        "category": group,
        "unit": unit,
        "count": int(len(values)),
        "mean": round(mean_val, 4),
        "median": round(median_val, 4),
        "mode": round(primary_mode, 4) if primary_mode is not None else None,
        "mode_tie_count": mode_ties,
        "min": round(min_val, 4),
        "max": round(max_val, 4),
        "std_dev": round(std_val, 4),
        "variance": round(var_val, 4),
        "percentile_25": round(p25, 4),
        "percentile_50": round(p50, 4),
        "percentile_75": round(p75, 4),
    }


def cross_check_against_phase2(summary_df: pd.DataFrame, phase2_csv: Path) -> None:
    """
    If `edadv/outputs/descriptive_statistics.csv` already exists, verify that
    mean, median, min, max, and sample_stddev match within rounding tolerance.
    """
    if not phase2_csv.is_file():
        return

    phase2_df = pd.read_csv(phase2_csv).set_index("column")
    mismatches = 0
    for _, row in summary_df.iterrows():
        col = str(row["column"])
        if col not in phase2_df.index:
            continue
        ref = phase2_df.loc[col]
        checks = [
            abs(float(row["mean"]) - float(ref["mean"])) < 1e-3,
            abs(float(row["median"]) - float(ref["median"])) < 1e-3,
            abs(float(row["std_dev"]) - float(ref["sample_stddev"])) < 1e-3,
            abs(float(row["min"]) - float(ref["min"])) < 1e-3,
            abs(float(row["max"]) - float(ref["max"])) < 1e-3,
        ]
        if not all(checks):
            mismatches += 1
    if mismatches == 0:
        print(f"[OK] Cross-check passed against existing Phase 2 summary: {phase2_csv.name}")
    else:
        print(f"[!] Found {mismatches} rounding/value differences vs {phase2_csv.name}")


def print_formatted_summary(summary_df: pd.DataFrame) -> None:
    """Print a clean, readable summary table to the terminal."""
    print("\n" + "=" * 108)
    print("HEATSHIELD EDADV — ENVIRONMENTAL DESCRIPTIVE STATISTICS SUMMARY (Pandas + NumPy)")
    print("=" * 108)
    display_cols = [
        "column",
        "unit",
        "mean",
        "median",
        "mode",
        "min",
        "max",
        "std_dev",
        "variance",
        "percentile_25",
        "percentile_50",
        "percentile_75",
    ]
    with pd.option_context("display.max_columns", None, "display.width", 160):
        print(summary_df[display_cols].to_string(index=False))
    print("=" * 108)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=None,
        help="Optional CSV path (defaults to cleaned CSV if present, else raw dataset).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=REPO_ROOT / "edadv" / "outputs" / "environmental_descriptive_summary.csv",
        help="Destination CSV path for the environmental statistical summary.",
    )
    args = parser.parse_args()

    input_csv = resolve_input_csv(REPO_ROOT, args.input)
    print(f"[1/4] Loading dataset (read-only): {input_csv}")
    df = load_raw_dataset(input_csv)
    print(f"      Loaded {df.shape[0]:,} rows x {df.shape[1]} columns.")

    # Verify all target columns exist in the dataset
    missing_cols = [col for col, _, _ in ENVIRONMENTAL_COLUMNS if col not in df.columns]
    if missing_cols:
        raise KeyError(f"Expected columns missing from dataset: {missing_cols}")

    # Compute descriptive statistics for each environmental and vegetation column
    print(f"[2/4] Calculating statistics for {len(ENVIRONMENTAL_COLUMNS)} environmental columns...")
    results = [
        compute_column_statistics(df[col], col, group, unit)
        for col, group, unit in ENVIRONMENTAL_COLUMNS
    ]
    summary_df = pd.DataFrame(results)

    # Display formatted results in the console
    print_formatted_summary(summary_df)

    # Cross-check against existing Phase 2 summary if available
    print("[3/4] Cross-checking against existing Phase 2 descriptive statistics...")
    cross_check_against_phase2(
        summary_df, REPO_ROOT / "edadv" / "outputs" / "descriptive_statistics.csv"
    )

    # Save formatted CSV summary without touching existing Phase 2 files
    args.output.parent.mkdir(parents=True, exist_ok=True)
    summary_df.to_csv(args.output, index=False, encoding="utf-8")
    print(f"[4/4] Saved environmental summary CSV to: {args.output}")
    print("\n[OK] Descriptive statistical analysis completed successfully!")


if __name__ == "__main__":
    main()
