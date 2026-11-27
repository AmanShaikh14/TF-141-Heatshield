# HeatShield: PowerPoint Presentation Slides Outline & Speaker Script

**Course:** Database Management Systems (SC2110) | Marks: 20  
**Team:** TF-141 | MIT Vishwaprayag University (MIT-VPU), Solapur  
**Deck File:** `presentation/DBMS_Project_Presentation.pptx` (14 Slides)

---

### Slide 1: Title Slide
- **Header:** HeatShield Relational Database System
- **Subtitle:** Urban Heat Island Exposure Analysis & Cooling Intelligence
- **Course & Code:** SC2110 — Database Management Systems
- **Team Name:** TF-141
- **Team Members:**
  - Bhavin Shankur (SCFU425014) — Backend & Database Lead
  - Aman Shaikh (SCFU425013) — EDA & Data Visualization
  - Furqan Bagwan (SCFU425004) — Frontend & Interactive UI
- **Visuals:** Project Logo, University Name, Professional Navy / Amber Theme.

### Slide 2: Project Introduction & Motivation
- **Header:** Urban Heat Dynamics in Solapur
- **Bullet Points:**
  - Semi-arid climatology with severe summer temperatures exceeding 42°C–45°C.
  - Urban morphological heat trapping: impervious asphalt, dense concrete, sparse canopy.
  - Urgent municipal need for a centralized, normalized decision-support database.
  - Transitioning raw environmental monitoring into actionable cooling prioritization.

### Slide 3: Master Dataset Overview
- **Header:** Dataset Architecture & Simulation Disclosure
- **Bullet Points:**
  - Primary File: `Heat Shield Master Dataset.csv` (66 MB).
  - Exact Volume: 150,000 records × 57 attributes.
  - Spatial Coverage: 100 monitoring stations across Solapur urban agglomeration.
  - Temporal Scope: 1,500 observation timestamps (2021–2025).
  - *Academic Disclosure:* Computationally simulated research dataset calibrated to Solapur microclimate.

### Slide 4: Database Requirements & Relational Objectives
- **Header:** Why a Normalized Relational Database?
- **Bullet Points:**
  - Eliminate Flat-File Redundancy: 100 stations replicated 1,500 times in CSV (99.93% redundancy).
  - Prevent Anomalies: Protects against insertion, update, and deletion anomalies.
  - Enforce Referential Integrity: Declarative Foreign Keys prevent orphaned observations.
  - High-Speed Querying: B-tree indexing for sub-second analytical aggregations.

### Slide 5: Entity-Relationship (ER) Diagram
- **Header:** Final Conceptual ER Model
- **Bullet Points:**
  - 6 Core Entities: `locations`, `land_cover`, `weather_observations`, `surface_observations`, `heat_assessments`, `interventions`.
  - Cardinalities: `locations` (1:1 with `land_cover`, 1:N with observations).
  - Fact Co-Registration: Strict 1:1 vertical table partitioning on `record_id`.
- **Visuals:** Embedded high-resolution ER Diagram.

### Slide 6: Entities, Attributes & Keys
- **Header:** Normalized Relational Tables
- **Bullet Points:**
  - `locations` (100 Rows): Station PK `location_id`, coordinates, population density.
  - `land_cover` (100 Rows): PK/FK `location_id`, base albedo, vegetation %, road density.
  - `weather_observations` (150,000 Rows): PK `record_id`, air temperature, humidity, wind.
  - `surface_observations` (150,000 Rows): PK/FK `record_id`, LST, NDVI, NDBI, NDWI.
  - `heat_assessments` (150,000 Rows): PK/FK `record_id`, UHI intensity, risk tiers.
  - `interventions` (150,000 Rows): PK/FK `record_id`, cooling priority score, actions.

