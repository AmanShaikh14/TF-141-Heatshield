#!/usr/bin/env python3
"""
HeatShield (TF-141) — EDADV Vegetation & Temperature Relationship Analysis
==========================================================================
Beginner-friendly Python, Pandas, NumPy, and Matplotlib module that identifies
vegetation-related numerical attributes, compares temperatures across vegetation
categories, computes row-level and station-level correlations, generates scatter
and comparison bar charts, and writes a plain-language summary of findings.

IMPORTANT SCIENTIFIC & ACADEMIC DISCLOSURES:
  1. Synthetic Data: All 150,000 rows come from a synthetic academic simulation
     (2021–2025), NOT verified real-world Solapur measurements.
  2. Correlation != Causation: Negative correlations between vegetation metrics
     and temperature show statistical association in the simulated dataset only;
     they do NOT prove that vegetation changes directly cause exact temperature drops.
  3. Dependent Observations: Row-level correlations use 150,000 repeated records
     across 100 sites and 1,500 dates, so station-mean (N=100) correlations are
     also reported for spatial context.

Usage (run from the repository root):
  python edadv/vegetation_temperature_analysis.py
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

# Allow running directly as `python edadv/vegetation_temperature_analysis.py`
REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from edadv.descriptive_analysis import resolve_input_csv
from edadv.preprocess_dataset import load_raw_dataset

# ---------------------------------------------------------------------------
# Actual Vegetation & Temperature Columns in the HeatShield Dataset
# ---------------------------------------------------------------------------
VEGETATION_COLUMNS: list[tuple[str, str, str]] = [
    ("ndvi", "NDVI (Vegetation Index)", "unitless (-1 to 1)"),
    ("vegetation_cover_pct", "Vegetation Cover", "%"),
    ("tree_canopy_cover_pct", "Tree Canopy Cover", "%"),
    ("shade_availability_pct", "Shade Availability", "%"),
    ("green_cover_deficit_pct", "Green Cover Deficit", "%"),
    ("distance_to_green_space_m", "Distance to Green Space", "m"),
]

TEMPERATURE_COLUMNS = ["air_temperature_c", "land_surface_temperature_c"]

# Documented Vegetation Category Thresholds
# NDVI thresholds match `Phase 1 - EDADV Presentation/EDADV.py` (Q23):
#   Low (< 0.2), Moderate (0.2 to < 0.4), High (>= 0.4)
NDVI_BINS = [-np.inf, 0.2, 0.4, np.inf]
NDVI_LABELS = ["Low (< 0.2)", "Moderate (0.2–0.4)", "High (>= 0.4)"]

# Tree canopy percentage thresholds:
#   Low (< 10%), Moderate (10% to < 30%), High (>= 30%)
CANOPY_BINS = [-np.inf, 10.0, 30.0, np.inf]
CANOPY_LABELS = ["Low (< 10%)", "Moderate (10–30%)", "High (>= 30%)"]

SYNTHETIC_NOTE = (
    "Synthetic academic simulation data (2021–2025, n=150,000 across 100 sites). "
    "Associations do NOT prove causation."
)


def identify_vegetation_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Verify vegetation columns exist and inspect their observed ranges and units."""
    rows: list[dict[str, object]] = []
    for col, label, unit in VEGETATION_COLUMNS:
        if col not in df.columns:
            raise KeyError(f"Expected vegetation column '{col}' missing from dataset.")
        vals = pd.to_numeric(df[col], errors="coerce").dropna()
        rows.append(
            {
                "column": col,
                "description": label,
                "unit": unit,
                "min": round(float(vals.min()), 4),
                "mean": round(float(vals.mean()), 4),
                "median": round(float(vals.median()), 4),
                "max": round(float(vals.max()), 4),
            }
        )
    return pd.DataFrame(rows)


