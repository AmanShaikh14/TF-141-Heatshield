# HeatShield – Correlation Analysis

## 1. Introduction
Correlation analysis is a statistical technique used to identify relationships between numerical variables.

In HeatShield, correlation analysis helps explore relationships between temperature and other environmental factors.

## 2. Types of Correlation

### Positive Correlation
Two variables tend to increase together.

### Negative Correlation
When one variable increases, the other tends to decrease.

### Zero or Weak Correlation
There is little or no linear relationship between two variables.

## 3. Pearson Correlation
Pearson correlation measures the strength and direction of a linear relationship between two numerical variables.

Its value ranges from -1 to +1.

- +1 indicates perfect positive correlation.
- -1 indicates perfect negative correlation.
- 0 indicates no linear correlation.

## 4. Environmental Applications
Correlation analysis can be used to explore:
- Air temperature and humidity.
- Air temperature and land surface temperature.
- Vegetation indicators and air temperature.
- Urban density and temperature.

## 5. Python Implementation

```python
correlation_matrix = df.corr(numeric_only=True)

print(correlation_matrix)
```

## 6. Visualization

A correlation heatmap can help visualize relationships between numerical environmental attributes.

Matplotlib can be used to display the correlation matrix.

## 7. Important Observation
Correlation does not prove causation. A relationship between two environmental variables does not necessarily mean that one causes changes in the other.

## 8. Conclusion
Correlation analysis helps identify statistical relationships and supports further investigation of urban environmental patterns.