### Slide 7: Functional Dependencies (FD) Analysis
- **Header:** Mathematical Functional Dependencies
- **Bullet Points:**
  - Determinants & Dependents: Formal notation $X \rightarrow Y$.
  - Spatial FD: $\text{location\_id} \rightarrow \text{coordinates}, \text{elevation}, \text{population\_density}$.
  - Temporal FD: $\text{observation\_date} \rightarrow \text{year}, \text{month}, \text{day}, \text{season}$.
  - Full FD: $\{\text{location\_id}, \text{observation\_datetime}\} \rightarrow \text{air\_temperature\_c}, \text{LST}, \text{UHI}$.

### Slide 8: Candidate Keys & Attribute Closure
- **Header:** Formal Key Proofs ($X^+$)
- **Bullet Points:**
  - Algorithm: Iterative attribute closure expansion.
  - $\{\text{record\_id}\}^+$ = All 57 attributes $\implies$ Minimal Superkey (Primary Key).
  - $\{\text{location\_id}, \text{observation\_datetime}\}^+$ = All 57 attributes $\implies$ Minimal Composite Candidate Key.
  - Neither proper subset is a superkey $\implies$ Proved Natural Candidate Key.

### Slide 9: Step-by-Step Normalization (UNF to BCNF)
- **Header:** Normalization Progression
- **Bullet Points:**
  - UNF: 57-column flat CSV with update/delete/insert anomalies.
  - 1NF: Atomic values verified, no repeating groups.
  - 2NF: Eliminated partial dependencies ($\text{location\_id} \rightarrow \text{lat}, \text{lon}$).
  - 3NF: Eliminated transitive baselines ($\text{record\_id} \rightarrow \text{location\_id} \rightarrow \text{impervious\_surface}$).
  - BCNF: All determinants are superkeys.

### Slide 10: MySQL Relational Schema & Constraints
- **Header:** Production DDL Implementation
- **Bullet Points:**
  - Engine: MySQL 8.0+ / 9.x (InnoDB, `utf8mb4`).
  - Constraints: `PRIMARY KEY`, `FOREIGN KEY ON DELETE CASCADE`, `NOT NULL`, `UNIQUE`.
  - Domain CHECK Constraints: Solapur coordinates, percentage ranges (0-100), temperature hierarchy.
  - Indexes: B-tree indexes on `(location_id, datetime)`, `zone_type`, `observation_date`.

### Slide 11: Complete Dataset Ingestion & Verification
- **Header:** 150,000-Row Bulk Ingestion Pipeline
- **Bullet Points:**
  - Native MySQL: `LOAD DATA LOCAL INFILE` in `data.sql`.
  - Automated Python Pipeline: `scripts/import_dataset.py` with 5,000-row batch inserts.
  - Comprehensive Verification: `verification.sql` executes 24 automated checks.
  - Results: Exactly 100 stations and 150,000 observations verified with 100% PASS rate.

### Slide 12: Demonstration SQL Queries & Insights
- **Header:** Analytical Relational Querying (28 Queries)
- **Bullet Points:**
  - Projections, Boolean Filters, Aggregations, GROUP BY & HAVING, Multi-Table JOINs.
  - Advanced SQL: Common Table Expressions (CTEs), `DENSE_RANK()`, Views.
  - Key Finding: Industrial zones average 40.8°C LST with 91.4% impervious cover.
  - Cooling Impact: High albedo and dense canopy reduce surface temperature by ~4.2°C.

### Slide 13: Technical Challenges & Design Decisions
- **Header:** Engineering Decisions & Solutions
- **Bullet Points:**
  - Conditional Nullability: Proved `cooling_infrastructure_type` is properly NULL only when present is FALSE.
  - Query Optimization: Composite indexing eliminated full table scans on 150,000-row joins.
  - Security & Portability: Handled Windows local infile restrictions via automated Python batch ingestion.

### Slide 14: Conclusion & Viva Takeaways
- **Header:** Summary & Project Outcomes
- **Bullet Points:**
  - Complete, fully working relational database deployed in MySQL.
  - Full academic documentation: Normalization, Functional Dependencies, Data Dictionary.
  - 56 Viva questions prepared covering database fundamentals to project specifics.
  - Ready for academic demonstration and evaluation.
  - Thank you! Questions & Discussion.
