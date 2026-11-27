# HeatShield: Relational Database Architecture & Municipal Cooling Intelligence

**Academic Course:** Database Management Systems (SC2110)  
**Total Assessment Marks:** 20 Marks  
**Academic Institution:** MIT Vishwaprayag University (MIT-VPU), Solapur  
**Project Team:** TF-141  
**Team Members & Specializations:**
- **Bhavin Shankur (SCFU425014)** — Backend Architecture & Database Engineering (Lead)
- **Aman Shaikh (SCFU425013)** — Exploratory Data Analysis & Visualization (EDADV)
- **Furqan Bagwan (SCFU425004)** — Frontend Application & Interactive Dashboard

---

## 1. Executive Summary

**HeatShield** is an academic urban heat island (UHI) exposure analysis and climate cooling-intelligence database system designed for the urban agglomeration of **Solapur, Maharashtra, India**. 

In semi-arid regions like Solapur, summer temperatures routinely exceed 42°C to 45°C. Rapid urbanization, high impervious surface coverage (asphalt, concrete), and low vegetative canopy trap solar irradiance, generating severe localized microclimate heat traps.

The primary DBMS engineering goal of HeatShield was to transition raw, monolithic, and unnormalized environmental monitoring records into a high-performance **Boyce-Codd Normal Form (BCNF) / Third Normal Form (3NF) relational database** in MySQL, complete with declarative integrity constraints, enterprise B-tree indexing, automated ETL pipelines, and a suite of 28 analytical SQL demonstration queries.

> [!NOTE]
> **Academic & Synthetic Simulation Disclosure:**  
> The underlying 150,000-record dataset utilized in this project represents **computationally simulated academic research data** calibrated to Solapur's geographic coordinates (17.6120°N to 17.7220°N, 75.8360°E to 75.9620°E) and climatological baseline across a 5-year observation period (2021–2025). It is designed to demonstrate advanced RDBMS architecture, normalization proofs, and large-scale analytical SQL querying. It must not be cited as official government meteorological station observations.

---

## 2. Directory Structure & Deliverables Manifest

All deliverables for the SC2110 DBMS ISA project are organized within this independent `DBMS Presentation` directory:

```text
DBMS Presentation/
│
├── README.md                           # Master project documentation & index
├── schema.sql                          # MySQL 8.0+/9.x DDL: Database creation, 6 tables, PK, FK, CHECK constraints
├── data.sql                            # Complete dataset population: Direct inserts + fast LOAD DATA commands
├── queries.sql                         # 28 categorized demonstration queries (Basic to Window functions & CTEs)
├── verification.sql                    # 24 post-import automated integrity & constraint audit queries
├── requirements_and_design.md          # Comprehensive functional/non-functional requirements & architectural design
├── normalization.md                    # Formal step-by-step normalization proofs (UNF -> 1NF -> 2NF -> 3NF -> BCNF)
├── functional_dependencies.md          # Mathematical FDs, Armstrong's axioms, and formal attribute closure (X+) proofs
├── data_dictionary.md                  # Complete data dictionary documenting all 74 columns across 6 tables
├── execution_guide.md                  # Windows & MySQL step-by-step beginner-friendly execution manual
├── viva_preparation.md                 # 56 oral viva examination questions & answers across 7 categories
├── presentation_content.md             # Complete 14-slide presentation narrative and speaker transcript
│
├── diagrams/                           # Professional diagram assets
│   ├── er_diagram.mmd                  # Mermaid source code for Entity-Relationship diagram
│   ├── er_diagram.png                  # High-resolution (300 DPI) rendered ER diagram
│   ├── er_diagram.pdf                  # Vector PDF format of ER diagram
│   ├── relational_schema.mmd           # Mermaid source code for Relational Physical Schema
│   └── relational_schema.png           # High-resolution (300 DPI) rendered Relational Schema
│
├── dataset/                            # Cleaned normalized datasets
│   ├── locations.csv                   # Station Dimension table (100 rows × 15 cols)
│   ├── land_cover.csv                  # Morphological Baseline table (100 rows × 8 cols)
│   ├── weather_observations.csv        # Meteorological Fact table (150,000 rows × 18 cols)
│   ├── surface_observations.csv        # Satellite Remote Sensing Fact table (150,000 rows × 15 cols)
│   ├── heat_assessments.csv            # Public Health Risk Fact table (150,000 rows × 10 cols)
│   ├── interventions.csv               # Cooling Decision Fact table (150,000 rows × 8 cols)
│   ├── source_dataset_reference.md     # Provenance, volume, and synthetic simulation disclosure
│   └── README.md                       # Dataset overview and derivation notes
│
├── scripts/                            # Python automation and ETL toolchain
│   ├── prepare_dataset.py              # Normalization ETL script extracting 6 tables from master simulation
│   ├── validate_dataset.py             # Integrity audit script validating keys, constraints, nulls, and ranges
│   ├── import_dataset.py               # Push-button automated MySQL loader (batch chunks of 5,000 rows)
│   ├── render_diagrams.py              # Matplotlib rendering engine generating PNG & PDF diagram assets
│   └── create_presentation.py          # python-pptx script generating 14-slide widescreen presentation deck
│
├── presentation/                       # Team presentation assets
│   ├── DBMS_Project_Presentation.pptx  # Modern 14-slide widescreen PowerPoint presentation deck
│   └── slides_outline.md               # Slide-by-slide structure and presenter notes
│
└── screenshots/                        # Execution evidence directory
    └── README.md                       # Guide for capturing Workbench and terminal screenshots
```

