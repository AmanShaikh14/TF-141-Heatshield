#!/usr/bin/env python3
"""
HeatShield (TF-141) — EDADV IQR Outlier Detection Module
=========================================================
Beginner-friendly Python, Pandas, NumPy, and Matplotlib module that identifies
candidate statistical outliers in ambient air temperature, relative humidity,
and land surface temperature using Tukey's Interquartile Range (IQR) method.

HOW THE IQR METHOD WORKS (Tukey's 1.5 x IQR Rule):
  1. Sort the numeric column and find Q1 (25th percentile) and Q3 (75th percentile).
  2. Calculate IQR = Q3 - Q1, which measures the spread of the middle 50% of data.
  3. Define two boundary fences:
       - Lower Fence = Q1 - 1.5 * IQR
       - Upper Fence = Q3 + 1.5 * IQR
  4. Any record < Lower Fence or > Upper Fence is flagged as a candidate outlier.

IMPORTANT DATA INTEGRITY RULES:
  - Outliers are NEVER automatically deleted: extreme values may represent real
    simulated heatwave peaks rather than measurement errors.
  - The original dataset is opened read-only and never modified.
  - All records are synthetic academic simulation data (2021–2025).

Usage (run from the repository root):
  python edadv/outlier_detection.py
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Allow running directly as `python edadv/outlier_detection.py`
REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from edadv.descriptive_analysis import resolve_input_csv
from edadv.preprocess_dataset import load_raw_dataset

# Target environmental columns (actual dataset column names)
TARGET_COLUMNS: list[tuple[str, str, str]] = [
    ("air_temperature_c", "Ambient Air Temperature (°C)", "#ea580c"),
    ("relative_humidity_pct", "Relative Humidity (%)", "#0284c7"),
    ("land_surface_temperature_c", "Land Surface Temperature (°C)", "#7e22ce"),
]

SYNTHETIC_NOTE = (
    "Synthetic academic simulation data (2021–2025, n=150,000); "
    "Tukey 1.5×IQR flags are review candidates only—no records were deleted."
)


def detect_iqr_outliers(df: pd.DataFrame, column: str, label: str) -> tuple[dict[str, Any], pd.DataFrame]:
    """
    Apply Tukey's 1.5 x IQR rule to a single numeric column without modifying `df`.

    Returns:
      - A summary dictionary (Q1, Q3, IQR, fences, outlier count & percentage).
      - A DataFrame of the flagged candidate rows for inspection.
    """
    series = pd.to_numeric(df[column], errors="coerce")
    valid_mask = series.notna()
    values = series[valid_mask].to_numpy(dtype=np.float64)
    total_valid = int(len(values))

    # Step 1 & 2: Compute Q1 (25th percentile), Median (50th), Q3 (75th), and IQR
    q1, median, q3 = [float(x) for x in np.percentile(values, [25, 50, 75])]
    iqr = q3 - q1

    # Step 3: Compute Tukey 1.5 x IQR lower and upper fences
    lower_fence = q1 - 1.5 * iqr
    upper_fence = q3 + 1.5 * iqr

    # Step 4: Identify records outside [lower_fence, upper_fence]
    low_mask = valid_mask & (series < lower_fence)
    high_mask = valid_mask & (series > upper_fence)
    outlier_mask = low_mask | high_mask

    low_count = int(low_mask.sum())
    high_count = int(high_mask.sum())
    total_outliers = int(outlier_mask.sum())
    outlier_pct = round((total_outliers * 100.0 / total_valid), 4) if total_valid else 0.0

    flagged_vals = series[outlier_mask]
    min_flagged = round(float(flagged_vals.min()), 4) if total_outliers > 0 else None
    max_flagged = round(float(flagged_vals.max()), 4) if total_outliers > 0 else None

    summary = {
        "column": column,
        "label": label,
        "count": total_valid,
        "q1": round(q1, 4),
        "median": round(median, 4),
        "q3": round(q3, 4),
        "iqr": round(iqr, 4),
        "lower_fence": round(lower_fence, 4),
        "upper_fence": round(upper_fence, 4),
        "lower_outliers": low_count,
        "upper_outliers": high_count,
        "outlier_count": total_outliers,
        "outlier_percentage": outlier_pct,
        "min_flagged": min_flagged,
        "max_flagged": max_flagged,
        "action": "Retained for inspection (not deleted)",
    }

    # Build inspectable table of flagged rows (keeps original dataset intact)
    inspect_cols = [
        c
        for c in (
            "record_id",
            "location_id",
            "zone_type",
            "observation_datetime",
            "season",
            "air_temperature_c",
            "relative_humidity_pct",
            "land_surface_temperature_c",
        )
        if c in df.columns
    ]
    flagged_df = df.loc[outlier_mask, inspect_cols].copy()
    if not flagged_df.empty:
        flagged_df["outlier_column"] = column
        flagged_df["outlier_direction"] = np.where(
            series.loc[outlier_mask] < lower_fence, "below_lower_fence", "above_upper_fence"
        )
        flagged_df["fence_threshold"] = np.where(
            series.loc[outlier_mask] < lower_fence, round(lower_fence, 4), round(upper_fence, 4)
        )

    return summary, flagged_df


def plot_iqr_boxplots(df: pd.DataFrame, summaries: list[dict[str, Any]], output_path: Path) -> None:
    """
    Generate a 3-panel Matplotlib box plot (separate axes due to °C vs % units)
    showing IQR boxes, visible outlier points (`showfliers=True`), and Tukey fences.
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(1, 3, figsize=(13.5, 6.0))

    for ax, (col, label, color), summary in zip(axes, TARGET_COLUMNS, summaries):
        values = pd.to_numeric(df[col], errors="coerce").dropna().to_numpy(dtype=np.float64)

        bp = ax.boxplot(
            values,
            patch_artist=True,
            showfliers=True,
            widths=0.42,
            flierprops={
                "marker": "o",
                "markerfacecolor": "#dc2626",
                "markeredgecolor": "#7f1d1d",
                "markersize": 5,
                "alpha": 0.85,
            },
            medianprops={"color": "#111827", "linewidth": 2.0},
        )
        bp["boxes"][0].set_facecolor(color)
        bp["boxes"][0].set_alpha(0.62)

        # Draw upper Tukey fence when data range approaches or exceeds it
        upper_fence = float(summary["upper_fence"])
        lower_fence = float(summary["lower_fence"])
        data_min, data_max = float(np.min(values)), float(np.max(values))

        if upper_fence <= data_max * 1.15:
            ax.axhline(
                upper_fence,
                color="#dc2626",
                linestyle="--",
                linewidth=1.5,
                label=f"Upper fence: {upper_fence:.2f}",
            )
        if lower_fence >= data_min * 0.85 and lower_fence >= 0:
            ax.axhline(
                lower_fence,
                color="#2563eb",
                linestyle=":",
                linewidth=1.5,
                label=f"Lower fence: {lower_fence:.2f}",
            )
        if summary["outlier_count"] > 0:
            ax.scatter([], [], color="#dc2626", label=f"Outliers: {summary['outlier_count']} ({summary['outlier_percentage']:.3f}%)")

        ax.set_title(
            f"{label}\nOutliers: {summary['outlier_count']} ({summary['outlier_percentage']:.3f}%)",
            fontsize=10.5,
            fontweight="bold",
            pad=8,
        )
        ax.set_xticks([1])
        ax.set_xticklabels([f"`{col}`"], fontsize=9)
        ax.set_ylabel(label)
        ax.grid(axis="y", alpha=0.25)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        if ax.get_legend_handles_labels()[0]:
            ax.legend(loc="lower right", frameon=True, facecolor="white", framealpha=0.92, fontsize=8)

    fig.suptitle(
        "IQR Outlier Detection (Tukey 1.5×IQR) — Air Temperature, Humidity & LST",
        fontsize=13,
        fontweight="bold",
        y=0.98,
    )
    fig.text(0.01, 0.012, SYNTHETIC_NOTE, fontsize=8, color="#555555")
    fig.tight_layout(rect=(0, 0.04, 1, 0.94))
    fig.savefig(output_path, dpi=220, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def cross_check_phase2_iqr(summaries: list[dict[str, Any]], phase2_iqr_csv: Path) -> None:
    """Verify outlier counts match existing Phase 2 `iqr_outlier_screen.csv` if present."""
    if not phase2_iqr_csv.is_file():
        return
    ref = pd.read_csv(phase2_iqr_csv).set_index("column")
    mismatches = 0
    for item in summaries:
        col = item["column"]
        if col in ref.index and int(item["outlier_count"]) != int(ref.loc[col, "candidate_count"]):
            mismatches += 1
    if mismatches == 0:
        print(f"[OK] Cross-check passed against existing Phase 2 IQR screen: {phase2_iqr_csv.name}")
    else:
        print(f"[!] Found {mismatches} outlier count differences vs {phase2_iqr_csv.name}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=None, help="Optional CSV path.")
    parser.add_argument(
        "--summary-csv",
        type=Path,
        default=REPO_ROOT / "edadv" / "outputs" / "iqr_outlier_summary.csv",
        help="Destination CSV for IQR summary metrics.",
    )
    parser.add_argument(
        "--flagged-csv",
        type=Path,
        default=REPO_ROOT / "edadv" / "outputs" / "iqr_flagged_outlier_records.csv",
        help="Destination CSV for flagged candidate outlier rows.",
    )
    parser.add_argument(
        "--output-fig",
        type=Path,
        default=REPO_ROOT / "edadv" / "figures" / "23_iqr_outlier_boxplots.png",
        help="Destination PNG for IQR outlier box plots.",
    )
    args = parser.parse_args()

    input_csv = resolve_input_csv(REPO_ROOT, args.input)
    print(f"[1/5] Loading dataset (read-only): {input_csv}")
    df = load_raw_dataset(input_csv)
    print(f"      Loaded {df.shape[0]:,} rows x {df.shape[1]} columns.")

    missing_cols = [col for col, _, _ in TARGET_COLUMNS if col not in df.columns]
    if missing_cols:
        raise KeyError(f"Missing required columns from dataset: {missing_cols}")

    print("[2/5] Detecting candidate outliers using Tukey's 1.5 x IQR method...")
    summaries: list[dict[str, Any]] = []
    flagged_tables: list[pd.DataFrame] = []
    for col, label, _ in TARGET_COLUMNS:
        summary, flagged_df = detect_iqr_outliers(df, col, label)
        summaries.append(summary)
        if not flagged_df.empty:
            flagged_tables.append(flagged_df)

    summary_df = pd.DataFrame(summaries)
    print("\nIQR Outlier Detection Summary (Synthetic Simulation Data — All Records Retained):")
    with pd.option_context("display.max_columns", None, "display.width", 160):
        print(
            summary_df[
                [
                    "column",
                    "count",
                    "q1",
                    "q3",
                    "iqr",
                    "lower_fence",
                    "upper_fence",
                    "outlier_count",
                    "outlier_percentage",
                    "min_flagged",
                    "max_flagged",
                ]
            ].to_string(index=False)
        )

    print("\n[3/5] Cross-checking against existing Phase 2 IQR screen...")
    cross_check_phase2_iqr(summaries, REPO_ROOT / "edadv" / "outputs" / "iqr_outlier_screen.csv")

    # Save summary CSV and flagged records CSV (without deleting any rows from dataset)
    args.summary_csv.parent.mkdir(parents=True, exist_ok=True)
    summary_df.to_csv(args.summary_csv, index=False, encoding="utf-8")

    if flagged_tables:
        all_flagged = pd.concat(flagged_tables, ignore_index=True)
    else:
        all_flagged = pd.DataFrame(columns=["record_id", "outlier_column", "outlier_direction"])
    all_flagged.to_csv(args.flagged_csv, index=False, encoding="utf-8")

    print(f"[4/5] Generating IQR outlier box plots: {args.output_fig.name}...")
    plot_iqr_boxplots(df, summaries, args.output_fig)

    print("[5/5] Saved outputs:")
    print(f"  [+] Summary CSV        : {args.summary_csv}")
    print(f"  [+] Flagged rows CSV   : {args.flagged_csv} ({len(all_flagged)} flagged records)")
    print(f"  [+] Outlier boxplots   : {args.output_fig}")
    print(f"\n[NOTE] {SYNTHETIC_NOTE}")
    print("[OK] IQR outlier detection completed successfully!")


if __name__ == "__main__":
    main()
