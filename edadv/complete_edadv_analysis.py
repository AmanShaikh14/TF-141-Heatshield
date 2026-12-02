
# ============================================================
# HEATSHIELD - COMPLETE EDADV ANALYTICS SYSTEM
# Environmental Data Analysis and Visualization
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# ------------------------------------------------------------
# 1. CONFIGURATION
# ------------------------------------------------------------

DATASET_PATH = "Heat Shield Master Dataset.csv"

OUTPUT_DIR = "edadv_results"

os.makedirs(OUTPUT_DIR, exist_ok=True)

print("=" * 60)
print("       HEATSHIELD ENVIRONMENTAL ANALYTICS")
print("=" * 60)


# ------------------------------------------------------------
# 2. LOAD DATASET
# ------------------------------------------------------------

df = pd.read_csv(DATASET_PATH)

print("\nDATASET LOADED SUCCESSFULLY")

print("Total Records:", df.shape[0])
print("Total Attributes:", df.shape[1])

print("\nFIRST FIVE RECORDS")
print(df.head())


# ------------------------------------------------------------
# 3. DATASET INFORMATION
# ------------------------------------------------------------

print("\nDATASET INFORMATION")

print(df.info())

print("\nSTATISTICAL SUMMARY")

print(df.describe(include="all"))

# Save statistical summary
df.describe(include="all").to_csv(
    f"{OUTPUT_DIR}/statistical_summary.csv"
)


# ------------------------------------------------------------
# 4. DATA QUALITY ANALYSIS
# ------------------------------------------------------------

print("\nDATA QUALITY ANALYSIS")

missing_values = df.isnull().sum()

missing_percentage = (
    df.isnull().mean() * 100
)

quality_report = pd.DataFrame({
    "Missing Values": missing_values,
    "Missing Percentage": missing_percentage
})

quality_report.to_csv(
    f"{OUTPUT_DIR}/data_quality_report.csv"
)

print(quality_report)

duplicate_count = df.duplicated().sum()

print("\nDuplicate Records:", duplicate_count)


# ------------------------------------------------------------
# 5. NUMERICAL COLUMN DETECTION
# ------------------------------------------------------------

numeric_df = df.select_dtypes(include=np.number)

print("\nNUMERICAL ATTRIBUTES")

print(list(numeric_df.columns))


# ------------------------------------------------------------
# 6. CORRELATION ANALYSIS
# ------------------------------------------------------------

correlation = numeric_df.corr()

correlation.to_csv(
    f"{OUTPUT_DIR}/correlation_matrix.csv"
)

plt.figure(figsize=(14, 10))

plt.imshow(
    correlation,
    cmap="coolwarm",
    aspect="auto",
    vmin=-1,
    vmax=1
)

plt.colorbar(label="Correlation Coefficient")

plt.xticks(
    range(len(correlation.columns)),
    correlation.columns,
    rotation=90
)

plt.yticks(
    range(len(correlation.columns)),
    correlation.columns
)

plt.title("HeatShield Environmental Correlation Matrix")

plt.tight_layout()

plt.savefig(
    f"{OUTPUT_DIR}/correlation_heatmap.png"
)

plt.close()


# ------------------------------------------------------------
# 7. TEMPERATURE DISTRIBUTION
# ------------------------------------------------------------

temperature_columns = [
    col for col in df.columns
    if "temperature" in col.lower()
]

for col in temperature_columns:

    values = pd.to_numeric(
        df[col],
        errors="coerce"
    ).dropna()

    if values.empty:
        continue

    plt.figure(figsize=(9, 5))

    plt.hist(
        values,
        bins=30,
        edgecolor="black"
    )

    plt.title(f"Distribution of {col}")

    plt.xlabel(col)

    plt.ylabel("Frequency")

    plt.tight_layout()

    plt.savefig(
        f"{OUTPUT_DIR}/{col}_distribution.png"
    )

    plt.close()

    print(f"\nTemperature Analysis: {col}")

    print("Mean:", values.mean())

    print("Median:", values.median())

    print("Minimum:", values.min())

    print("Maximum:", values.max())