---

## 3. Relational Architecture & Normalization Summary

The HeatShield database decomposes the 57-column raw simulation into a **6-table BCNF normalized relational model**:

```
                       +-------------------+
                       |     LOCATIONS     | (Station Dimension: 100 Rows)
                       | [PK] location_id  |
                       +---------+---------+
                                 |
              +------------------+------------------+
              | 1:1                                 | 1:N
              v                                     v
   +--------------------+               +-----------------------+
   |     LAND_COVER     |               | WEATHER_OBSERVATIONS  | (Meteorological Fact: 150,000 Rows)
   | [PK] location_id   |               | [PK] record_id        |
   +--------------------+               | [FK] location_id      |
                                        +-----------+-----------+
                                                    |
                               +--------------------+--------------------+
                               | 1:1                | 1:1                | 1:1
                               v                    v                    v
                     +--------------------+ +--------------------+ +--------------------+
                     |SURFACE_OBSERVATIONS| |  HEAT_ASSESSMENTS  | |   INTERVENTIONS    |
                     |  [PK] record_id    | |  [PK] record_id    | |  [PK] record_id    |
                     |  [FK] location_id  | |  [FK] location_id  | |  [FK] location_id  |
                     +--------------------+ +--------------------+ +--------------------+
```

### Table Architecture Summary

| Table Name | Relational Classification | Row Count | Primary Key | Foreign Key References | Description |
|---|---|---|---|---|---|
| `locations` | Spatial Dimension | 100 | `location_id` | None | Stable microclimate monitoring stations across 9 urban zones in Solapur. |
| `land_cover` | Morphological Baseline | 100 | `location_id` | `location_id` $\rightarrow$ `locations` | Fixed biophysical baseline averages (impervious surface %, vegetation %, albedo). |
| `weather_observations` | Meteorological Fact | 150,000 | `record_id` | `location_id` $\rightarrow$ `locations` | In-situ atmospheric time-series (air temperature, humidity, wind, solar radiation). |
| `surface_observations` | Remote Sensing Fact | 150,000 | `record_id` | `record_id` $\rightarrow$ `weather`, `location_id` $\rightarrow$ `locations` | Radiative Land Surface Temperature (LST), thermal anomaly, and NDVI/NDBI/NDWI. |
| `heat_assessments` | Public Health Fact | 150,000 | `record_id` | `record_id` $\rightarrow$ `weather`, `location_id` $\rightarrow$ `locations` | Urban Heat Island intensity, pedestrian heat exposure, and risk alert categories. |
| `interventions` | Cooling Decision Fact | 150,000 | `record_id` | `record_id` $\rightarrow$ `weather`, `location_id` $\rightarrow$ `locations` | Shade gap index, green deficit %, Cooling Priority Score, and recommended actions. |

---

## 4. Quick Start Execution Guide

### Step 1: Environment Requirements
Ensure Python 3.10+ and MySQL Server 8.0+ / 9.x are installed on your Windows machine:
```powershell
python -m pip install pandas pymysql python-pptx matplotlib
```

### Step 2: Validate Datasets & Check Constraints
Run the automated integrity audit script to verify row counts, primary key uniqueness, foreign key validity, and zero illegal nulls:
```powershell
python scripts/validate_dataset.py
```
*Expected Output:* `>>> AUDIT PASSED: ALL INTEGRITY & NORMALIZATION CONSTRAINTS SATISFIED! <<<`

