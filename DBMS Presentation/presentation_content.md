# HeatShield: DBMS Project Presentation Content & Oral Script

**Course:** Database Management Systems (SC2110) | Total Marks: 20  
**Academic Institution:** MIT Vishwaprayag University (MIT-VPU), Solapur  
**Team:** TF-141 | Academic Year: 2026–2027  
**Presentation Deck:** 14 Professional Slides

---

## Slide 1: Title Slide
- **Title:** HeatShield: Relational Database Architecture & Urban Heat Island Analysis
- **Course & Code:** Database Management Systems (SC2110)
- **Academic Assessment:** ISA Team Course Project (20 Marks)
- **Institution:** MIT Vishwaprayag University (MIT-VPU), Solapur
- **Team Name:** TF-141
- **Team Members & Credentials:**
  - **Bhavin Shankur (SCFU425014)** — Backend Architecture & Database Engineering (Lead)
  - **Aman Shaikh (SCFU425013)** — Exploratory Data Analysis & Visualization (EDADV)
  - **Furqan Bagwan (SCFU425004)** — Frontend Application & Interactive Dashboard
- **Presenter Notes:**  
  *"Good morning respected evaluators and faculty members. Today, Team TF-141 is proud to present our Database Management Systems ISA project for HeatShield—an urban heat island exposure analysis and cooling intelligence relational database engineered specifically for Solapur, Maharashtra."*

---

## Slide 2: Project Motivation & Problem Statement
- **What is HeatShield?**  
  An enterprise-grade climate intelligence platform analyzing microclimate observations, satellite remote sensing, demographic exposure, and urban cooling interventions.
- **The Environmental Problem:**  
  Solapur experiences extreme summer temperatures exceeding 42°C to 45°C. Impervious concrete, lack of tree cover, and high building density trap heat, creating severe localized Urban Heat Islands (UHI).
- **The Core Database Challenge:**  
  Raw environmental telemetry is commonly delivered as flat, monolithic CSV files. Storing high-frequency observations alongside static geographic data causes catastrophic data redundancy, update anomalies, and poor analytical scalability.
- **Presenter Notes:**  
  *"Urban heat islands pose a grave public health risk in semi-arid regions like Solapur. To evaluate cooling interventions effectively, municipal planners need a robust, consistent, and normalized relational database that eliminates redundant records and provides sub-second spatial querying."*

---

## Slide 3: Master Dataset Overview & Academic Disclosure
- **Dataset Identification:** `Heat Shield Master Dataset.csv`
- **Volume & Metrics:**
  - **150,000 Records** (Panel time-series across 2021–2025).
  - **57 Attributes** spanning atmospheric, optical, demographic, and intervention domains.
  - **100 Monitoring Stations** situated across Solapur's urban agglomeration.
  - **1,500 Unique Observation Timestamps** (diurnal tracking).
- **Study Area Boundaries:**  
  Solapur municipal bounding coordinates: $17.6120^\circ\text{N} - 17.7220^\circ\text{N}$, $75.8360^\circ\text{E} - 75.9620^\circ\text{E}$.
- **Academic & Synthetic Simulation Disclosure:**  
  *Transparent Academic Note:* The dataset is computationally simulated academic data calibrated to Solapur's geographic and meteorological baseline. It is designed to demonstrate advanced RDBMS architecture, normalization, and complex SQL querying.
- **Presenter Notes:**  
  *"Our master dataset comprises exactly 150,000 rows and 57 columns representing 100 monitoring stations tracked across 1,500 time points. In compliance with research ethics, we explicitly disclose that this is synthetic academic simulation data engineered to model real-world municipal conditions."*

---

## Slide 4: Database Requirements & Relational Objectives
- **Why a Relational Database?**
  - **Eliminate Structural Redundancy:** Reduces spatial attribute duplication by 99.93%.
  - **Enforce Referential Integrity:** Foreign Key constraints guarantee that observations cannot reference non-existent stations.
  - **Support ACID Transactions:** MySQL's InnoDB storage engine ensures atomic batch ingestion with zero corruption.
  - **Enable Multi-Table Analytical SQL:** Optimized B-tree indexes allow fast JOINs across atmospheric facts, satellite spectral indices, and public health risk tiers.
- **Presenter Notes:**  
  *"A flat CSV cannot prevent orphan records or enforce data types. By migrating to a 3NF relational database using MySQL's InnoDB engine, we guarantee ACID transactions, strict referential integrity, and sub-second query execution across 150,000 records."*

