# HeatShield: Demonstration Screenshots & Execution Captures

This directory is designated for storing demonstration screenshots captured during database deployment, data loading, query execution, and academic viva evaluation.

---

## 1. Recommended Viva Screenshot Checklist

For an outstanding academic submission, capture and save the following screenshots in this directory:

| Filename | Recommended Content | Tool / Context |
|---|---|---|
| `01_schema_navigator.png` | MySQL Workbench left-hand Schema Navigator expanded, showing `heatshield_db` and its 6 InnoDB tables (`locations`, `land_cover`, `weather_observations`, etc.). | MySQL Workbench |
| `02_dataset_import_terminal.png` | Windows PowerShell running `python scripts/import_dataset.py`, displaying the live progress bars and the 150,000-record batch ingestion completing in ~20 seconds. | PowerShell / Terminal |
| `03_verification_audit_pass.png` | Execution output of `verification.sql` in MySQL Workbench or CLI showing all 24 automated checks displaying `PASS`. | Workbench / CLI |
| `04_query09_climate_aggregates.png` | Result Grid of Query 9: Total count (150,000), Min Temp (19.35°C), Max Temp (46.81°C), and Mean Temp (34.28°C). | MySQL Workbench |
| `05_query13_zone_lst_analysis.png` | Result Grid of Query 13: Showing Industrial and Road zones with peak Land Surface Temperatures and lowest vegetation cover. | MySQL Workbench |
| `06_query19_4way_intervention_join.png` | Result Grid of Query 19: The 4-table join synthesizing weather, remote sensing, UHI risk, and prioritized cooling interventions. | MySQL Workbench |
| `07_query23_dense_rank_window.png` | Result Grid of Query 23: CTE and `DENSE_RANK() OVER (PARTITION BY zone_type ...)` ranking the hottest stations per zone. | MySQL Workbench |
| `08_er_diagram_view.png` | Full-screen display of the generated ER Diagram (`diagrams/er_diagram.png`) or MySQL Workbench Reverse Engineered EER Diagram. | Image Viewer / Workbench |

---

## 2. How to Capture Screenshots on Windows

1. Run the query or script in MySQL Workbench or PowerShell.
2. Press `Win + Shift + S` to activate the Snipping Tool.
3. Select the query editor, SQL script, and the resulting tabular grid.
4. Save the file into this folder using the filenames listed above.