### Step 3: Deploy Schema & Ingest All 150,000 Records
Run the push-button database importer. It connects to MySQL, drops and creates `heatshield_db`, deploys `schema.sql`, and batch-inserts all 6 normalized tables (150,000 rows) in ~20 seconds:
```powershell
python scripts/import_dataset.py --user root --password "your_mysql_password"
```

### Step 4: Run Post-Import Automated Verification
Open MySQL Workbench or CLI and run the verification suite:
```sql
SOURCE F:/MIT VishwaPrayag University/3 - Semester/FSD - DBMS - EDADV Combined Project - TF-141/DBMS Presentation/verification.sql;
```
*Expected Result:* All 24 automated SQL checks output `PASS`.

### Step 5: Execute Demonstration Queries
Execute the comprehensive 28-query analytical suite:
```sql
SOURCE F:/MIT VishwaPrayag University/3 - Semester/FSD - DBMS - EDADV Combined Project - TF-141/DBMS Presentation/queries.sql;
```

---

## 5. Overview of Demonstration SQL Queries (`queries.sql`)

The demonstration query suite comprises 28 verified queries organized into 8 distinct technical categories:

1. **Category 1: Basic SELECT Operations (Queries 1–4):** Station inventory projection, meteorological selection, distinct zone typology, and high-density ward filtering.
2. **Category 2: Filtering with Boolean & Relational Operators (Queries 5–8):** Compound boolean logic (`AND`, `OR`), range queries (`BETWEEN 0.20 AND 0.30` albedo), set membership (`IN`), and pattern matching (`LIKE '%Nagar%'`).
3. **Category 3: Aggregate Functions (Queries 9–11):** City-wide atmospheric baseline (`COUNT`, `MIN`, `MAX`, `AVG`), remote sensing spectral extremes, and annual precipitation totals.
4. **Category 4: GROUP BY and HAVING Clauses (Queries 12–15):** Climatological seasonal profiles, morphological zone thermal signatures, and critical UHI severity zones (`HAVING AVG(uhi) > 3.0°C`).
5. **Category 5: Relational JOIN Operations (Queries 16–19):** 1:1 dimension extension inner joins, left joins identifying infrastructure deficits, 3-table thermal gradient joins, and an enterprise 4-table decision-support join.
6. **Category 6: Subqueries (Queries 20–22):** Scalar subqueries calculating temperature exceedance against city-wide mean, subqueries with `IN`, and correlated subqueries with `EXISTS`.
7. **Category 7: Advanced SQL (Queries 23–25):** Common Table Expressions (CTEs), window functions (`DENSE_RANK() OVER (PARTITION BY zone_type ...)`), multi-tier `CASE` statements, and operational analytical database views (`v_heat_health_dashboard`).
8. **Category 8: HeatShield Domain Demonstration (Queries 26–28):** Top 10 urgent cooling hotspots, biophysical cooling efficiency matrices (albedo vs. tree canopy), and 5-year longitudinal heatwave progression tracking.

---

## 6. Academic Assessment Rubric Alignment (20 Marks)

| University Assignment Requirement | Implementation in HeatShield Project | Primary Artifact Location |
|---|---|---|
| **1. ER Diagram** | Full conceptual ER diagram with all entities, attributes, PK/FK, cardinality (1:1, 1:N), and participation constraints. | `diagrams/er_diagram.png`, `.pdf`, `.mmd` |
| **2. Normalization (UNF to BCNF)** | Step-by-step decomposition through UNF, 1NF, 2NF, 3NF, and BCNF audit with real dataset proofs and anomaly explanations. | `normalization.md`, `functional_dependencies.md` |
| **3. MySQL Schema Creation** | Production InnoDB DDL with PK, FK, NOT NULL, UNIQUE, domain CHECK constraints, defaults, and B-tree indexes. | `schema.sql` |
| **4. Complete Dataset Insertion** | Scalable ingestion loading all 150,000 records across 6 tables using native LOAD DATA and automated Python batch scripts. | `data.sql`, `scripts/import_dataset.py`, `dataset/*.csv` |
| **5. Query Demonstration & Viva** | 28 categorized queries demonstrating joins, aggregates, CTEs, and window functions; 56 oral viva questions & answers. | `queries.sql`, `viva_preparation.md` |
| **6. Presentation Material** | 14-slide widescreen PowerPoint presentation deck and speaker outline. | `presentation/DBMS_Project_Presentation.pptx`, `slides_outline.md` |