---

## Slide 5: Entity-Relationship (ER) Diagram
- **Visual Display:** Embedded `er_diagram.png`.
- **Core Entities Identified:**
  1. `LOCATIONS` (Station Dimension)
  2. `LAND_COVER` (Morphological Baseline)
  3. `WEATHER_OBSERVATIONS` (Atmospheric Fact)
  4. `SURFACE_OBSERVATIONS` (Remote Sensing Fact)
  5. `HEAT_ASSESSMENTS` (Public Health Fact)
  6. `INTERVENTIONS` (Cooling Decision Fact)
- **Relationships & Cardinality:**
  - `LOCATIONS` $\xrightarrow{1 : 1}$ `LAND_COVER` (Total participation: each station has one morphological baseline).
  - `LOCATIONS` $\xrightarrow{1 : N}$ `WEATHER_OBSERVATIONS` (One station records 1,500 time-series observations).
  - `WEATHER_OBSERVATIONS` $\xrightarrow{1 : 1}$ `SURFACE_OBSERVATIONS`, `HEAT_ASSESSMENTS`, `INTERVENTIONS` (Strict vertical co-registration via `record_id`).
- **Presenter Notes:**  
  *"Here is our final Entity-Relationship diagram. Notice the clean separation between the spatial station dimension and the temporal fact tables. Stations have a 1-to-many relationship with weather observations, which in turn co-register 1-to-1 with satellite readings, thermal assessments, and cooling interventions."*

---

## Slide 6: Normalized Entities & Relational Attributes
- **Station Dimension:**  
  `locations(location_id PK, location_name UK, zone_type, city, state, country, latitude, longitude, elevation_m, population_density_per_km2, distances, infrastructure, vulnerable_population_index)`
- **Morphological Baseline:**  
  `land_cover(location_id PK/FK, zone_type, base_vegetation_cover_pct, base_impervious_surface_pct, base_building_density_index, base_road_density_km_per_km2, base_tree_canopy_cover_pct, surface_albedo)`
- **Observation Fact Tables:**  
  - `weather_observations`: Air temperature, max/min temperature, relative humidity, wind velocity, solar radiation, barometric pressure.
  - `surface_observations`: Radiative LST, thermal anomaly, NDVI, NDBI, NDWI, surface albedo, shade availability.
  - `heat_assessments`: UHI intensity, pedestrian exposure, heat exposure index, categorical heat risk tiers.
  - `interventions`: Shade gap index, green cover deficit %, cooling priority score (CPS), recommended action.
- **Presenter Notes:**  
  *"Each entity has a tightly defined academic and operational scope. By separating static baseline land cover from time-varying remote sensing observations, we avoid recalculating spatial averages during every analytical query."*

---

## Slide 7: Functional Dependencies (FD) Analysis
- **Formal Definition:** $X \rightarrow Y$ holds if tuples with identical $X$ values must have identical $Y$ values.
- **Key Real-World FDs Identified in the Dataset:**
  1. $\text{location\_id} \rightarrow \{\text{location\_name}, \text{zone\_type}, \text{latitude}, \text{longitude}, \text{elevation}, \text{pop\_density}, \dots\}$  
     *(Proved: 100 stations have 1 distinct value per location ID across all 150,000 rows).*
  2. $\text{observation\_date} \rightarrow \{\text{year}, \text{month}, \text{day}, \text{season}\}$  
     *(Calendar dates strictly determine calendar components and seasons).*
  3. $\text{month} \rightarrow \text{season}$  
     *(Months {3,4,5} $\rightarrow$ Summer; {6,7,8,9} $\rightarrow$ Monsoon; {10,11} $\rightarrow$ Post-Monsoon; {12,1,2} $\rightarrow$ Winter).*
  4. $\{\text{location\_id}, \text{observation\_datetime}\} \rightarrow \{\text{air\_temperature\_c}, \text{LST}, \text{UHI}, \text{cooling\_priority\_score}\}$  
     *(Full functional dependency on the complete composite candidate key).*
- **Presenter Notes:**  
  *"We systematically analyzed the entire dataset to discover true functional dependencies. For example, location_id strictly determines all 14 geographic and demographic attributes. This mathematical proof forms the foundation of our normalization."*

---