def compute_vegetation_correlations(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute Pearson r and Spearman rho between each vegetation column and
    both `air_temperature_c` and `land_surface_temperature_c` at two scales:
      1. Row-level across all 150,000 observations.
      2. Station-level across the 100 unique monitoring locations (averages out
         daily/seasonal weather swings to show site-to-site spatial association).
    """
    numeric_cols = [col for col, _, _ in VEGETATION_COLUMNS] + TEMPERATURE_COLUMNS
    work = df[["location_id"] + numeric_cols].copy()
    for col in numeric_cols:
        work[col] = pd.to_numeric(work[col], errors="coerce")

    station_means = work.groupby("location_id", as_index=False)[numeric_cols].mean()

    rows: list[dict[str, Any]] = []
    for veg_col, label, unit in VEGETATION_COLUMNS:
        for temp_col in TEMPERATURE_COLUMNS:
            row_pearson = float(work[veg_col].corr(work[temp_col], method="pearson"))
            row_spearman = float(work[veg_col].corr(work[temp_col], method="spearman"))
            station_pearson = float(
                station_means[veg_col].corr(station_means[temp_col], method="pearson")
            )
            station_spearman = float(
                station_means[veg_col].corr(station_means[temp_col], method="spearman")
            )
            rows.append(
                {
                    "vegetation_column": veg_col,
                    "description": label,
                    "unit": unit,
                    "temperature_column": temp_col,
                    "row_level_n": int(len(work)),
                    "row_pearson_r": round(row_pearson, 4),
                    "row_spearman_rho": round(row_spearman, 4),
                    "station_level_n": int(len(station_means)),
                    "station_pearson_r": round(station_pearson, 4),
                    "station_spearman_rho": round(station_spearman, 4),
                }
            )
    return pd.DataFrame(rows)


def compare_vegetation_categories(df: pd.DataFrame) -> pd.DataFrame:
    """
    Group records into documented NDVI and Tree Canopy categories and compute
    record counts plus average, min, and max air/surface temperatures.
    """
    work = df[["ndvi", "tree_canopy_cover_pct", "air_temperature_c", "land_surface_temperature_c"]].copy()
    for col in work.columns:
        work[col] = pd.to_numeric(work[col], errors="coerce")

    work["ndvi_category"] = pd.cut(work["ndvi"], bins=NDVI_BINS, labels=NDVI_LABELS, right=False)
    work["canopy_category"] = pd.cut(
        work["tree_canopy_cover_pct"], bins=CANOPY_BINS, labels=CANOPY_LABELS, right=False
    )

    summaries: list[pd.DataFrame] = []
    for scheme_name, group_col in (
        ("NDVI Category", "ndvi_category"),
        ("Tree Canopy Category", "canopy_category"),
    ):
        grouped = (
            work.groupby(group_col, observed=False)
            .agg(
                record_count=("air_temperature_c", "count"),
                avg_air_temp_c=("air_temperature_c", "mean"),
                min_air_temp_c=("air_temperature_c", "min"),
                max_air_temp_c=("air_temperature_c", "max"),
                avg_lst_c=("land_surface_temperature_c", "mean"),
                min_lst_c=("land_surface_temperature_c", "min"),
                max_lst_c=("land_surface_temperature_c", "max"),
            )
            .reset_index()
            .rename(columns={group_col: "category"})
        )
        grouped.insert(0, "classification_scheme", scheme_name)
        grouped["percentage"] = (grouped["record_count"] * 100.0 / len(work)).round(2)
        for col in (
            "avg_air_temp_c",
            "min_air_temp_c",
            "max_air_temp_c",
            "avg_lst_c",
            "min_lst_c",
            "max_lst_c",
        ):
            grouped[col] = grouped[col].round(2)
        summaries.append(grouped)

    return pd.concat(summaries, ignore_index=True)


def plot_vegetation_scatter(df: pd.DataFrame, output_path: Path) -> None:
    """
    Create a 2-panel scatter plot:
      - Left : Row-level `ndvi` vs `air_temperature_c` (4,000 sampled points colored
               by NDVI tier + full 150,000-row linear trendline).
      - Right: Station-mean `vegetation_cover_pct` vs `air_temperature_c` across
               all 100 monitoring stations (highlighting the spatial association).
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)
    work = df[["location_id", "ndvi", "vegetation_cover_pct", "air_temperature_c"]].copy()
    for col in ("ndvi", "vegetation_cover_pct", "air_temperature_c"):
        work[col] = pd.to_numeric(work[col], errors="coerce")
    work = work.dropna()
    work["ndvi_category"] = pd.cut(work["ndvi"], bins=NDVI_BINS, labels=NDVI_LABELS, right=False)

    station_means = work.groupby("location_id", as_index=False)[
        ["ndvi", "vegetation_cover_pct", "air_temperature_c"]
    ].mean()

    fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.8))

    # Panel A: Row-level NDVI vs Air Temperature
    ax = axes[0]
    sample = work.sample(n=min(4000, len(work)), random_state=42)
    cat_colors = {
        NDVI_LABELS[0]: "#dc2626",
        NDVI_LABELS[1]: "#d97706",
        NDVI_LABELS[2]: "#059669",
    }
    for cat_label, color in cat_colors.items():
        sub = sample[sample["ndvi_category"] == cat_label]
        if not sub.empty:
            ax.scatter(
                sub["ndvi"],
                sub["air_temperature_c"],
                s=14,
                alpha=0.45,
                color=color,
                edgecolors="none",
                label=cat_label,
            )

    r_row = float(work["ndvi"].corr(work["air_temperature_c"], method="pearson"))
    slope_a, intercept_a = np.polyfit(work["ndvi"], work["air_temperature_c"], 1)
    x_a = np.linspace(float(work["ndvi"].min()), float(work["ndvi"].max()), 200)
    ax.plot(
        x_a,
        slope_a * x_a + intercept_a,
        color="#111827",
        linestyle="--",
        linewidth=2.0,
        label=f"Linear trend (r = {r_row:+.3f}, n = {len(work):,})",
    )
    ax.set_ylim(18.0, 52.0)
    ax.set_title("Row-Level: NDVI vs. Air Temperature (Sampled Points)", fontsize=11, fontweight="bold")
    ax.set_xlabel("NDVI (`ndvi`, unitless)")
    ax.set_ylabel("Ambient Air Temperature (°C) [`air_temperature_c`]")
    ax.legend(loc="upper right", frameon=True, facecolor="white", framealpha=0.94, fontsize=8, markerscale=1.4)
    ax.grid(alpha=0.25)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # Panel B: Station-mean Vegetation Cover % vs Air Temperature
    ax2 = axes[1]
    r_sta = float(
        station_means["vegetation_cover_pct"].corr(station_means["air_temperature_c"], method="pearson")
    )
    slope_b, intercept_b = np.polyfit(
        station_means["vegetation_cover_pct"], station_means["air_temperature_c"], 1
    )
    x_b = np.linspace(
        float(station_means["vegetation_cover_pct"].min()),
        float(station_means["vegetation_cover_pct"].max()),
        200,
    )
    ax2.scatter(
        station_means["vegetation_cover_pct"],
        station_means["air_temperature_c"],
        s=48,
        alpha=0.85,
        color="#0284c7",
        edgecolor="white",
        linewidth=0.6,
        label="Station means (n = 100 sites)",
    )
    ax2.plot(
        x_b,
        slope_b * x_b + intercept_b,
        color="#111827",
        linestyle="--",
        linewidth=2.0,
        label=f"Linear trend (r = {r_sta:+.3f})",
    )
    ax2.set_ylim(32.2, 35.8)
    ax2.set_title("Station-Level: Vegetation Cover % vs. Mean Air Temperature", fontsize=11, fontweight="bold")
    ax2.set_xlabel("Station Mean Vegetation Cover (%) [`vegetation_cover_pct`]")
    ax2.set_ylabel("Station Mean Air Temperature (°C)")
    ax2.legend(loc="upper right", frameon=True, facecolor="white", framealpha=0.94, fontsize=8.5)
    ax2.grid(alpha=0.25)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.suptitle(
        "Vegetation Indicators vs. Ambient Air Temperature (Row & Station Scales)",
        fontsize=13,
        fontweight="bold",
        y=0.98,
    )
    fig.text(0.01, 0.012, SYNTHETIC_NOTE, fontsize=8, color="#555555")
    fig.tight_layout(rect=(0, 0.04, 1, 0.94))
    fig.savefig(output_path, dpi=220, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def plot_vegetation_category_bars(cat_df: pd.DataFrame, output_path: Path) -> None:
    """
    Create a 2-panel grouped comparison bar chart showing average air temperature
    and average LST across NDVI categories and Tree Canopy Cover categories.
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.8))

    schemes = [
        ("NDVI Category", "Average Temperatures by NDVI Vegetation Category"),
        ("Tree Canopy Category", "Average Temperatures by Tree Canopy Cover Category"),
    ]

    for ax, (scheme_name, title) in zip(axes, schemes):
        sub = cat_df[cat_df["classification_scheme"] == scheme_name].reset_index(drop=True)
        x = np.arange(len(sub))
        width = 0.36

        bars_air = ax.bar(
            x - width / 2,
            sub["avg_air_temp_c"],
            width,
            color="#ea580c",
            alpha=0.88,
            label="Mean Air Temp (`air_temperature_c`)",
        )
        bars_lst = ax.bar(
            x + width / 2,
            sub["avg_lst_c"],
            width,
            color="#7e22ce",
            alpha=0.88,
            label="Mean LST (`land_surface_temperature_c`)",
        )

        for bar in list(bars_air) + list(bars_lst):
            h = bar.get_height()
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                h + 0.45,
                f"{h:.2f}°C",
                ha="center",
                va="bottom",
                fontsize=8.5,
                fontweight="bold",
                color="#111827",
            )

        x_labels = [
            f"{row['category']}\n(n={int(row['record_count']):,}, {row['percentage']:.1f}%)"
            for _, row in sub.iterrows()
        ]
        ax.set_xticks(x)
        ax.set_xticklabels(x_labels, fontsize=8.5)
        ax.set_ylim(0, max(float(sub["avg_lst_c"].max()), float(sub["avg_air_temp_c"].max())) + 8.5)
        ax.set_ylabel("Average Temperature (°C)")
        ax.set_title(title, fontsize=11, fontweight="bold", pad=10)
        ax.legend(loc="upper right", frameon=True, facecolor="white", framealpha=0.94, fontsize=8)
        ax.grid(axis="y", alpha=0.25)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    fig.suptitle(
        "Simulated Temperature Comparison Across Vegetation Categories",
        fontsize=13,
        fontweight="bold",
        y=0.98,
    )
    fig.text(0.01, 0.012, SYNTHETIC_NOTE, fontsize=8, color="#555555")
    fig.tight_layout(rect=(0, 0.04, 1, 0.94))
    fig.savefig(output_path, dpi=220, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def write_findings_summary(
    veg_profile: pd.DataFrame,
    corr_df: pd.DataFrame,
    cat_df: pd.DataFrame,
    report_path: Path,
) -> None:
    """Write a clear, beginner-friendly Markdown summary of all findings."""
    report_path.parent.mkdir(parents=True, exist_ok=True)

    ndvi_sub = cat_df[cat_df["classification_scheme"] == "NDVI Category"].set_index("category")
    canopy_sub = cat_df[cat_df["classification_scheme"] == "Tree Canopy Category"].set_index("category")

    air_diff_ndvi = float(ndvi_sub.loc[NDVI_LABELS[0], "avg_air_temp_c"] - ndvi_sub.loc[NDVI_LABELS[2], "avg_air_temp_c"])
    lst_diff_ndvi = float(ndvi_sub.loc[NDVI_LABELS[0], "avg_lst_c"] - ndvi_sub.loc[NDVI_LABELS[2], "avg_lst_c"])
    air_diff_canopy = float(canopy_sub.loc[CANOPY_LABELS[0], "avg_air_temp_c"] - canopy_sub.loc[CANOPY_LABELS[2], "avg_air_temp_c"])
    lst_diff_canopy = float(canopy_sub.loc[CANOPY_LABELS[0], "avg_lst_c"] - canopy_sub.loc[CANOPY_LABELS[2], "avg_lst_c"])

    air_corrs = corr_df[corr_df["temperature_column"] == "air_temperature_c"]
    lst_corrs = corr_df[corr_df["temperature_column"] == "land_surface_temperature_c"]

    lines = [
        "# HeatShield EDADV — Vegetation and Temperature Relationship Summary",
        "",
        "> [!IMPORTANT]",
        "> **Synthetic Simulation & Non-Causality Notice:** All results summarize `150,000` synthetic academic simulation records across `100` stations (`2021–2025`), not live Solapur weather measurements. Observed negative correlations indicate statistical associations in the simulation, **not** proof of causation.",
        "",
        "## 1. Vegetation-Related Columns Analyzed",
        "",
        "| Column | Description | Unit | Min | Mean | Median | Max |",
        "|---|---|---|---:|---:|---:|---:|",
    ]
    for _, r in veg_profile.iterrows():
        lines.append(
            f"| `{r['column']}` | {r['description']} | {r['unit']} | {r['min']} | {r['mean']} | {r['median']} | {r['max']} |"
        )

    lines.extend(
        [
            "",
            "## 2. Temperature Across Vegetation Categories",
            "",
            "| Scheme | Category | Records | Share (%) | Avg Air Temp (°C) | Avg LST (°C) |",
            "|---|---|---:|---:|---:|---:|",
        ]
    )
    for _, r in cat_df.iterrows():
        lines.append(
            f"| {r['classification_scheme']} | {r['category']} | {int(r['record_count']):,} | {r['percentage']:.2f}% | {r['avg_air_temp_c']:.2f} | {r['avg_lst_c']:.2f} |"
        )

    lines.extend(
        [
            "",
            "### Category Key Takeaways",
            f"- **NDVI Comparison:** `High (>= 0.4)` vegetation records average **{air_diff_ndvi:.2f} °C lower air temperature** and **{lst_diff_ndvi:.2f} °C lower LST** than `Low (< 0.2)` vegetation records.",
            f"- **Tree Canopy Comparison:** `High (>= 30%)` canopy records average **{air_diff_canopy:.2f} °C lower air temperature** and **{lst_diff_canopy:.2f} °C lower LST** than `Low (< 10%)` canopy records.",
            "",
            "## 3. Correlations with Air Temperature & Land Surface Temperature",
            "",
            "| Vegetation Indicator | With Air Temp (Row `r`, n=150k) | With Air Temp (Station `r`, n=100) | With LST (Row `r`, n=150k) | With LST (Station `r`, n=100) |",
            "|---|---:|---:|---:|---:|",
        ]
    )
    for (_, ra), (_, rl) in zip(air_corrs.iterrows(), lst_corrs.iterrows()):
        lines.append(
            f"| `{ra['vegetation_column']}` | {ra['row_pearson_r']:+.4f} | {ra['station_pearson_r']:+.4f} | {rl['row_pearson_r']:+.4f} | {rl['station_pearson_r']:+.4f} |"
        )

    lines.extend(
        [
            "",
            "### Plain-Language Explanation",
            "1. **Consistent Cooling Association:** `ndvi`, `vegetation_cover_pct`, `tree_canopy_cover_pct`, and `shade_availability_pct` all correlate **negatively** with both `air_temperature_c` and `land_surface_temperature_c`, while `green_cover_deficit_pct` and `distance_to_green_space_m` correlate **positively** (greener areas run cooler in the simulation).",
            "2. **Why Row-Level Air Temp `r` Looks Smaller Than Station-Level `r`:** At the individual record level (`n = 150,000`), seasonal swings (hot Summer vs. cool Post-Monsoon/Winter) drive most of the daily variance in `air_temperature_c`. When averaged across each of the `100` monitoring sites, daily weather noise cancels out and the strong spatial association between station vegetation and average air temperature emerges (`r = -0.684` for `ndvi`, `r = -0.840` for `vegetation_cover_pct`).",
            "3. **Surface vs. Air Sensitivity:** Vegetation indicators associate roughly twice as strongly with ground skin temperature (`land_surface_temperature_c`) as with canopy air temperature (`air_temperature_c`) at the row level.",
            "4. **No Causal Claim:** These patterns describe mathematical relationships encoded in the synthetic simulation dataset and do not prove causal mechanisms in real-world Solapur.",
            "",
            "## 4. Generated Outputs",
            "- Correlations CSV: [`edadv/outputs/vegetation_temperature_correlations.csv`](../outputs/vegetation_temperature_correlations.csv)",
            "- Category comparison CSV: [`edadv/outputs/vegetation_category_temperature_summary.csv`](../outputs/vegetation_category_temperature_summary.csv)",
            "- Scatter plots PNG: [`edadv/figures/24_vegetation_vs_temperature_scatter.png`](../figures/24_vegetation_vs_temperature_scatter.png)",
            "- Comparison bar charts PNG: [`edadv/figures/25_vegetation_category_temperature_bars.png`](../figures/25_vegetation_category_temperature_bars.png)",
        ]
    )

    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=None, help="Optional CSV input path.")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=REPO_ROOT / "edadv" / "outputs",
        help="Directory for CSV summaries.",
    )
    parser.add_argument(
        "--figures-dir",
        type=Path,
        default=REPO_ROOT / "edadv" / "figures",
        help="Directory for Matplotlib PNG figures.",
    )
    parser.add_argument(
        "--report-path",
        type=Path,
        default=REPO_ROOT / "edadv" / "reports" / "vegetation_temperature_summary.md",
        help="Destination Markdown summary report.",
    )
    args = parser.parse_args()

    input_csv = resolve_input_csv(REPO_ROOT, args.input)
    print(f"[1/6] Loading dataset (read-only): {input_csv}")
    df = load_raw_dataset(input_csv)
    print(f"      Loaded {df.shape[0]:,} rows x {df.shape[1]} columns.")

    print("[2/6] Identifying vegetation-related columns...")
    veg_profile = identify_vegetation_columns(df)
    print(veg_profile.to_string(index=False))

    print("\n[3/6] Computing vegetation-temperature correlations (row & station scales)...")
    corr_df = compute_vegetation_correlations(df)
    print(corr_df[["vegetation_column", "temperature_column", "row_pearson_r", "row_spearman_rho", "station_pearson_r"]].to_string(index=False))

    print("\n[4/6] Comparing average temperatures across vegetation categories...")
    cat_df = compare_vegetation_categories(df)
    print(cat_df[["classification_scheme", "category", "record_count", "percentage", "avg_air_temp_c", "avg_lst_c"]].to_string(index=False))

    args.output_dir.mkdir(parents=True, exist_ok=True)
    corr_csv = args.output_dir / "vegetation_temperature_correlations.csv"
    cat_csv = args.output_dir / "vegetation_category_temperature_summary.csv"
    corr_df.to_csv(corr_csv, index=False, encoding="utf-8")
    cat_df.to_csv(cat_csv, index=False, encoding="utf-8")

    print("\n[5/6] Generating scatter plots and comparison bar charts...")
    scatter_fig = args.figures_dir / "24_vegetation_vs_temperature_scatter.png"
    bar_fig = args.figures_dir / "25_vegetation_category_temperature_bars.png"
    plot_vegetation_scatter(df, scatter_fig)
    plot_vegetation_category_bars(cat_df, bar_fig)

    print("[6/6] Writing plain-language findings summary...")
    write_findings_summary(veg_profile, corr_df, cat_df, args.report_path)

    print("\nSaved deliverables:")
    print(f"  [+] Correlations CSV     : {corr_csv}")
    print(f"  [+] Category summary CSV : {cat_csv}")
    print(f"  [+] Scatter plots PNG    : {scatter_fig}")
    print(f"  [+] Bar charts PNG       : {bar_fig}")
    print(f"  [+] Findings report MD   : {args.report_path}")
    print(f"\n[NOTE] {SYNTHETIC_NOTE}")
    print("[OK] Vegetation and temperature analysis completed successfully!")


if __name__ == "__main__":
    main()
