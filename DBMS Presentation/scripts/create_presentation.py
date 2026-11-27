import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def build_presentation(out_path, er_img_path, schema_img_path):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Color Palette
    c_navy = RGBColor(15, 23, 42)
    c_blue = RGBColor(30, 58, 138)
    c_light_bg = RGBColor(248, 250, 252)
    c_card_bg = RGBColor(255, 255, 255)
    c_border = RGBColor(226, 232, 240)
    c_text_dark = RGBColor(30, 41, 59)
    c_text_muted = RGBColor(100, 116, 139)
    c_amber = RGBColor(217, 119, 6)
    c_emerald = RGBColor(5, 150, 105)

    def set_slide_background(slide, color=c_light_bg):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = color
        bg.line.fill.background()
        return bg

    def add_header(slide, title_text, category_text="SC2110 - DATABASE MANAGEMENT SYSTEMS"):
        # Header banner
        hdr = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(1.1))
        tf = hdr.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p1 = tf.paragraphs[0]
        p1.text = category_text.upper()
        p1.font.size = Pt(10)
        p1.font.bold = True
        p1.font.color.rgb = c_amber

        p2 = tf.add_paragraph()
        p2.text = title_text
        p2.font.size = Pt(22)
        p2.font.bold = True
        p2.font.color.rgb = c_navy
        p2.space_before = Pt(3)

    def add_card(slide, x, y, w, h, bg_color=c_card_bg, border_color=c_border):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1)
        return card

    # =========================================================================
    # SLIDE 1: Title Slide (Dark Navy Theme)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1, c_navy)

    # Accent decorative bar
    bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.0), Inches(1.2), Inches(0.15), Inches(5.0))
    bar.fill.solid()
    bar.fill.fore_color.rgb = c_amber
    bar.line.fill.background()

    # Title box
    tb = s1.shapes.add_textbox(Inches(1.4), Inches(1.2), Inches(10.8), Inches(5.0))
    tf = tb.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = "MIT VISHWAPRAYAG UNIVERSITY, SOLAPUR"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = c_amber

    p = tf.add_paragraph()
    p.text = "HEATSHIELD: RELATIONAL DATABASE SYSTEM"
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.space_before = Pt(10)

    p = tf.add_paragraph()
    p.text = "Urban Heat Island (UHI) Analysis & Municipal Cooling Intelligence (Solapur Agglomeration)"
    p.font.size = Pt(16)
    p.font.color.rgb = RGBColor(203, 213, 225)
    p.space_before = Pt(6)

    p = tf.add_paragraph()
    p.text = "Course: Database Management Systems (SC2110) | Assessment: ISA Team Project (20 Marks)\n"
    p.font.size = Pt(13)
    p.font.color.rgb = RGBColor(148, 163, 184)
    p.space_before = Pt(18)

    p = tf.add_paragraph()
    p.text = "Team TF-141  •  Members & Roles:\n" \
             "• Bhavin Shankur (SCFU425014) — Backend Architecture & Database Engineering (Lead)\n" \
             "• Aman Shaikh (SCFU425013) — Exploratory Data Analysis & Visualization (EDADV)\n" \
             "• Furqan Bagwan (SCFU425004) — Frontend Application & Interactive Dashboard"
    p.font.size = Pt(12)
    p.font.color.rgb = RGBColor(241, 245, 249)
    p.space_before = Pt(12)

    # =========================================================================
    # SLIDE 2: Project Motivation & Problem Statement
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2)
    add_header(s2, "Project Motivation & Real-World Problem Statement")

    # Card 1: The Urban Heat Crisis in Solapur
    add_card(s2, 0.8, 1.8, 5.6, 5.0)
    tb = s2.shapes.add_textbox(Inches(1.1), Inches(2.0), Inches(5.0), Inches(4.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "1. Environmental & Urban Crisis"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = c_navy

    bullets = [
        "Solapur is a semi-arid urban center in Southern Maharashtra experiencing extreme summer thermal stress routinely exceeding 42°C to 45°C.",
        "High impervious surface fractions (asphalt, concrete) and low vegetative canopy trap solar irradiance, generating acute Urban Heat Islands (UHI).",
        "Vulnerable demographics (children, outdoor informal workers, elderly) face severe thermal health hazards without targeted intervention.",
        "Municipal authorities require quantitative, spatial evidence to allocate cooling infrastructure (cool roofs, urban greening, misting shelters)."
    ]
    for b in bullets:
        p = tf.add_paragraph()
        p.text = "• " + b
        p.font.size = Pt(12)
        p.font.color.rgb = c_text_dark
        p.space_before = Pt(8)

    # Card 2: The Core Database Problem
    add_card(s2, 6.8, 1.8, 5.7, 5.0)
    tb = s2.shapes.add_textbox(Inches(7.1), Inches(2.0), Inches(5.1), Inches(4.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "2. The Database Challenge"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = c_blue

    bullets = [
        "Flat File Chaos: Raw monitoring data was provided in a monolithic 57-column CSV containing 150,000 records.",
        "Massive Redundancy: Coordinates, elevation, and population data for 100 stations were repeated 1,500 times each (99.93% duplication).",
        "Operational Anomalies: Any census update required modifying 1,500 rows. Deleting past weather wiped out station coordinates completely.",
        "Solution: Architect an enterprise 3NF/BCNF relational database in MySQL ensuring ACID guarantees and sub-second analytical querying."
    ]
    for b in bullets:
        p = tf.add_paragraph()
        p.text = "• " + b
        p.font.size = Pt(12)
        p.font.color.rgb = c_text_dark
        p.space_before = Pt(8)

    # =========================================================================
    # SLIDE 3: Master Dataset Overview & Academic Disclosure
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3)
    add_header(s3, "Master Dataset Architecture & Academic Simulation Disclosure")

    # Stat Cards Row
    stats = [
        ("150,000", "Total Panel Records", c_blue),
        ("57", "Original Attributes", c_amber),
        ("100", "Microclimate Stations", c_emerald),
        ("1,500", "Observation Timestamps", c_navy)
    ]
    for i, (val, lbl, col) in enumerate(stats):
        x = 0.8 + i * 2.95
        add_card(s3, x, 1.7, 2.8, 1.4)
        tb = s3.shapes.add_textbox(Inches(x), Inches(1.8), Inches(2.8), Inches(1.2))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = val
        p.font.size = Pt(28)
        p.font.bold = True
        p.font.color.rgb = col
        p.alignment = PP_ALIGN.CENTER
        p = tf.add_paragraph()
        p.text = lbl
        p.font.size = Pt(10)
        p.font.color.rgb = c_text_muted
        p.alignment = PP_ALIGN.CENTER

    # Detailed Scope Card
    add_card(s3, 0.8, 3.4, 11.7, 3.5)
    tb = s3.shapes.add_textbox(Inches(1.1), Inches(3.6), Inches(11.1), Inches(3.1))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Dataset Specification & Spatial Bounding Box"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = c_navy

    bullets = [
        "Dataset File: 'Heat Shield Master Dataset.csv' (File Size: 66,009,030 bytes ~ 66 MB).",
        "Temporal Span: 5-year longitudinal panel dataset covering 2021 through 2025 across all 4 Maharashtra seasons.",
        "Geographic Coverage: Solapur municipal agglomeration bounded by Latitudes 17.6120°N - 17.7220°N and Longitudes 75.8360°E - 75.9620°E.",
        "Domain Diversity: Merges 4 distinct data domains: in-situ weather sensors, satellite infrared remote sensing (LST/NDVI), demographic vulnerability indices, and urban planning interventions.",
        "Academic Disclosure: Synthetic simulation data calibrated computationally to Solapur's climate baseline. Explicitly disclosed as synthetic to prevent misrepresentation as government regulatory observations."
    ]
    for b in bullets:
        p = tf.add_paragraph()
        p.text = "• " + b
        p.font.size = Pt(11)
        p.font.color.rgb = c_text_dark
        p.space_before = Pt(4)

    # =========================================================================
    # SLIDE 4: Database Requirements & Relational Objectives
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4)
    add_header(s4, "Database Requirements & System Architecture")

    # 3 Column Cards
    req_cols = [
        ("Functional Requirements", c_blue, [
            "Decompose 57 flat columns into at least 6 normalized relations without data loss.",
            "Persist 100 stationary monitoring locations across 9 urban zones.",
            "Track 150,000 meteorological and satellite panel time-series records.",
            "Enforce domain constraints on coordinates, temperatures, and percentages.",
            "Support multi-table analytical joins and spatial grouping queries."
        ]),
        ("Non-Functional Requirements", c_emerald, [
            "ACID Guarantees: Full transaction support via MySQL InnoDB engine.",
            "Query Latency: Sub-second execution (< 500ms) on multi-table joins across 150K records.",
            "Storage Efficiency: Reduce repeated string storage through dimensional decomposition.",
            "Referential Hygiene: Cascading updates and deletes on foreign key relationships.",
            "Standards Compliance: Strict ANSI SQL & MySQL 8.0+/9.x compatibility."
        ]),
        ("User Personas & Roles", c_amber, [
            "Database Architect (Implemented): Schema DDL, migrations, indexes, integrity checks.",
            "Data Analyst (Implemented): Executes SQL queries, spatial heat aggregations, correlations.",
            "Urban Planner (Conceptual): Consumes dashboard views to prioritize cool roofs and trees.",
            "Public Citizen (Conceptual): Queries local heat risk categories and nearby cooling shelters."
        ])
    ]
    for i, (title, col, items) in enumerate(req_cols):
        x = 0.8 + i * 3.95
        add_card(s4, x, 1.8, 3.8, 5.0)
        tb = s4.shapes.add_textbox(Inches(x + 0.2), Inches(2.0), Inches(3.4), Inches(4.5))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = col
        for it in items:
            p = tf.add_paragraph()
            p.text = "• " + it
            p.font.size = Pt(10.5)
            p.font.color.rgb = c_text_dark
            p.space_before = Pt(6)

    # =========================================================================
    # SLIDE 5: Entity-Relationship (ER) Diagram
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5)
    add_header(s5, "Conceptual Entity-Relationship (ER) Diagram")

    if os.path.exists(er_img_path):
        s5.shapes.add_picture(er_img_path, Inches(0.8), Inches(1.8), width=Inches(11.7))

    # =========================================================================
    # SLIDE 6: Normalized Entities & Relational Attributes
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6)
    add_header(s6, "Relational Schema: 6 Core Normalized Tables")

    # Grid of 6 tables
    tbl_data = [
        ("locations (100 Rows)", "Station Dimension", "PK: location_id (VARCHAR)\nAttrs: location_name (UK), zone_type, city, state, country, lat, lon, elevation_m, pop_density, distances to green/water, cooling_infra, vulnerable_idx", c_blue),
        ("land_cover (100 Rows)", "Morphological Baseline", "PK, FK: location_id\nAttrs: zone_type, base_vegetation_cover_pct, base_impervious_surface_pct, base_building_density, road_density, base_tree_canopy_pct, surface_albedo", c_emerald),
        ("weather_observations (150K)", "Meteorological Fact", "PK: record_id | FK: location_id\nUK: (location_id, observation_datetime)\nAttrs: date, year, month, day, season, air_temp_c, max/min temp, humidity, wind, solar_rad, precip, pressure", c_amber),
        ("surface_observations (150K)", "Remote Sensing Fact", "PK, FK: record_id | FK: location_id\nAttrs: datetime, land_surface_temp_c (LST), thermal anomaly, ndvi, ndbi, ndwi, dynamic veg %, impervious %, canopy %, shade_avail %, albedo", c_navy),
        ("heat_assessments (150K)", "Thermal Risk Fact", "PK, FK: record_id | FK: location_id\nAttrs: datetime, urban_heat_island_intensity_c, pedestrian_activity_idx, traffic_idx, built_up_idx, heat_exposure_idx, vulnerable_idx, heat_risk_category", c_navy),
        ("interventions (150K)", "Cooling Decision Fact", "PK, FK: record_id | FK: location_id\nAttrs: datetime, shade_gap_index, green_cover_deficit_pct, cooling_priority_score (CPS), recommended_intervention, estimated_cooling_potential_c", c_blue)
    ]
    for i, (name, role, desc, col) in enumerate(tbl_data):
        row = i // 3
        c = i % 3
        x = 0.8 + c * 3.95
        y = 1.8 + row * 2.6
        add_card(s6, x, y, 3.8, 2.4)
        tb = s6.shapes.add_textbox(Inches(x + 0.15), Inches(y + 0.15), Inches(3.5), Inches(2.1))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = name
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = col
        p = tf.add_paragraph()
        p.text = "Role: " + role
        p.font.size = Pt(9.5)
        p.font.bold = True
        p.font.color.rgb = c_text_muted
        p = tf.add_paragraph()
        p.text = desc
        p.font.size = Pt(9)
        p.font.color.rgb = c_text_dark
        p.space_before = Pt(4)

    # =========================================================================
    # SLIDE 7: Functional Dependencies (FD) Analysis
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7)
    add_header(s7, "Functional Dependencies (FD) Mathematical Audit")

    add_card(s7, 0.8, 1.8, 5.7, 5.0)
    tb = s7.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.3), Inches(4.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "1. Proven Real-World Dependencies"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = c_navy

    bullets = [
        "FD 1 (Spatial Dimension Determinant):\nlocation_id -> {location_name, zone_type, city, state, lat, lon, elevation_m, pop_density, distances, cooling_infra, vulnerable_index}\n(Verified: All 14 attributes have max distinct = 1 per station).",
        "FD 2 (Calendar Component Determinant):\nobservation_date -> {year, month, day, season}\n(Verified: A calendar date uniquely maps to calendar year, month, and season).",
        "FD 3 (Meteorological Season Determinant):\nmonth -> season\n(Verified: Months 3-5 -> Summer, 6-9 -> Monsoon, 10-11 -> Post-Monsoon, 12-2 -> Winter).",
        "FD 4 (Morphological Baseline Determinant):\nlocation_id -> {base_impervious_surface, surface_albedo, road_density}"
    ]
    for b in bullets:
        p = tf.add_paragraph()
        p.text = b
        p.font.size = Pt(10)
        p.font.color.rgb = c_text_dark
        p.space_before = Pt(6)

    add_card(s7, 6.8, 1.8, 5.7, 5.0)
    tb = s7.shapes.add_textbox(Inches(7.0), Inches(2.0), Inches(5.3), Inches(4.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "2. Dependency Classification & Normalization"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = c_blue

    bullets = [
        "Full Functional Dependencies:\n{location_id, observation_datetime} -> {air_temp, LST, UHI, cooling_priority_score}\n(Temperature varies simultaneously across both space and time; neither component alone determines it).",
        "Partial Dependencies (2NF Violation in UNF):\nlocation_id -> {latitude, longitude, elevation_m}\n(Spatial attributes depended on only part of the composite key {location_id, datetime}).",
        "Transitive Dependencies (3NF Violation in UNF):\nrecord_id -> location_id -> {base_impervious_surface, albedo}\n(Non-key location determines non-key surface baseline).",
        "Impact: Justifies decomposing UNF into dimension and fact relations!"
    ]
    for b in bullets:
        p = tf.add_paragraph()
        p.text = b
        p.font.size = Pt(10)
        p.font.color.rgb = c_text_dark
        p.space_before = Pt(6)

    # =========================================================================
    # SLIDE 8: Candidate Keys & Attribute Closure Analysis
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8)
    add_header(s8, "Candidate Keys & Formal Attribute Closure Proofs")

    add_card(s8, 0.8, 1.8, 5.7, 5.0)
    tb = s8.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.3), Inches(4.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "1. Surrogate Key: {record_id}+"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = c_navy

    bullets = [
        "Starting Set: X = {record_id}",
        "Step 1: Apply record_id -> {location_id, observation_datetime, air_temperature_c, ...}\nClosure(1) = {record_id, location_id, datetime, all 40 observation metrics}",
        "Step 2: Since location_id is in closure, apply location_id -> {name, zone, lat, lon, pop_density, ...}\nClosure(2) = Closure(1) ∪ {14 station attributes}",
        "Step 3: Since datetime is in closure, apply datetime -> {date, year, month, day, season}\nClosure(3) = All 57 Attributes of R.",
        "Conclusion: {record_id}+ contains all attributes. Because record_id is a single attribute, it has no non-empty proper subsets.\n-> PROVEN MINIMAL SUPERKEY & CHOSEN PRIMARY KEY."
    ]
    for b in bullets:
        p = tf.add_paragraph()
        p.text = b
        p.font.size = Pt(10)
        p.font.color.rgb = c_text_dark
        p.space_before = Pt(5)

    add_card(s8, 6.8, 1.8, 5.7, 5.0)
    tb = s8.shapes.add_textbox(Inches(7.0), Inches(2.0), Inches(5.3), Inches(4.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "2. Natural Key: {location_id, observation_datetime}+"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = c_emerald

    bullets = [
        "Starting Set: X = {location_id, observation_datetime}",
        "Step 1: location_id yields all 14 station attributes and baseline land cover.",
        "Step 2: observation_datetime yields date, year, month, day, season.",
        "Step 3: {location_id, datetime} uniquely determines the 40 physical observation values.",
        "-> {location_id, observation_datetime}+ = All 57 Attributes of R.",
        "Minimality Test:\n• {location_id}+ missing all observation metrics and timestamps.\n• {observation_datetime}+ missing all spatial coordinates and station data.\n-> Neither subset is a superkey.\n-> PROVEN MINIMAL NATURAL CANDIDATE KEY (Enforced as UNIQUE in MySQL)."
    ]
    for b in bullets:
        p = tf.add_paragraph()
        p.text = b
        p.font.size = Pt(10)
        p.font.color.rgb = c_text_dark
        p.space_before = Pt(5)

    # =========================================================================
    # SLIDE 9: Step-by-Step Normalization (UNF to BCNF)
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_background(s9)
    add_header(s9, "Step-by-Step Normalization Progression (UNF to BCNF)")

    # 4 Cards for stages
    stages = [
        ("UNF to 1NF", "Atomic Values & Uniqueness", "• Issue: Monolithic 57-column table with 150K rows.\n• Check: Every cell is atomic scalar; no repeating groups.\n• Row Identity: Distinct record_id & composite key.\n• Action: Verified 1NF compliance (No changes needed).", c_blue),
        ("1NF to 2NF", "Removing Partial Dependencies", "• Issue: {location_id, datetime} -> spatial attributes depended only on location_id (Partial Dependency).\n• Action: Decomposed into LOCATIONS_2NF (100 rows) and OBSERVATIONS_2NF (150K rows).\n• Benefit: Eliminates 99.93% spatial redundancy.", c_amber),
        ("2NF to 3NF", "Removing Transitive Dependencies", "• Issue: record_id -> location_id -> {base_impervious, albedo} (Transitive dependency on non-key).\n• Action: Decomposed into 6 specialized tables: locations, land_cover, weather, surface, risk, interventions.\n• Benefit: Eliminates update anomalies & wide rows.", c_emerald),
        ("3NF to BCNF", "Superkey Determinant Audit", "• Rule: For every X -> Y, X must be a superkey.\n• Audit: Checked all FDs in each of the 6 decomposed relations.\n• Proof: Determinants are strictly Primary Keys or Unique Keys.\n• Result: Full BCNF Compliance Achieved!", c_navy)
    ]
    for i, (title, subtitle, desc, col) in enumerate(stages):
        x = 0.8 + i * 2.95
        add_card(s9, x, 1.8, 2.8, 5.0)
        tb = s9.shapes.add_textbox(Inches(x + 0.15), Inches(2.0), Inches(2.5), Inches(4.5))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = col
        p = tf.add_paragraph()
        p.text = subtitle
        p.font.size = Pt(9.5)
        p.font.bold = True
        p.font.color.rgb = c_text_muted
        p = tf.add_paragraph()
        p.text = desc
        p.font.size = Pt(9.5)
        p.font.color.rgb = c_text_dark
        p.space_before = Pt(8)

    # =========================================================================
    # SLIDE 10: MySQL Relational Schema & Declarative Constraints
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10)
    add_header(s10, "Physical Relational Schema & Declarative MySQL Constraints")

    add_card(s10, 0.8, 1.8, 5.7, 5.0)
    tb = s10.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.3), Inches(4.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "1. Enterprise Integrity Constraints"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = c_navy

    bullets = [
        "PRIMARY KEY: Enforced on all 6 tables (location_id, record_id).",
        "FOREIGN KEY with CASCADE: Enforces referential integrity across parent-child links with ON DELETE CASCADE ON UPDATE CASCADE.",
        "UNIQUE Constraints: uq_locations_name on location_name and uq_weather_station_time on (location_id, observation_datetime).",
        "NOT NULL: Enforced on all primary keys, coordinates, timestamps, and physical measurements.",
        "DEFAULT Values: 'Solapur' for city, 'Maharashtra' for state, 'India' for country, FALSE for cooling infrastructure present."
    ]
    for b in bullets:
        p = tf.add_paragraph()
        p.text = "• " + b
        p.font.size = Pt(10.5)
        p.font.color.rgb = c_text_dark
        p.space_before = Pt(6)

    add_card(s10, 6.8, 1.8, 5.7, 5.0)
    tb = s10.shapes.add_textbox(Inches(7.0), Inches(2.0), Inches(5.3), Inches(4.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "2. Physical Domain CHECK Constraints"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = c_blue

    bullets = [
        "Geographic Bounds: CHECK (latitude BETWEEN 17.50 AND 17.85) AND (longitude BETWEEN 75.75 AND 76.10).",
        "Meteorological Hierarchy: CHECK (min_air_temperature_c <= air_temperature_c AND air_temperature_c <= max_air_temperature_c).",
        "Percentage Bounds: CHECK (relative_humidity_pct BETWEEN 0 AND 100), (vegetation_cover_pct BETWEEN 0 AND 100).",
        "Remote Sensing Bounds: CHECK (ndvi BETWEEN -1.0 AND 1.0), (surface_albedo BETWEEN 0.0 AND 1.0).",
        "Permitted Categories: CHECK (heat_risk_category IN ('Low', 'Moderate', 'High', 'Very High'))."
    ]
    for b in bullets:
        p = tf.add_paragraph()
        p.text = "• " + b
        p.font.size = Pt(10.5)
        p.font.color.rgb = c_text_dark
        p.space_before = Pt(6)

    # =========================================================================
    # SLIDE 11: Dataset Ingestion & Automated Verification
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    set_slide_background(s11)
    add_header(s11, "Complete Dataset Ingestion Pipeline & Post-Import Audit")

    add_card(s11, 0.8, 1.8, 5.7, 5.0)
    tb = s11.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.3), Inches(4.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "1. Scalable Ingestion Architecture"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = c_navy

    bullets = [
        "No Sample Compromises: Full ingestion of all 150,000 observations across all 6 tables.",
        "Method A (Native MySQL): High-speed LOAD DATA LOCAL INFILE streaming directly from CSVs.",
        "Method B (Automated Python): import_dataset.py using parameterized chunked batch inserts (5,000 rows/batch) with PyMySQL.",
        "Performance: Full database deployment, table creation, and 150,000 record population completes in ~20 seconds.",
        "Dependency-Ordered Ingestion: locations -> land_cover -> weather -> surface -> assessments -> interventions."
    ]
    for b in bullets:
        p = tf.add_paragraph()
        p.text = "• " + b
        p.font.size = Pt(10.5)
        p.font.color.rgb = c_text_dark
        p.space_before = Pt(6)

    add_card(s11, 6.8, 1.8, 5.7, 5.0)
    tb = s11.shapes.add_textbox(Inches(7.0), Inches(2.0), Inches(5.3), Inches(4.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "2. Verification Audit Results (24 Checks)"
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = c_emerald

    bullets = [
        "Table Row Counts: locations (100), land_cover (100), weather (150K), surface (150K), risk (150K), interventions (150K) -> ALL PASS.",
        "Primary Key Uniqueness: Exactly 0 duplicate PKs across all 6 tables -> PASS.",
        "Composite Key Uniqueness: Exactly 150,000 unique (location_id, datetime) pairs -> PASS.",
        "Referential Integrity: Exactly 0 orphaned foreign keys across all child tables -> PASS.",
        "Domain Checks: Coordinates, humidity, temperature hierarchy, NDVI, and risk tiers -> ALL PASS.",
        "Audit Status: 100% VERIFICATION PASS."
    ]
    for b in bullets:
        p = tf.add_paragraph()
        p.text = "• " + b
        p.font.size = Pt(10.5)
        p.font.color.rgb = c_text_dark
        p.space_before = Pt(6)

    # =========================================================================
    # SLIDE 12: Demonstration SQL Queries & Insights
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    set_slide_background(s12)
    add_header(s12, "Demonstration SQL Queries & Analytical Discoveries")

    # 4 Cards for query highlights
    q_highlights = [
        ("Query 9: Climate Baseline", "Aggregate Functions (COUNT, MIN, MAX, AVG)", "SELECT COUNT(*), MIN(air_temp_c), MAX(air_temp_c), ROUND(AVG(air_temp_c), 2)\nFROM weather_observations;\n\n-> Solapur 5-Year Mean Air Temp: 34.28°C\n-> Recorded Range: 19.35°C to 46.81°C", c_blue),
        ("Query 13: Zone Thermal Profiling", "Multi-Table JOIN & GROUP BY", "SELECT l.zone_type, ROUND(AVG(s.LST), 2), ROUND(AVG(s.veg_pct), 1)\nFROM surface_observations s JOIN locations l\nGROUP BY l.zone_type;\n\n-> Industrial: 40.8°C LST | 4.3% Veg Cover\n-> Parks: 31.2°C LST | 77.8% Veg Cover", c_amber),
        ("Query 19: Decision Support", "4-Table Relational JOIN", "SELECT l.name, w.air_temp, s.LST, h.UHI, i.recommended_intervention\nFROM interventions i JOIN locations l JOIN weather w JOIN surface s JOIN heat_assessments h\nWHERE i.cooling_priority_score >= 85;\n\n-> Prioritizes Cool Roofs & Misting.", c_emerald),
        ("Query 23: Zone Summer Ranking", "Common Table Expressions & DENSE_RANK()", "WITH ZoneSummer AS (...) SELECT zone_type, location_name, mean_temp, DENSE_RANK() OVER (PARTITION BY zone_type ORDER BY mean_temp DESC) AS rank\nFROM ZoneSummer;\n\n-> Identifies top 2 hottest wards per zone.", c_navy)
    ]
    for i, (title, sub, code_txt, col) in enumerate(q_highlights):
        x = 0.8 + (i % 2) * 5.95
        y = 1.8 + (i // 2) * 2.6
        add_card(s12, x, y, 5.8, 2.4)
        tb = s12.shapes.add_textbox(Inches(x + 0.15), Inches(y + 0.15), Inches(5.5), Inches(2.1))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = col
        p = tf.add_paragraph()
        p.text = sub
        p.font.size = Pt(9.5)
        p.font.bold = True
        p.font.color.rgb = c_text_muted
        p = tf.add_paragraph()
        p.text = code_txt
        p.font.size = Pt(9)
        p.font.color.rgb = c_text_dark
        p.space_before = Pt(4)

    # =========================================================================
    # SLIDE 13: Technical Challenges & Design Decisions
    # =========================================================================
    s13 = prs.slides.add_slide(blank_layout)
    set_slide_background(s13)
    add_header(s13, "Engineering Challenges & Design Trade-Offs")

    challenges = [
        ("Challenge 1: Conditional Infrastructure Nullability", [
            "Problem: cooling_infrastructure_type had 84,000 null values in the master dataset.",
            "Investigation: Proved that all 84,000 nulls occurred strictly when cooling_infrastructure_present was FALSE.",
            "Relational Decision: Modeled cooling_infrastructure_type as NULL DEFAULT NULL in locations, maintaining semantic correctness without inventing placeholder labels."
        ]),
        ("Challenge 2: Query Latency on 150,000-Row Multi-Table Joins", [
            "Problem: 4-table joins across 150K records initially risked expensive full-table scans.",
            "Solution: Designed targeted composite B-tree indexes: (location_id, observation_datetime), observation_date, season, and cooling_priority_score.",
            "Result: Achieved sub-second response times on all 28 analytical queries."
        ]),
        ("Challenge 3: Windows Local Infile Security Restrictions", [
            "Problem: Standard MySQL Windows installations disable local_infile by default, blocking bulk script imports.",
            "Solution: Engineered scripts/import_dataset.py using PyMySQL parameterized batch inserts (5,000 rows/batch), eliminating server permission dependencies entirely."
        ])
    ]
    for i, (title, items) in enumerate(challenges):
        x = 0.8 + i * 3.95
        add_card(s13, x, 1.8, 3.8, 5.0)
        tb = s13.shapes.add_textbox(Inches(x + 0.2), Inches(2.0), Inches(3.4), Inches(4.5))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(13.5)
        p.font.bold = True
        p.font.color.rgb = c_navy
        for it in items:
            p = tf.add_paragraph()
            p.text = "• " + it
            p.font.size = Pt(10.5)
            p.font.color.rgb = c_text_dark
            p.space_before = Pt(8)

    # =========================================================================
    # SLIDE 14: Conclusion & Project Deliverables Summary
    # =========================================================================
    s14 = prs.slides.add_slide(blank_layout)
    set_slide_background(s14, c_navy)

    tb = s14.shapes.add_textbox(Inches(1.2), Inches(1.0), Inches(11.0), Inches(5.5))
    tf = tb.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = "PROJECT DELIVERABLES & ACADEMIC CONCLUSION"
    p.font.size = Pt(26)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)

    bullets = [
        "1. Complete Relational Schema (schema.sql): 6 BCNF tables with PK, FK, NOT NULL, UNIQUE, and CHECK constraints deployed in MySQL InnoDB.",
        "2. Complete Full Dataset Ingestion (data.sql & import_dataset.py): 150,000 observations populated with 100% integrity across all tables.",
        "3. Analytical Demonstration Suite (queries.sql): 28 verified queries covering joins, aggregations, CTEs, and window functions.",
        "4. Automated Audit (verification.sql): 24 automated checks verifying row counts, foreign keys, and zero illegal nulls (All PASS).",
        "5. Complete Documentation: Normalization proofs, functional dependencies, data dictionary, execution guide, and 56 viva defense questions.",
        "6. High-Resolution Visuals: Professional ER Diagrams and Relational Schemas rendered in Mermaid, PNG, and PDF formats."
    ]
    for b in bullets:
        p = tf.add_paragraph()
        p.text = "✔ " + b
        p.font.size = Pt(12)
        p.font.color.rgb = RGBColor(241, 245, 249)
        p.space_before = Pt(10)

    p = tf.add_paragraph()
    p.text = "\nThank you! Team TF-141 welcomes questions from the evaluators."
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = c_amber
    p.space_before = Pt(16)

    prs.save(out_path)
    print(f"Presentation saved successfully to: {out_path}")

if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    presentation_dir = os.path.abspath(os.path.join(script_dir, ".."))
    out_pptx = os.path.join(presentation_dir, "presentation", "DBMS_Project_Presentation.pptx")
    diag_dir = os.path.join(presentation_dir, "diagrams")
    er_img = os.path.join(diag_dir, "er_diagram.png")
    schema_img = os.path.join(diag_dir, "relational_schema.png")

    build_presentation(out_pptx, er_img, schema_img)
