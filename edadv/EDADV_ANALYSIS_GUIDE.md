# HeatShield – EDADV Analysis Guide

## 1. Introduction
The EDADV component of HeatShield focuses on analysing environmental data related to urban heat conditions in Solapur, Maharashtra.

The project uses a synthetic dataset containing 150,000 records and 57 attributes.

## 2. Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib

## 3. Data Analysis Process
1. Dataset loading and inspection.
2. Data cleaning and preprocessing.
3. Descriptive statistical analysis.
4. Temperature distribution analysis.
5. Humidity analysis.
6. Correlation analysis.
7. Outlier detection.
8. Vegetation and temperature relationship analysis.
9. Data visualization.

## 4. Outlier Detection
The Interquartile Range (IQR) method is used to identify unusual observations.

IQR = Q3 - Q1

Lower Bound = Q1 - 1.5 × IQR

Upper Bound = Q3 + 1.5 × IQR

Outliers are identified in air temperature, humidity and land surface temperature without automatically deleting them.

## 5. Vegetation and Temperature Analysis
Vegetation-related attributes are analysed to understand their relationship with air temperature.

The analysis includes:
- Vegetation indicators.
- Average temperature comparisons.
- Correlation calculations.
- Scatter plots.
- Comparison bar charts.

Correlation indicates association and does not independently establish causation.

## 6. Data Visualization
Matplotlib is used to generate:
- Temperature distribution plots.
- Box plots.
- Scatter plots.
- Correlation visualizations.
- Comparison bar charts.

## 7. Conclusion
The EDADV component helps explore environmental patterns and relationships between temperature, humidity, vegetation and urban characteristics.

The findings are based on synthetic academic data and should not be interpreted as verified real-world measurements.