# ------------------------------------------------------------
# 8. HUMIDITY ANALYSIS
# ------------------------------------------------------------

humidity_columns = [
    col for col in df.columns
    if "humidity" in col.lower()
]

for col in humidity_columns:

    values = pd.to_numeric(
        df[col],
        errors="coerce"
    ).dropna()

    if values.empty:
        continue

    plt.figure(figsize=(9, 5))

    plt.hist(
        values,
        bins=30,
        edgecolor="black"
    )

    plt.title(f"Humidity Distribution - {col}")

    plt.xlabel(col)

    plt.ylabel("Frequency")

    plt.tight_layout()

    plt.savefig(
        f"{OUTPUT_DIR}/{col}_humidity.png"
    )

    plt.close()


# ------------------------------------------------------------
# 9. OUTLIER DETECTION USING IQR
# ------------------------------------------------------------

print("\nOUTLIER DETECTION")

outlier_results = []

for col in numeric_df.columns:

    values = numeric_df[col].dropna()

    if values.empty:
        continue

    # Q1 = 25th percentile
    Q1 = values.quantile(0.25)

    # Q3 = 75th percentile
    Q3 = values.quantile(0.75)

    # IQR measures the middle 50% spread
    IQR = Q3 - Q1

    # Values outside these limits are potential outliers
    lower_bound = Q1 - 1.5 * IQR

    upper_bound = Q3 + 1.5 * IQR

    outliers = values[
        (values < lower_bound) |
        (values > upper_bound)
    ]

    percentage = (
        len(outliers) / len(values) * 100
    )

    outlier_results.append({
        "Column": col,
        "Outlier Count": len(outliers),
        "Outlier Percentage": percentage,
        "Lower Bound": lower_bound,
        "Upper Bound": upper_bound
    })

outlier_df = pd.DataFrame(outlier_results)

outlier_df.to_csv(
    f"{OUTPUT_DIR}/outlier_analysis.csv",
    index=False
)

print(outlier_df)

# Original data is preserved.
# No outliers are automatically deleted.


# ------------------------------------------------------------
# 10. OUTLIER VISUALIZATION
# ------------------------------------------------------------

for col in numeric_df.columns:

    values = numeric_df[col].dropna()

    if values.empty:
        continue

    plt.figure(figsize=(8, 4))

    plt.boxplot(values)

    plt.title(f"Outlier Detection - {col}")

    plt.ylabel(col)

    plt.tight_layout()

    plt.savefig(
        f"{OUTPUT_DIR}/{col}_boxplot.png"
    )

    plt.close()


# ------------------------------------------------------------
# 11. VEGETATION ANALYSIS
# ------------------------------------------------------------

vegetation_columns = [
    col for col in df.columns
    if any(word in col.lower() for word in [
        "vegetation",
        "ndvi",
        "tree",
        "green_cover"
    ])
]

print("\nVEGETATION ATTRIBUTES")

print(vegetation_columns)

temperature_target = next(
    (
        col for col in df.columns
        if "air_temperature" in col.lower()
        or "air temp" in col.lower()
    ),
    None
)

vegetation_results = []

if temperature_target:

    for col in vegetation_columns:

        x = pd.to_numeric(
            df[col],
            errors="coerce"
        )

        y = pd.to_numeric(
            df[temperature_target],
            errors="coerce"
        )

        valid = pd.concat(
            [x, y],
            axis=1
        ).dropna()

        if len(valid) < 2:
            continue

        corr = valid.iloc[:, 0].corr(
            valid.iloc[:, 1]
        )

        vegetation_results.append({
            "Vegetation Attribute": col,
            "Temperature Attribute": temperature_target,
            "Correlation": corr,
            "Valid Records": len(valid)
        })

        plt.figure(figsize=(8, 5))

        plt.scatter(
            valid.iloc[:, 0],
            valid.iloc[:, 1],
            alpha=0.3
        )

        plt.title(
            f"{col} vs {temperature_target}"
        )

        plt.xlabel(col)

        plt.ylabel(temperature_target)

        plt.tight_layout()

        plt.savefig(
            f"{OUTPUT_DIR}/{col}_temperature_scatter.png"
        )

        plt.close()

