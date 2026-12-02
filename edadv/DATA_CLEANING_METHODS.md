# HeatShield – Data Cleaning Methods

## 1. Introduction
Data cleaning is an important step in Exploratory Data Analysis (EDA). It helps improve data quality before performing statistical analysis and visualization.

## 2. Dataset Inspection
The dataset is initially inspected to understand:
- Number of rows and columns.
- Column names.
- Data types.
- Missing values.
- Duplicate records.

## 3. Missing Value Handling
Missing values are identified using Pandas.

Depending on the column and the amount of missing data, suitable handling methods can be selected.

Examples include:
- Removing records when appropriate.
- Replacing missing numerical values using the mean or median.
- Replacing missing categorical values using the mode.

## 4. Duplicate Detection
Duplicate records are identified to avoid unnecessary repetition.

Pandas provides the duplicated() function for this purpose.

## 5. Data Type Checking
Column data types are checked to ensure that numerical, categorical and date-related information is stored appropriately.

## 6. Data Validation
Environmental values and geographical information should be checked for invalid or unexpected entries.

## 7. Conclusion
Data cleaning improves dataset consistency and prepares environmental data for further analysis.

The original dataset should be preserved so that cleaning operations do not permanently modify the source data.
