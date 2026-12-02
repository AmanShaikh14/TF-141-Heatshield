# HeatShield — Complete EDA PowerPoint Presentation Outline

**Output File:** `edadv/presentation/HeatShield_EDA_Presentation.pptx`  
**Generator Script:** [`edadv/presentation/create_eda_presentation.py`](create_eda_presentation.py)  
**Slide Format:** Widescreen 16:9 (`13.333" × 7.5"`)  
**Total Slides:** 12  

---

## Generation Command

Run from the repository root in Anaconda Prompt or your Python environment:

```powershell
pip install python-pptx
python edadv/presentation/create_eda_presentation.py
```

---

## Slide-by-Slide Content Manifest

| Slide | Title | Visuals / Key Content |
|---|---|---|
| **1** | **HeatShield: Urban Heat Exposure Analysis & Cooling Intelligence** | Dark hero title slide; MIT-VPU Solapur, Semester III (EDADV), Team TF-141 (`Bhavin Shankur`, `Furqan Bagwan`, `Aman Shaikh`). |
| **2** | **Team Members & Integrated Capstone Roles** | 3 equal cards: Bhavin Shankur (Team Leader & Project Lead · DBMS), Furqan Bagwan (Frontend · FSD-1), Aman Shaikh (EDADV Lead). |
| **3** | **Introduction & Problem Statement** | Solapur semi-arid heat context, UHI mechanics, synthetic simulation disclosure, and problem statement. |
| **4** | **Key EDA Objectives** | 5 rubric-aligned objectives covering multi-file loading, cleaning, statistical EDA, visualizations, and honest limitations. |
| **5** | **Dataset Description & Multi-File Relationships** | Master CSV (`150,000 × 57`, SHA-256 `b9e73ed1...`), Excel Dictionary (`Heat Shield Dictionary.xlsx`), and 4 companion relational CSVs. |
| **6** | **EDA Methodology** | 3-stage pipeline: Audit & Cleaning → Descriptive & Correlation → Inference & Visualization. |
| **7** | **Data Cleaning & Integrity Verification** | 0 missing cells (`keep_default_na=False`), 0 duplicates, leading blank line handling in Surface CSV, 326 gap days, 17 retained May LST extremes. |
| **8** | **Important Graphs: Thermal Distributions & Boxplots** | Embeds `01_temperature_humidity_distributions.png` & `02_core_variable_boxplots.png` with captions. |
| **9** | **Important Graphs: Spectral Drivers & Correlation Matrix** | Embeds `05_lst_vs_vegetation_indices.png` & `06_core_correlation_matrix.png` (`NDVI r=-0.307`, `NDBI r=+0.369`, `Air Temp r=+0.936`). |
| **10** | **Important Graphs: Zone Disparities & Monthly Trends** | Embeds `03_station_level_lst_by_zone.png` & `07_monthly_temperature_patterns.png` (`Industrial 38.47°C` vs `Waterbody 29.48°C`; May `43.58°C` LST peak). |
| **11** | **Key Analytical Findings** | 8.99°C inter-zone gap, ANOVA $F=2895.32$, 34.08% High/Very High risk, OLS $R^2=0.9618$ ($\text{RMSE}=1.360^\circ\text{C}$), site-level $R^2=0.9830$. |
| **12** | **Conclusion & Academic Boundaries** | Summary of hotspot targets, synthetic scope, daytime-only UTC hours (`08:00–20:00`), non-causal limits, and future IoT/satellite steps. |