## Slide 8: Candidate Keys & Attribute Closure Analysis
- **Attribute Closure Algorithm:**  
  To verify candidate keys, we computed the attribute closure $X^+$ by iteratively applying functional dependencies until no new attributes could be added.
- **Closure Proofs:**
  1. **Surrogate Key $\{\text{record\_id}\}^+$:**  
     $\{\text{record\_id}\} \rightarrow \{\text{location\_id}, \text{observation\_datetime}, \dots\} \implies \{\text{record\_id}\}^+ = \text{All 57 Attributes}$.  
     *Minimal Superkey $\implies$ Selected Primary Key.*
  2. **Natural Composite Key $\{\text{location\_id}, \text{observation\_datetime}\}^+$:**  
     $\{\text{location\_id}\} \rightarrow \text{Spatial attributes}$;  
     $\{\text{observation\_datetime}\} \rightarrow \text{Calendar attributes}$;  
     $\{\text{location\_id}, \text{observation\_datetime}\} \rightarrow \text{All Observations}$.  
     $\implies \{\text{location\_id}, \text{observation\_datetime}\}^+ = \text{All 57 Attributes}$.  
     *Neither proper subset is a superkey $\implies$ Valid Natural Candidate Key (Enforced as UNIQUE).*
- **Presenter Notes:**  
  *"We proved that record_id is a minimal superkey using formal attribute closure. We also proved that (location_id, observation_datetime) is a minimal natural composite key and enforced it with a UNIQUE constraint in MySQL."*

---

## Slide 9: Step-by-Step Normalization (UNF to BCNF)
- **UNF $\rightarrow$ 1NF:**  
  All 57 columns contain atomic values, with no repeating groups. The dataset inherently satisfies 1NF.
- **1NF $\rightarrow$ 2NF (Removing Partial Dependencies):**  
  In 1NF, spatial attributes depended solely on $\text{location\_id}$, a proper subset of the composite candidate key $\{\text{location\_id}, \text{datetime}\}$.  
  *Action:* Decomposed into `locations` (100 rows) and `observations` (150,000 rows).
- **2NF $\rightarrow$ 3NF (Removing Transitive Dependencies):**  
  Stationary land cover baselines and multi-domain facts created transitive dependencies: $\text{record\_id} \rightarrow \text{location\_id} \rightarrow \text{base\_impervious\_surface\_pct}$.  
  *Action:* Decomposed into 6 focused tables (`locations`, `land_cover`, `weather`, `surface`, `assessments`, `interventions`).
- **3NF $\rightarrow$ BCNF (Checking Determinants):**  
  Every determinant of a non-trivial FD is a verified superkey. **Full BCNF is satisfied.**
- **Presenter Notes:**  
  *"This slide summarizes our normalization journey. We eliminated partial dependencies to reach 2NF, decomposed transitive baselines and multi-domain telemetry to achieve 3NF, and verified that every determinant is a superkey to satisfy Boyce-Codd Normal Form."*

---

## Slide 10: MySQL Relational Schema & Declarative Constraints
- **Database Engine:** MySQL 8.0+ / 9.x (InnoDB, `utf8mb4`).
- **Comprehensive Constraints Implemented:**
  - **PRIMARY KEY:** Enforced on every table (`location_id`, `record_id`).
  - **FOREIGN KEY:** `ON DELETE CASCADE ON UPDATE CASCADE` maintaining referential integrity across all relationships.
  - **UNIQUE:** `uq_locations_name` and `uq_weather_station_time`.
  - **CHECK:**
    - Solapur geographic bounding box: `latitude BETWEEN 17.50 AND 17.85`, `longitude BETWEEN 75.75 AND 76.10`.
    - Temperature hierarchy: `min_air_temperature_c <= air_temperature_c AND air_temperature_c <= max_air_temperature_c`.
    - Percentage ranges: `0.0 <= relative_humidity_pct <= 100.0`, `0.0 <= vegetation_cover_pct <= 100.0`.
    - Risk categories: `heat_risk_category IN ('Low', 'Moderate', 'High', 'Very High')`.
- **Presenter Notes:**  
  *"Our schema.sql implements rigorous constraints. We added domain CHECK constraints enforcing Solapur's geographic coordinates, percentage bounds between 0 and 100, and a meteorological consistency check ensuring minimum temperatures never exceed ambient or maximum temperatures."*

---

## Slide 11: Complete Dataset Ingestion & Automated Verification
- **Challenge of Scale:**  
  Populating 150,000 records across 6 normalized tables without manual omission or timeout errors.
