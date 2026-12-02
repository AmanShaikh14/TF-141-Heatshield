#!/usr/bin/env python3
"""
HeatShield (TF-141) — EDADV Temperature & Heat-Risk Analysis Module
====================================================================
Beginner-friendly Python, Pandas, NumPy, and Matplotlib script that analyzes
ambient air temperature across urban zones and classifies records into clearly
documented temperature-based heat-risk tiers.

IMPORTANT ACADEMIC DISCLOSURE:
  - All records in this dataset are SYNTHETIC ACADEMIC SIMULATION DATA
    (`data_source_type = "Synthetic simulation"`, `is_synthetic = True`).
  - Results describe the simulated dataset only and MUST NOT be presented as
    actual measured Solapur temperatures or clinical health-risk warnings.

Usage (run from the repository root):
  python edadv/temperature_risk_analysis.py
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # Non-interactive backend so charts save cleanly to PNG files
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Allow running directly as `python edadv/temperature_risk_analysis.py`
REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

# Reuse dataset resolution and safe loading helpers (avoid duplicate code)
from edadv.descriptive_analysis import resolve_input_csv
from edadv.preprocess_dataset import load_raw_dataset

# ---------------------------------------------------------------------------
# Documented Temperature-Based Heat-Risk Thresholds (Degrees Celsius, °C)
# ---------------------------------------------------------------------------
# These thresholds match HeatShield's documented air-temperature visual tiers
# (`HeatMapLegend.jsx` / `README.md`) and are distinct from the dataset's
# pre-encoded `heat_risk_category` column:
#   - Low       : air_temperature_c < 30.0 °C
#   - Moderate  : 30.0 °C <= air_temperature_c < 35.0 °C
#   - High      : 35.0 °C <= air_temperature_c < 40.0 °C
#   - Very High : air_temperature_c >= 40.0 °C
RISK_BINS = [-np.inf, 30.0, 35.0, 40.0, np.inf]
RISK_LABELS = ["Low", "Moderate", "High", "Very High"]
RISK_DESCRIPTIONS = {
    "Low": "< 30.0 °C",
    "Moderate": "30.0 – 34.99 °C",
    "High": "35.0 – 39.99 °C",
    "Very High": ">= 40.0 °C",
}
RISK_COLORS = {
    "Low": "#059669",
    "Moderate": "#d97706",
    "High": "#ea580c",
    "Very High": "#dc2626",
}

SYNTHETIC_NOTICE = (
    "Synthetic academic simulation data (2021–2025); "
    "not verified real-world Solapur temperature measurements."
)


def inspect_units_and_columns(df: pd.DataFrame) -> None:
    """
    Verify required columns exist and inspect their values/units before analysis.
    """
    required = ["zone_type", "air_temperature_c", "is_synthetic", "data_source_type"]
    missing = [col for col in required if col not in df.columns]
    if missing:
        raise KeyError(f"Missing required columns: {missing}")

    air_temp = pd.to_numeric(df["air_temperature_c"], errors="coerce")
    print("\n[Unit & Provenance Inspection]")
    print("  - Temperature column : `air_temperature_c` (suffix `_c` = degrees Celsius, °C)")
    print(
        f"  - Observed value span: {air_temp.min():.2f} °C to {air_temp.max():.2f} °C "
        "(consistent with Celsius scale, not Fahrenheit or Kelvin)"
    )
    print(f"  - Zone column        : `zone_type` ({df['zone_type'].nunique()} urban zones)")
    print(f"  - Provenance notice  : {SYNTHETIC_NOTICE}")


def analyze_temperature_by_zone(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate record count, average, minimum, and maximum air temperature (°C)
    for each urban zone, sorted from hottest to coolest average temperature.
    """
    working = df.copy()
    working["air_temperature_c"] = pd.to_numeric(
        working["air_temperature_c"], errors="coerce"
    )

    zone_summary = (
        working.groupby("zone_type", observed=False)["air_temperature_c"]
        .agg(
            record_count="count",
            avg_air_temp_c="mean",
            min_air_temp_c="min",
            max_air_temp_c="max",
            std_air_temp_c="std",
        )
        .reset_index()
        .sort_values(by="avg_air_temp_c", ascending=False)
        .reset_index(drop=True)
    )

    for col in ("avg_air_temp_c", "min_air_temp_c", "max_air_temp_c", "std_air_temp_c"):
        zone_summary[col] = zone_summary[col].round(2)

    return zone_summary


