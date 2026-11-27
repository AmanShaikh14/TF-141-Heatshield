# HeatShield: Database Requirements & Relational Architectural Design

**Course:** Database Management Systems (SC2110)  
**Academic Institution:** MIT Vishwaprayag University (MIT-VPU), Solapur  
**Assessment:** ISA Team Course Project (20 Marks)  
**Team:** TF-141  
**Team Members & Roles:**
- **Bhavin Shankur (SCFU425014)** — Backend Architecture & Database Engineering (Lead)
- **Aman Shaikh (SCFU425013)** — Exploratory Data Analysis & Visualization (EDADV)
- **Furqan Bagwan (SCFU425004)** — Frontend Application & Interactive Dashboard

---

## 1. Executive Summary & Project Description

**HeatShield** is an academic urban heat island (UHI) exposure analysis and climate cooling-intelligence system designed for the urban agglomeration of **Solapur, Maharashtra, India**. Rapid urban development, extensive impervious pavements, sparse tree canopies, and semi-arid climatological dynamics subject Solapur to intense seasonal thermal stress, with summer temperatures routinely exceeding 42°C to 45°C.

The primary objective of HeatShield is to ingest, organize, normalize, and analyze microclimate observations, remote sensing surface data, demographic exposure indices, and urban cooling interventions. Through a rigorous relational schema, HeatShield transitions raw, unnormalized environmental records into an actionable municipal decision-support database.

> [!NOTE]
> **Academic & Synthetic Simulation Disclosure:**  
> The underlying 150,000-record dataset utilized in this project represents **computationally simulated academic research data** calibrated to Solapur's geographic coordinates (17.6120°N to 17.7220°N, 75.8360°E to 75.9620°E) and climatological profiles over the 2021–2025 panel observation period. It is designed to demonstrate enterprise relational database management, 3NF/BCNF normalization, indexing, and complex analytical SQL querying. It must not be cited as official municipal meteorological records or government regulatory measurements.

---

## 2. Database Purpose & Problem Statement

### 2.1 The Problem of Flat, Unnormalized Data
The original simulation dataset was provided as a massive, flattened single-table CSV containing **150,000 rows across 57 attributes**. While suitable for rudimentary statistical plotting, maintaining environmental observations in a flat file exhibits severe database anomalies:
1. **Excessive Storage Redundancy:** Stable spatial attributes for the 100 monitoring locations (names, zones, coordinates, elevation, population densities, distances to water and parks) are redundantly duplicated **1,500 times each** across the 150,000 observation timestamps.
2. **Update Anomalies:** Updating a station's population density or newly deployed cooling infrastructure requires updating 1,500 separate rows. A partial update leaves the database in an inconsistent state.
3. **Insertion Anomalies:** A newly planned sensor station cannot be recorded into the database until its very first weather reading is taken, because the observation timestamp and measurement values form part of the record identifier.
4. **Deletion Anomalies:** Deleting historical weather records for a specific date range risks completely erasing the existence, baseline land cover, and geographic coordinates of the station if all its historical rows are purged.

### 2.2 Relational Database Objectives
The HeatShield Relational Database was engineered to achieve the following:
- **Eliminate Structural Redundancy:** Isolate immutable geospatial station metadata into a dedicated dimension table, reducing redundancy by 99.93% for spatial attributes.
- **Enforce Referential Integrity:** Utilize declarative Foreign Key constraints with cascading integrity to maintain strict parent-child relationships between stations, baselines, and time-series facts.
- **Support Multi-Dimensional Analytics:** Separate high-frequency meteorological readings from satellite remote sensing data and urban planning interventions, enabling lean, index-optimized scans.
- **Ensure ACID Guarantees:** Implement transaction isolation and consistency via MySQL's InnoDB storage engine to guarantee zero data corruption during bulk ingestion.

---

## 3. Database User Personas & System Roles

The HeatShield database is architectured to serve four distinct user personas, cleanly separating implemented database privileges from conceptual stakeholders:

| User Persona | Implemented Database Capabilities | Academic & Municipal Function |
|---|---|---|
| **Database Architect / Backend Lead** *(Implemented)* | `ALL PRIVILEGES` on `heatshield_db`: DDL creation, indexing, ETL pipeline deployment, user access management, query optimization. | Manages relational schema migrations, performance tuning, and database integrity. |
| **Environmental Data Analyst** *(Implemented)* | `SELECT` on all tables; temporary table creation for analytical slicing and aggregation. | Queries multi-table seasonal trends, spatial heat anomalies, and correlation matrices. |
| **Municipal Urban Planner** *(Conceptual)* | Consumes curated database views (`v_heat_health_dashboard`) via frontend API endpoints. | Identifies priority wards requiring reflective pavements, green roofs, or misting shelters. |
| **Public Citizen / Dashboard Viewer** *(Conceptual)* | Read-only access to summarized public risk categories via frontend dashboard. | Monitors localized heat risk advisories and nearest cooling infrastructure assets. |

---

## 4. System Requirements