vegetation_report = pd.DataFrame(
    vegetation_results
)

vegetation_report.to_csv(
    f"{OUTPUT_DIR}/vegetation_analysis.csv",
    index=False
)

print("\nVEGETATION ANALYSIS")

print(vegetation_report)


# ------------------------------------------------------------
# 12. NUMERICAL DISTRIBUTION COMPARISON
# ------------------------------------------------------------

if temperature_target:

    plt.figure(figsize=(10, 5))

    for col in temperature_columns:

        values = pd.to_numeric(
            df[col],
            errors="coerce"
        ).dropna()

        if not values.empty:

            plt.hist(
                values,
                bins=30,
                alpha=0.4,
                label=col
            )

    plt.title("Temperature Distribution Comparison")

    plt.xlabel("Temperature")

    plt.ylabel("Frequency")

    plt.legend()

    plt.tight_layout()

    plt.savefig(
        f"{OUTPUT_DIR}/temperature_comparison.png"
    )

    plt.close()


# ------------------------------------------------------------
# 13. URBAN ZONE COMPARISON
# ------------------------------------------------------------

zone_column = next(
    (
        col for col in df.columns
        if "zone_type" in col.lower()
        or col.lower() == "urban_zone"
    ),
    None
)

if zone_column and temperature_target:

    zone_temperature = df.groupby(
        zone_column
    )[temperature_target].mean()

    zone_temperature.to_csv(
        f"{OUTPUT_DIR}/zone_temperature_comparison.csv"
    )

    plt.figure(figsize=(10, 5))

    zone_temperature.plot(kind="bar")

    plt.title("Average Air Temperature Across Urban Zones")

    plt.xlabel("Urban Zone")

    plt.ylabel("Average Temperature")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig(
        f"{OUTPUT_DIR}/urban_zone_comparison.png"
    )

    plt.close()


# ------------------------------------------------------------
# 14. AUTOMATED ANALYSIS SUMMARY
# ------------------------------------------------------------

summary = []

summary.append("HEATSHIELD EDADV ANALYSIS REPORT")

summary.append("=" * 45)

summary.append(
    f"Total Records: {df.shape[0]}"
)

summary.append(
    f"Total Attributes: {df.shape[1]}"
)

summary.append(
    f"Duplicate Records: {duplicate_count}"
)

summary.append(
    f"Total Missing Values: {df.isnull().sum().sum()}"
)

summary.append(
    f"Numerical Attributes: {len(numeric_df.columns)}"
)

summary.append(
    f"Temperature Attributes: {temperature_columns}"
)

summary.append(
    f"Humidity Attributes: {humidity_columns}"
)

summary.append(
    f"Vegetation Attributes: {vegetation_columns}"
)

summary.append(
    "Potential outliers were identified using the IQR method."
)

summary.append(
    "Correlation indicates association, not causation."
)

summary.append(
    "The original dataset was preserved."
)

summary.append(
    "All findings are based on synthetic academic data."
)

with open(
    f"{OUTPUT_DIR}/final_analysis_summary.txt",
    "w"
) as file:

    file.write("\n".join(summary))


# ------------------------------------------------------------
# 15. FINAL OUTPUT
# ------------------------------------------------------------

print("\n" + "=" * 60)

print("HEATSHIELD EDADV ANALYSIS COMPLETED")

print("=" * 60)

print("\nGenerated files are available in:")

print(OUTPUT_DIR)

print("\nAnalysis includes:")

print("1. Dataset Inspection")

print("2. Data Quality Analysis")

print("3. Statistical Analysis")

print("4. Temperature Analysis")

print("5. Humidity Analysis")

print("6. Correlation Analysis")

print("7. IQR Outlier Detection")

print("8. Vegetation Analysis")

print("9. Urban Zone Comparison")

print("10. Data Visualization")

print("11. Final Summary Report")

print("\nThank you for using HeatShield!")
```
