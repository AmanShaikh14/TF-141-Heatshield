#!/usr/bin/env python3
"""
HeatShield (TF-141) — EDADV Environmental Correlation Analysis Module
=====================================================================
Beginner-friendly Python, Pandas, NumPy, and Matplotlib script that computes
the Pearson correlation matrix for key environmental, surface, and vegetation
variables, explains key relationships in plain language, and generates an
annotated correlation heatmap.

IMPORTANT SCIENTIFIC & ACADEMIC DISCLOSURES:
  1. Synthetic Data: All 150,000 rows come from a synthetic academic simulation
     (2021–2025), NOT verified real-world Solapur sensor measurements.
  2. Correlation != Causation: A strong Pearson r shows that two variables move
     together in the simulated records; it does NOT prove one causes the other.
  3. Repeated Observations: Records repeat across 100 stations and 1,500 dates,
     so row-level correlations are descriptive summaries rather than independent
     random samples.

Note on existing files:
  `edadv/run_phase2_eda.py` writes `pearson_correlation_matrix.csv` and Figure 06
  for Phase 3 validation. This module reuses `edadv/preprocess_dataset.py` and
  `edadv/descriptive_analysis.py`, adds plain-language relationship interpretations
  plus top positive/negative pair rankings, and saves its own outputs without
  overwriting Phase 2/3 artifacts.

Usage (run from the repository root):
  python edadv/correlation_analysis.py
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # Non-interactive backend for saving PNG charts cleanly
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Allow running directly as `python edadv/correlation_analysis.py`
REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from edadv.descriptive_analysis import resolve_input_csv
from edadv.preprocess_dataset import load_raw_dataset

# ---------------------------------------------------------------------------
# Selected Numerical Environmental & Vegetation Columns (Actual Column Names)
# ---------------------------------------------------------------------------
# `wind_direction_deg` is excluded because circular compass angles (0–360°)
# are not suitable for linear Pearson correlation.
CORRELATION_COLUMNS: list[str] = [
    "air_temperature_c",
    "relative_humidity_pct",
    "land_surface_temperature_c",
    "urban_heat_island_intensity_c",
    "solar_radiation_w_m2",
    "wind_speed_mps",
    "ndvi",
    "ndbi",
    "vegetation_cover_pct",
    "tree_canopy_cover_pct",
    "shade_availability_pct",
    "impervious_surface_pct",
    "surface_albedo",
]

VEGETATION_COLUMNS: list[str] = [
    "ndvi",
    "vegetation_cover_pct",
    "tree_canopy_cover_pct",
    "shade_availability_pct",
]

SYNTHETIC_NOTICE = (
    "Synthetic academic simulation data (2021–2025, n=150,000 dependent station/date rows). "
    "Correlation shows association only—it does NOT prove causation."
)


def describe_correlation_strength(r_value: float) -> str:
    """Return a plain-English label for the direction and strength of Pearson r."""
    direction = "positive (move in the same direction)" if r_value >= 0 else "negative (move in opposite directions)"
    abs_r = abs(r_value)
    if abs_r >= 0.70:
        strength = "strong"
    elif abs_r >= 0.30:
        strength = "moderate"
    elif abs_r >= 0.10:
        strength = "weak"
    else:
        strength = "very weak / negligible"
    return f"{strength} {direction}"


def extract_unique_pairs(corr_matrix: pd.DataFrame) -> pd.DataFrame:
    """
    Extract unique upper-triangle variable pairs (excluding diagonal 1.0 self-pairs)
    and sort them from highest to lowest Pearson correlation.
    """
    cols = list(corr_matrix.columns)
    pairs: list[dict[str, object]] = []
    for i in range(len(cols)):
        for j in range(i + 1, len(cols)):
            r_val = float(corr_matrix.iloc[i, j])
            pairs.append(
                {
                    "variable_1": cols[i],
                    "variable_2": cols[j],
                    "pearson_r": round(r_val, 4),
                    "strength": describe_correlation_strength(r_val),
                }
            )
    return (
        pd.DataFrame(pairs)
        .sort_values("pearson_r", ascending=False)
        .reset_index(drop=True)
    )


def print_relationship_insights(corr_matrix: pd.DataFrame, pairs_df: pd.DataFrame) -> None:
    """Print simple, beginner-friendly explanations of key environmental correlations."""
    print("\n" + "=" * 86)
    print("KEY ENVIRONMENTAL CORRELATION FINDINGS (PLAIN-LANGUAGE SUMMARY)")
    print("=" * 86)

    # 1. Air temperature vs. Relative humidity
    r_air_rh = float(corr_matrix.loc["air_temperature_c", "relative_humidity_pct"])
    print(f"\n1. Air Temperature vs. Relative Humidity (`air_temperature_c` vs `relative_humidity_pct`):")
    print(f"   Pearson r = {r_air_rh:+.3f} -> {describe_correlation_strength(r_air_rh)}.")
    print(
        "   Simple explanation: In the simulated records, higher air temperatures tend to "
        "occur alongside lower relative humidity percentages (and cooler/monsoon periods "
        "have higher humidity). This is an observed association, not proof of causation."
    )

    # 2. Air temperature vs. Land surface temperature
    r_air_lst = float(corr_matrix.loc["air_temperature_c", "land_surface_temperature_c"])
    print(f"\n2. Air Temperature vs. Land Surface Temperature (`air_temperature_c` vs `land_surface_temperature_c`):")
    print(f"   Pearson r = {r_air_lst:+.3f} -> {describe_correlation_strength(r_air_lst)}.")
    print(
        "   Simple explanation: Ambient air temperature and ground surface temperature rise "
        "and fall closely together across seasons and days in the dataset, though LST reaches "
        "higher extremes than air temperature. Correlation alone does not prove causal direction."
    )

    # 3. Temperature vs. Vegetation attributes
    print("\n3. Temperature (`air_temperature_c` & `land_surface_temperature_c`) vs. Vegetation Attributes:")
    for veg_col in VEGETATION_COLUMNS:
        r_veg_air = float(corr_matrix.loc[veg_col, "air_temperature_c"])
        r_veg_lst = float(corr_matrix.loc[veg_col, "land_surface_temperature_c"])
        print(
            f"   - {veg_col:<24s}: with air_temp r = {r_veg_air:+.3f} | "
            f"with LST r = {r_veg_lst:+.3f}"
        )
    print(
        "   Simple explanation: All four vegetation attributes show negative correlations "
        "with temperature (stronger for land surface temperature than air temperature). "
        "Areas with denser greenery and shade tend to have lower simulated surface temperatures, "
        "whereas built-up NDBI (`ndbi` vs `land_surface_temperature_c`: "
        f"r = {float(corr_matrix.loc['ndbi', 'land_surface_temperature_c']):+.3f}) moves positively "
        "with surface temperature. Again, these reflect simulation patterns, not causal proof."
    )

    # 4. Strongest positive and negative correlations
    print("\n4. Strongest Positive Correlations (Top 5 Pairs):")
    for idx, row in pairs_df.head(5).iterrows():
        print(
            f"   #{idx + 1}: {row['variable_1']} <-> {row['variable_2']} "
            f"(r = {row['pearson_r']:+.4f})"
        )

    print("\n5. Strongest Negative Correlations (Top 5 Pairs):")
    strongest_neg = pairs_df.sort_values("pearson_r", ascending=True).head(5).reset_index(drop=True)
    for idx, row in strongest_neg.iterrows():
        print(
            f"   #{idx + 1}: {row['variable_1']} <-> {row['variable_2']} "
            f"(r = {row['pearson_r']:+.4f})"
        )
    print("=" * 86)


def plot_correlation_heatmap(corr_matrix: pd.DataFrame, output_path: Path) -> None:
    """
    Generate an annotated Matplotlib correlation heatmap with cell values.
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)
    n_vars = len(corr_matrix)
    labels = list(corr_matrix.columns)
    values = corr_matrix.to_numpy(dtype=float)

    fig, ax = plt.subplots(figsize=(12.5, 10.2))
    im = ax.imshow(values, cmap="coolwarm", vmin=-1.0, vmax=1.0, aspect="auto")

    cbar = fig.colorbar(im, ax=ax, fraction=0.042, pad=0.03)
    cbar.set_label("Pearson Correlation Coefficient (r)", fontsize=10)

    ax.set_xticks(np.arange(n_vars))
    ax.set_yticks(np.arange(n_vars))
    ax.set_xticklabels(labels, rotation=45, ha="right", fontsize=9)
    ax.set_yticklabels(labels, fontsize=9)

    # Annotate each cell with its correlation value in contrasting text color
    for row_idx in range(n_vars):
        for col_idx in range(n_vars):
            val = values[row_idx, col_idx]
            text_color = "white" if abs(val) >= 0.55 else "#111827"
            ax.text(
                col_idx,
                row_idx,
                f"{val:.2f}",
                ha="center",
                va="center",
                color=text_color,
                fontsize=8,
                fontweight="bold" if row_idx != col_idx and abs(val) >= 0.7 else "normal",
            )

    ax.set_title(
        "Pearson Correlation Heatmap — Environmental & Vegetation Variables",
        fontsize=13.5,
        fontweight="bold",
        pad=14,
    )
    fig.text(0.01, 0.01, SYNTHETIC_NOTICE, fontsize=8, color="#555555")
    fig.tight_layout(rect=(0, 0.035, 1, 1))
    fig.savefig(output_path, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def cross_check_phase2_correlations(corr_matrix: pd.DataFrame, pairs_csv: Path) -> None:
    """Verify key pairs against existing Phase 2 `correlation_pairs.csv` if present."""
    if not pairs_csv.is_file():
        return
    ref_df = pd.read_csv(pairs_csv)
    lookup = {
        frozenset((row["variable_1"], row["variable_2"])): float(row["pearson_r"])
        for _, row in ref_df.iterrows()
    }
    key_pairs = [
        ("air_temperature_c", "relative_humidity_pct"),
        ("air_temperature_c", "land_surface_temperature_c"),
        ("ndvi", "land_surface_temperature_c"),
        ("ndbi", "land_surface_temperature_c"),
    ]
    mismatches = 0
    for a, b in key_pairs:
        expected = lookup.get(frozenset((a, b)))
        if expected is not None and abs(float(corr_matrix.loc[a, b]) - expected) >= 1e-4:
            mismatches += 1
    if mismatches == 0:
        print(f"[OK] Cross-check passed against existing Phase 2 correlations: {pairs_csv.name}")
    else:
        print(f"[!] Found {mismatches} correlation differences vs {pairs_csv.name}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        type=Path,
        default=None,
        help="Optional CSV path (defaults to cleaned CSV if present, else raw CSV).",
    )
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=REPO_ROOT / "edadv" / "outputs" / "environmental_pearson_correlation_matrix.csv",
        help="Destination CSV path for the Pearson correlation matrix.",
    )
    parser.add_argument(
        "--output-fig",
        type=Path,
        default=REPO_ROOT / "edadv" / "figures" / "17_environmental_correlation_heatmap.png",
        help="Destination PNG path for the Matplotlib correlation heatmap.",
    )
    args = parser.parse_args()

    input_csv = resolve_input_csv(REPO_ROOT, args.input)
    print(f"[1/5] Loading dataset (read-only): {input_csv}")
    df = load_raw_dataset(input_csv)
    print(f"      Loaded {df.shape[0]:,} rows x {df.shape[1]} columns.")

    missing = [col for col in CORRELATION_COLUMNS if col not in df.columns]
    if missing:
        raise KeyError(f"Missing required columns from dataset: {missing}")

    # Convert selected columns to numeric and compute Pearson correlation matrix
    print(f"[2/5] Computing Pearson correlation matrix for {len(CORRELATION_COLUMNS)} columns...")
    numeric_df = df[CORRELATION_COLUMNS].apply(pd.to_numeric, errors="coerce")
    corr_matrix = numeric_df.corr(method="pearson").round(4)

    # Extract ranked pairs and print plain-language insights
    pairs_df = extract_unique_pairs(corr_matrix)
    print_relationship_insights(corr_matrix, pairs_df)

    # Cross-check against existing Phase 2 output
    print("\n[3/5] Cross-checking against existing Phase 2 correlation pairs...")
    cross_check_phase2_correlations(
        corr_matrix, REPO_ROOT / "edadv" / "outputs" / "correlation_pairs.csv"
    )

    # Save correlation matrix CSV
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    corr_matrix.to_csv(args.output_csv, index=True, index_label="variable", encoding="utf-8")
    print(f"[4/5] Saved Pearson correlation matrix CSV to: {args.output_csv}")

    # Generate Matplotlib heatmap
    plot_correlation_heatmap(corr_matrix, args.output_fig)
    print(f"[5/5] Saved correlation heatmap PNG to: {args.output_fig}")
    print(f"\n[NOTE] {SYNTHETIC_NOTICE}")
    print("[OK] Correlation analysis completed successfully!")


if __name__ == "__main__":
    main()