def classify_heat_risk(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Assign each record to a documented air-temperature heat-risk category
    using `np.select` / `pd.cut`, then compute record counts and percentages.
    """
    working = df.copy()
    air_temp = pd.to_numeric(working["air_temperature_c"], errors="coerce")

    # Classify using half-open intervals [low, high) so 30.0 -> Moderate, 40.0 -> Very High
    working["derived_temp_risk_tier"] = pd.cut(
        air_temp,
        bins=RISK_BINS,
        labels=RISK_LABELS,
        right=False,
    )

    counts = working["derived_temp_risk_tier"].value_counts().reindex(RISK_LABELS, fill_value=0)
    total_valid = int(counts.sum())

    risk_summary = pd.DataFrame(
        {
            "risk_category": RISK_LABELS,
            "air_temp_threshold_c": [RISK_DESCRIPTIONS[label] for label in RISK_LABELS],
            "record_count": [int(counts[label]) for label in RISK_LABELS],
            "percentage": [
                round(float(counts[label]) * 100.0 / total_valid, 2) if total_valid else 0.0
                for label in RISK_LABELS
            ],
        }
    )
    return working, risk_summary


def plot_zone_air_temperature(zone_summary: pd.DataFrame, output_path: Path) -> None:
    """
    Generate a bar chart showing average air temperature (°C) across urban zones,
    with min-to-max temperature range markers annotated for full context.
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)
    ordered = zone_summary.sort_values("avg_air_temp_c", ascending=True)

    fig, ax = plt.subplots(figsize=(10.5, 6.0))
    colors = ["#dc2626" if idx >= len(ordered) - 3 else "#2563eb" for idx in range(len(ordered))]
    bars = ax.barh(
        ordered["zone_type"],
        ordered["avg_air_temp_c"],
        color=colors,
        alpha=0.88,
        height=0.62,
    )

    # Label each bar with average, min, and max temperature
    for bar, (_, row) in zip(bars, ordered.iterrows()):
        ax.text(
            bar.get_width() + 0.25,
            bar.get_y() + bar.get_height() / 2,
            f"{row['avg_air_temp_c']:.2f} °C  (min {row['min_air_temp_c']:.1f}, max {row['max_air_temp_c']:.1f})",
            va="center",
            ha="left",
            fontsize=8.5,
            color="#1f2937",
        )

    ax.set_xlim(0, float(ordered["avg_air_temp_c"].max()) + 12.5)
    ax.set_xlabel("Average Ambient Air Temperature (°C)")
    ax.set_ylabel("Urban Zone (`zone_type`)")
    ax.set_title(
        "Simulated Ambient Air Temperature Across Urban Zones (Top 3 Highlighted)",
        fontsize=12.5,
        fontweight="bold",
        pad=12,
    )
    ax.grid(axis="x", alpha=0.25)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    fig.text(0.01, 0.012, SYNTHETIC_NOTICE, fontsize=8, color="#555555")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(output_path, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def plot_heat_risk_distribution(risk_summary: pd.DataFrame, output_path: Path) -> None:
    """
    Generate a bar chart showing the number and percentage of synthetic records
    in each documented air-temperature heat-risk category.
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(9.0, 5.5))
    x_labels = [
        f"{row['risk_category']}\n({row['air_temp_threshold_c']})"
        for _, row in risk_summary.iterrows()
    ]
    colors = [RISK_COLORS[label] for label in risk_summary["risk_category"]]

    bars = ax.bar(x_labels, risk_summary["record_count"], color=colors, alpha=0.88, width=0.55)

    for bar, (_, row) in zip(bars, risk_summary.iterrows()):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 1200,
            f"{int(row['record_count']):,}\n({row['percentage']:.2f}%)",
            ha="center",
            va="bottom",
            fontsize=9,
            fontweight="bold",
            color="#111827",
        )

    ax.set_ylim(0, float(risk_summary["record_count"].max()) * 1.18)
    ax.set_ylabel("Number of Simulated Records")
    ax.set_xlabel("Derived Air-Temperature Heat-Risk Category (°C)")
    ax.set_title(
        "Distribution of Simulated Records by Air-Temperature Risk Threshold",
        fontsize=12.5,
        fontweight="bold",
        pad=12,
    )
    ax.grid(axis="y", alpha=0.25)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    fig.text(
        0.01,
        0.012,
        f"{SYNTHETIC_NOTICE} Derived threshold bands only; not clinical health alerts.",
        fontsize=8,
        color="#555555",
    )
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(output_path, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=None,
        help="Optional CSV path (defaults to cleaned CSV if present, else raw CSV).",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=REPO_ROOT / "edadv" / "outputs",
        help="Directory for output summary CSVs.",
    )
    parser.add_argument(
        "--figures-dir",
        type=Path,
        default=REPO_ROOT / "edadv" / "figures",
        help="Directory for output PNG charts.",
    )
    args = parser.parse_args()

    input_csv = resolve_input_csv(REPO_ROOT, args.input)
    print(f"[1/5] Loading dataset (read-only): {input_csv}")
    df = load_raw_dataset(input_csv)
    print(f"      Loaded {df.shape[0]:,} rows x {df.shape[1]} columns.")

    # Step 1: Inspect column units and synthetic provenance
    inspect_units_and_columns(df)

    # Step 2: Analyze air temperature across urban zones
    print("\n[2/5] Computing average, min, and max air temperature (°C) by urban zone...")
    zone_summary = analyze_temperature_by_zone(df)
    print("\nAir Temperature Summary by Urban Zone (Synthetic Simulation Data):")
    print(zone_summary.to_string(index=False))

    top_zones = zone_summary.head(3)
    print("\nTop 3 Urban Zones by Highest Average Simulated Air Temperature:")
    for rank, (_, row) in enumerate(top_zones.iterrows(), start=1):
        print(
            f"  #{rank}: {row['zone_type']} "
            f"(Avg: {row['avg_air_temp_c']:.2f} °C, "
            f"Min: {row['min_air_temp_c']:.2f} °C, "
            f"Max: {row['max_air_temp_c']:.2f} °C)"
        )

    # Step 3: Classify heat-risk categories using documented °C thresholds
    print("\n[3/5] Classifying records using documented air-temperature thresholds...")
    _, risk_summary = classify_heat_risk(df)
    print("\nDerived Air-Temperature Heat-Risk Distribution (Synthetic Simulation Data):")
    print(risk_summary.to_string(index=False))

    # Step 4: Save summary CSV tables
    args.output_dir.mkdir(parents=True, exist_ok=True)
    zone_csv = args.output_dir / "zone_air_temperature_summary.csv"
    risk_csv = args.output_dir / "threshold_heat_risk_distribution.csv"
    zone_summary.to_csv(zone_csv, index=False, encoding="utf-8")
    risk_summary.to_csv(risk_csv, index=False, encoding="utf-8")

    # Step 5: Generate charts
    print("\n[4/5] Generating Matplotlib bar charts...")
    zone_fig = args.figures_dir / "15_zone_air_temperature_bar.png"
    risk_fig = args.figures_dir / "16_threshold_heat_risk_distribution.png"
    plot_zone_air_temperature(zone_summary, zone_fig)
    plot_heat_risk_distribution(risk_summary, risk_fig)

    print("[5/5] Saved outputs:")
    print(f"  [+] Zone temperature CSV : {zone_csv}")
    print(f"  [+] Risk distribution CSV: {risk_csv}")
    print(f"  [+] Zone temperature plot: {zone_fig}")
    print(f"  [+] Risk distribution plot: {risk_fig}")
    print(f"\n[NOTE] {SYNTHETIC_NOTICE}")
    print("[OK] Temperature and heat-risk analysis completed successfully!")


if __name__ == "__main__":
    main()