### 4.1 Functional Requirements (FR)
- **FR-01: Multi-Entity Normalization:** The system must decompose the 57-column flat dataset into at least 6 distinct 3NF/BCNF relations without information loss.
- **FR-02: Spatial Dimension Management:** Must uniquely identify and persist 100 monitoring stations across 9 distinct urban morphological zones in Solapur.
- **FR-03: Temporal Fact Storage:** Must store 150,000 meteorological, surface, risk, and intervention observations across a 5-year chronological panel (2021–2025).
- **FR-04: Domain & Physical Validation:** The schema must enforce domain boundaries via `CHECK` constraints (e.g., coordinates within Solapur bounding box, humidity between 0–100%, Albedo between 0.0–1.0).
- **FR-05: High-Speed Relational Queries:** The database must support fast analytical JOINs and multi-level groupings across stations, zones, seasons, and risk tiers.

### 4.2 Non-Functional Requirements (NFR)
- **NFR-01: ACID Compliance:** All write operations must execute within transactional boundaries using MySQL's InnoDB engine.
- **NFR-02: Query Latency:** Indexed analytical queries across 150,000 records must execute in sub-second times (< 500 ms).
- **NFR-03: Storage Optimization:** Decomposing redundant varchar fields into normalized dimension tables must significantly reduce memory and disk footprint compared to a single denormalized table.
- **NFR-04: Portability & Standard Compliance:** The SQL scripts must comply with ANSI SQL standards and execute natively on standard MySQL 8.0+ and 9.x installations.

---

## 5. Architectural Design Decisions & Relational Model

The final architecture decomposes the master simulation into **6 normalized tables** organized into a **Snowflake / Star-Hybrid Relational Topology**:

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

### 5.1 Justification for Entity Decomposition

#### Entity 1: `locations` (Geospatial Dimension — 100 Rows)
- **Why Separated:** Isolates immutable spatial and demographic properties (coordinates, elevation, population density, ward distances) from volatile temporal readings.
- **Primary Key:** `location_id` (e.g., `SOL-LOC-001`).
- **Cardinality:** `1 : N` with observation tables; `1 : 1` with `land_cover`.

#### Entity 2: `land_cover` (Morphological Baseline Dimension — 100 Rows)
- **Why Separated:** Physical land-use baselines (impervious surface %, building density, tree canopy cover, surface albedo) represent stationary site characteristics derived from remote sensing averages. Isolating them prevents repeated computation during climate queries.
- **Primary Key:** `location_id` (also serving as Foreign Key referencing `locations.location_id`).
- **Participation:** Total participation (every station possesses exactly one land cover baseline).

#### Entity 3: `weather_observations` (Atmospheric Fact Table — 150,000 Rows)
- **Why Separated:** Captures pure in-situ atmospheric dynamics (air temperature, humidity, wind, solar radiation, barometric pressure). Serves as the primary parent fact entity for the panel observation series.
- **Primary Key:** `record_id` (Surrogate Primary Key, e.g., `HS-2021-0000001`).
- **Candidate Key:** `(location_id, observation_datetime)` — Composite natural candidate key.

#### Entity 4: `surface_observations` (Remote Sensing Fact Table — 150,000 Rows)
- **Why Separated:** Satellite radiative skin temperatures (LST) and optical indices (NDVI, NDBI, NDWI) derive from orbital multispectral sensors, which operate on different physical principles than atmospheric air thermometer sensors.
- **Primary Key:** `record_id` (Foreign Key referencing `weather_observations.record_id`).
- **Relationship:** Strict `1 : 1` vertical table partitioning with `weather_observations`.

#### Entity 5: `heat_assessments` (Thermal Stress & Risk Fact Table — 150,000 Rows)
- **Why Separated:** Stores synthesized public health exposure indices, UHI anomalies, and categorical risk tiers (`Low`, `Moderate`, `High`, `Very High`). Separating risk evaluations from raw sensor inputs allows future recalibration of public health thresholds without altering physical measurement tables.
- **Primary Key:** `record_id` (Foreign Key referencing `weather_observations.record_id`).

#### Entity 6: `interventions` (Urban Cooling Decision Fact Table — 150,000 Rows)
- **Why Separated:** Captures actionable municipal planning decisions: Shade Gap Index, Green Cover Deficit, Multi-Criteria Decision Making (MCDM) Cooling Priority Score, and specific intervention types (e.g., Cool Roofs, Urban Forestation).
- **Primary Key:** `record_id` (Foreign Key referencing `weather_observations.record_id`).

---

## 6. Referential Integrity & Cascading Rules

All child foreign keys are configured with:
```sql
ON DELETE CASCADE
ON UPDATE CASCADE
```
- **Cascade Deletion Justification:** In an academic observational warehouse, if a sensor station is decommissioned and purged from `locations`, all associated historical telemetry and assessments must be purged to maintain referential hygiene and eliminate orphaned records.
- **Cascade Update Justification:** If a station ID is restructured according to revised municipal numbering standards, all foreign references across the fact tables update automatically.