- **Two Verified Ingestion Methods:**
  1. **Native MySQL `LOAD DATA LOCAL INFILE`:** Documented in `data.sql` for high-throughput disk streaming.
  2. **Automated Python Ingestion (`scripts/import_dataset.py`):** Uses parameterized chunked batch inserts (5,000 rows/batch) with PyMySQL, completing full loading in ~20 seconds.
- **Automated Verification Audit (`verification.sql`):**
  - All 100 stations and 150,000 observations verified.
  - Zero duplicate primary keys detected.
  - Zero orphaned foreign key references.
  - Zero illegal nulls.
  - **Result:** 100% of audit tests output `PASS`.
- **Presenter Notes:**  
  *"We did not just insert a tiny sample. We built an automated Python pipeline that loads the entire 150,000-record dataset into MySQL in 20 seconds. Our post-import verification script executes 24 automated checks, and every single test passes."*

---

## Slide 12: SQL Demonstration Queries & Analytical Insights
- **Suite of 28 Curated Queries:** Categorized across Basic Projections, Boolean Filters, Aggregations, GROUP BY/HAVING, Multi-table JOINs, Subqueries, Window Functions, and HeatShield Demonstrations.
- **Demonstration Highlights:**
  - **Query 13 (Morphological Zone Thermal Signature):** Revealed Industrial zones exhibit the highest average Land Surface Temperature (40.8°C) with only 4.3% vegetation cover and 91.4% impervious surfaces.
  - **Query 19 (4-Table Cooling Intervention Decision Join):** Correlates ambient weather, satellite LST, and UHI intensity to prioritize reflective cool roofs and misting corridors.
  - **Query 23 (Window Functions - `DENSE_RANK()`):** Partitions summer 2024 observations by urban zone to rank the hottest stations.
  - **Query 28 (Annual Heat Trajectory):** Quantified severe heat hours (≥ 40°C) across Solapur from 2021 to 2025 (~5,800 extreme hours annually).
- **Presenter Notes:**  
  *"Our queries suite demonstrates the real analytical power of the relational model. For example, Query 13 proves that industrial areas have the highest surface temperatures and lowest vegetation cover, while Query 19 performs a 4-table join to output actionable cooling interventions."*

---

## Slide 13: Architectural Challenges & Engineering Decisions
- **Challenge 1: Conditional Nullability in Infrastructure:**  
  `cooling_infrastructure_type` had 84,000 missing values in the raw dataset. We investigated and proved that it is properly `NULL` only when `cooling_infrastructure_present` is `FALSE`. We modeled this cleanly in MySQL as `NULL DEFAULT NULL`.
- **Challenge 2: Multi-Table JOIN Latency:**  
  Executing 4-way joins across 150,000 rows initially risked slow table scans. We resolved this by creating composite B-tree indexes on `(location_id, observation_datetime)`, `zone_type`, `observation_date`, and risk tiers.
- **Challenge 3: Windows Local Infile Security Policies:**  
  MySQL on Windows restricts `LOAD DATA LOCAL INFILE` by default. We engineered `import_dataset.py` with chunked batch transactions to guarantee reliable, push-button execution on any developer machine.
- **Presenter Notes:**  
  *"We overcame three major engineering hurdles: resolving conditional nulls for cooling infrastructure, tuning B-tree indexes for multi-table join performance, and developing an automated Python ingestion script that circumvents Windows local infile security restrictions."*

---

## Slide 14: Conclusion & Project Deliverables Summary
- **Summary of Achievements:**
  - Normalized 57-column flat CSV into a **BCNF 6-table relational schema**.
  - Generated professional ER diagrams and Relational Schemas (Mermaid, PNG, PDF).
  - Authored production-ready `schema.sql`, `data.sql`, `queries.sql` (28 queries), and `verification.sql`.
  - Built reproducible ETL and integrity verification scripts in Python.
  - Prepared 56 oral viva questions covering fundamentals to project defense.
- **Academic Impact:**  
  Delivers a complete, technically sound, and presentation-ready DBMS ISA project worth 20 marks.
- **Q&A:**  
  Thank you for your time. Team TF-141 welcomes questions from the evaluators!
- **Presenter Notes:**  
  *"In conclusion, HeatShield demonstrates the full end-to-end lifecycle of relational database engineering—from mathematical normalization and schema creation to automated data loading and advanced analytical querying. Thank you, and we look forward to your questions."*
