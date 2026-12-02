#!/usr/bin/env python3
"""
HeatShield (TF-141) — Complete EDA PowerPoint Presentation Generator
Institution: MIT Vishwaprayag University (MIT-VPU), Solapur, Maharashtra, India
Track: Exploratory Data Analysis & Data Visualization (EDADV)

Requirements:
    pip install python-pptx

Usage (from repository root):
    python edadv/presentation/create_eda_presentation.py
"""

from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

ROOT = Path(__file__).resolve().parents[2]
FIGURES_DIR = ROOT / "edadv" / "figures"
OUT_PPTX = Path(__file__).resolve().parent / "HeatShield_EDA_Presentation.pptx"


def build_eda_presentation(out_path: Path = OUT_PPTX) -> Path:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # HeatShield Modern Palette
    c_bg = RGBColor(248, 250, 252)
    c_dark = RGBColor(16, 17, 20)
    c_card = RGBColor(255, 255, 255)
    c_border = RGBColor(226, 232, 240)
    c_text = RGBColor(29, 29, 31)
    c_muted = RGBColor(110, 110, 115)
    c_blue = RGBColor(0, 113, 227)
    c_emerald = RGBColor(5, 150, 105)
    c_orange = RGBColor(234, 88, 12)
    c_white = RGBColor(255, 255, 255)

    def add_bg(slide, color=c_bg):
        shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = color
        shape.line.fill.background()
        return shape

    def add_header(slide, eyebrow: str, title: str, slide_num: int):
        tb = slide.shapes.add_textbox(Inches(0.75), Inches(0.4), Inches(11.8), Inches(1.05))
        tf = tb.text_frame
        tf.word_wrap = True
        p0 = tf.paragraphs[0]
        p0.text = eyebrow.upper()
        p0.font.size = Pt(10.5)
        p0.font.bold = True
        p0.font.color.rgb = c_blue

        p1 = tf.add_paragraph()
        p1.text = title
        p1.font.size = Pt(26)
        p1.font.bold = True
        p1.font.color.rgb = c_text
        p1.space_before = Pt(4)

        footer = slide.shapes.add_textbox(Inches(0.75), Inches(7.05), Inches(11.8), Inches(0.3))
        ftf = footer.text_frame
        fp = ftf.paragraphs[0]
        fp.text = f"HeatShield (Team TF-141) · MIT-VPU Solapur · EDADV Evaluation   |   Slide {slide_num} / 12"
        fp.font.size = Pt(9.5)
        fp.font.color.rgb = c_muted

    def add_card(slide, left, top, width, height, title: str, bullets: list[str], accent=c_blue):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
        card.adjustments[0] = 0.04
        card.fill.solid()
        card.fill.fore_color.rgb = c_card
        card.line.color.rgb = c_border
        card.line.width = Pt(1)

        tb = slide.shapes.add_textbox(Inches(left + 0.25), Inches(top + 0.2), Inches(width - 0.5), Inches(height - 0.35))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = accent

        for item in bullets:
            bp = tf.add_paragraph()
            bp.text = f"• {item}"
            bp.font.size = Pt(12.5)
            bp.font.color.rgb = c_text
            bp.space_before = Pt(7)
            bp.line_spacing = 1.2

    def add_image_box(slide, fig_name: str, left, top, width, height, caption: str):
        fig_path = FIGURES_DIR / fig_name
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
        card.adjustments[0] = 0.03
        card.fill.solid()
        card.fill.fore_color.rgb = c_card
        card.line.color.rgb = c_border
        card.line.width = Pt(1)

        if fig_path.exists():
            slide.shapes.add_picture(str(fig_path), Inches(left + 0.15), Inches(top + 0.15), width=Inches(width - 0.3), height=Inches(height - 0.68))

        cap = slide.shapes.add_textbox(Inches(left + 0.2), Inches(top + height - 0.48), Inches(width - 0.4), Inches(0.4))
        ctf = cap.text_frame
        ctf.word_wrap = True
        cp = ctf.paragraphs[0]
        cp.text = caption
        cp.font.size = Pt(10.5)
        cp.font.color.rgb = c_muted

    # --- SLIDE 1: TITLE ---
    s1 = prs.slides.add_slide(blank)
    add_bg(s1, c_dark)
    tb1 = s1.shapes.add_textbox(Inches(1.0), Inches(1.7), Inches(11.3), Inches(4.2))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    p = tf1.paragraphs[0]
    p.text = "MIT VISHWAPRAYAG UNIVERSITY, SOLAPUR · B.TECH SEMESTER III (EDADV)"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = RGBColor(41, 151, 255)

    p2 = tf1.add_paragraph()
    p2.text = "HeatShield: Urban Heat Exposure Analysis\nand Cooling Intelligence Platform"
    p2.font.size = Pt(40)
    p2.font.bold = True
    p2.font.color.rgb = c_white
    p2.space_before = Pt(18)

    p3 = tf1.add_paragraph()
    p3.text = "Exploratory Data Analysis (EDA), Statistical Inference & Spatial Visualization\nSolapur Urban Agglomeration (2021–2025 · 150,000 Synthetic Simulation Records)"
    p3.font.size = Pt(17)
    p3.font.color.rgb = RGBColor(165, 169, 180)
    p3.space_before = Pt(18)

    p4 = tf1.add_paragraph()
    p4.text = "Team TF-141  |  Led by Bhavin Shankur  •  Furqan Bagwan  •  Aman Shaikh"
    p4.font.size = Pt(13)
    p4.font.bold = True
    p4.font.color.rgb = RGBColor(16, 185, 129)
    p4.space_before = Pt(36)

    # --- SLIDE 2: TEAM MEMBERS ---
    s2 = prs.slides.add_slide(blank)
    add_bg(s2)
    add_header(s2, "Team TF-141 · Project Governance", "Team Members & Integrated Capstone Roles", 2)
    add_card(s2, 0.75, 1.85, 3.75, 4.7, "Bhavin Shankur (SCFU425014)", [
        "Position: Team Leader & Project Lead",
        "Track: Backend & Database Management (DBMS)",
        "Designed 3NF/BCNF relational schema & Supabase PostgreSQL RLS.",
        "Built high-throughput CSV ingestion & coordinated end-to-end integration.",
    ], accent=c_blue)
    add_card(s2, 4.78, 1.85, 3.75, 4.7, "Furqan Bagwan (SCFU425004)", [
        "Position: Team Member",
        "Track: Frontend Development (FSD-1)",
        "Engineered React 18 + Tailwind CSS Apple-inspired UI & Light/Dark themes.",
        "Integrated Leaflet GIS heat map, Recharts dashboard & Data Explorer.",
    ], accent=c_emerald)
    add_card(s2, 8.81, 1.85, 3.75, 4.7, "Aman Shaikh (SCFU425013)", [
        "Position: Team Member (EDADV Lead)",
        "Track: Exploratory Data Analysis & Visualization",
        "Performed data audit, cleaning, IQR screening & Pearson/Spearman analysis.",
        "Developed Jupyter notebooks, ANOVA/OLS models & 300 DPI figures.",
    ], accent=c_orange)

    # --- SLIDE 3: INTRODUCTION & PROBLEM STATEMENT ---
    s3 = prs.slides.add_slide(blank)
    add_bg(s3)
    add_header(s3, "Context & Motivation", "Introduction & Problem Statement", 3)
    add_card(s3, 0.75, 1.85, 5.7, 4.7, "Introduction: Urban Heat in Solapur", [
        "Solapur sits in a semi-arid climatic zone where pre-monsoon temperatures routinely exceed 42°C.",
        "Impervious surfaces (asphalt, concrete) retain radiant heat and amplify Urban Heat Island (UHI) stress.",
        "HeatShield models 100 monitoring sites across 9 morphological zones from 2021 to 2025.",
        "All records are calibrated synthetic academic simulation data (not live IMD telemetry).",
    ], accent=c_blue)
    add_card(s3, 6.85, 1.85, 5.7, 4.7, "Problem Statement", [
        "Planners lack quantitative evidence identifying which urban zones suffer the highest heat exposure.",
        "Unclear strength of association between vegetation (NDVI), built-up density (NDBI), and surface heat (LST).",
        "Need a transparent, verified EDA workflow separating real findings from unverified assumptions.",
        "Goal: Transform 150,000 raw records into validated insights and actionable cooling priorities.",
    ], accent=c_orange)

    # --- SLIDE 4: OBJECTIVES ---
    s4 = prs.slides.add_slide(blank)
    add_bg(s4)
    add_header(s4, "Project Scope", "Key EDA Objectives", 4)
    add_card(s4, 0.75, 1.85, 11.8, 4.75, "Five Core Objectives Aligned with Evaluation Rubric", [
        "1. Multi-File Dataset Management: Load Master CSV, Excel Data Dictionary, and 4 relational CSVs; verify key integrity.",
        "2. Data Quality & Cleaning: Audit missing values (preserving literal 'None'), duplicates, whitespace, dates, and outliers.",
        "3. Univariate, Bivariate & Multivariate EDA: Profile distributions, Pearson/Spearman correlations, and zone disparities.",
        "4. Visual Storytelling: Build clear, well-labeled Matplotlib/Seaborn charts with titles, units, and plain-language captions.",
        "5. Transparent Scientific Reporting: Document simulation boundaries (daytime UTC window, non-causal associations).",
    ], accent=c_blue)

    # --- SLIDE 5: DATASET DESCRIPTION ---
    s5 = prs.slides.add_slide(blank)
    add_bg(s5)
    add_header(s5, "Data Architecture", "Dataset Description & Multi-File Relationships", 5)
    add_card(s5, 0.75, 1.85, 5.7, 4.75, "Master CSV & Excel Data Dictionary", [
        "Heat Shield Master Dataset.csv: 150,000 rows × 57 columns (66.01 MB).",
        "Verified SHA-256 checksum: b9e73ed10d0dc7c8...45e1b83.",
        "100 Solapur locations (17.612°–17.722°N, 75.836°–75.962°E), 1,500 rows each.",
        "Heat Shield Dictionary.xlsx: 2 sheets (58-row dictionary + 7-row 3NF schema).",
    ], accent=c_blue)
    add_card(s5, 6.85, 1.85, 5.7, 4.75, "Normalized Companion Datasets", [
        "Heat Shield Locations.csv (100 × 15): Parent station table (PK: location_id).",
        "Heat Shield Weather Data.csv (150,000 × 18): Atmospheric variables (FK: location_id).",
        "Heat Shield Surface Observations.csv (150,000 × 15): LST & NDVI/NDBI/NDWI indices.",
        "Heat Shield Interventions.csv (150,000 × 11): Risk labels & cooling priority scores.",
    ], accent=c_emerald)

    # --- SLIDE 6: METHODOLOGY ---
    s6 = prs.slides.add_slide(blank)
    add_bg(s6)
    add_header(s6, "Analytical Workflow", "EDA Methodology (Python · NumPy · Pandas · SciPy)", 6)
    add_card(s6, 0.75, 1.85, 3.75, 4.7, "Stage 1: Audit & Cleaning", [
        "SHA-256 verification and schema check against Excel dictionary.",
        "Load with keep_default_na=False to protect 'None' category.",
        "Check duplicate record_id and (station, date) pairs.",
        "Screen extreme values with Tukey 1.5 × IQR rule.",
    ], accent=c_blue)
    add_card(s6, 4.78, 1.85, 3.75, 4.7, "Stage 2: Descriptive & Correlation", [
        "Univariate summaries (mean, SD, median, Q1, Q3, IQR) for 41 numeric fields.",
        "Frequency tables across 9 zones, 4 seasons, and 4 risk tiers.",
        "190 pairwise Pearson (r) & Spearman (rho) correlations.",
        "Monthly and annual aggregations across 100 stations.",
    ], accent=c_emerald)
    add_card(s6, 8.81, 1.85, 3.75, 4.7, "Stage 3: Inference & Visuals", [
        "One-Way ANOVA, Welch's ANOVA & Kruskal-Wallis across 9 zones.",
        "7-predictor OLS regression for LST with HC3 robust SEs & VIF.",
        "Station-level (N = 100) sensitivity check.",
        "14 publication-grade Matplotlib/Seaborn figures (300 DPI).",
    ], accent=c_orange)

    # --- SLIDE 7: DATA CLEANING ---
    s7 = prs.slides.add_slide(blank)
    add_bg(s7)
    add_header(s7, "Quality Assurance", "Data Cleaning & Integrity Verification", 7)
    add_card(s7, 0.75, 1.85, 5.7, 4.7, "Zero Missing & Zero Duplicate Records", [
        "0 unexpected missing/null cells across all 150,000 × 57 master cells.",
        "Literal 'None' in cooling_infrastructure_type (84,000 rows) preserved via keep_default_na=False.",
        "0 exact duplicate rows, 0 duplicate record_id, 0 duplicate (station, date) pairs.",
        "Handled leading blank line in Surface Observations CSV via skip_blank_lines=True.",
    ], accent=c_emerald)
    add_card(s7, 6.85, 1.85, 5.7, 4.7, "Temporal Coverage & Outlier Decisions", [
        "0 physical violations of T_min <= T_air <= T_max or Solapur coordinate bounds.",
        "1,500 observed dates across 1,826 calendar days (326 gap days left un-imputed).",
        "Timestamps span 10 daytime UTC hours (08:00–20:00 UTC); no nocturnal claims made.",
        "Tukey 1.5 × IQR flagged 17 LST rows (54.77–55.35°C in May Industrial); retained as valid extremes.",
    ], accent=c_orange)

    # --- SLIDE 8: GRAPH 1 (DISTRIBUTIONS & BOXPLOTS) ---
    s8 = prs.slides.add_slide(blank)
    add_bg(s8)
    add_header(s8, "Univariate Analysis & Outliers", "Important Graphs: Thermal Distributions & Boxplots", 8)
    add_image_box(
        s8, "01_temperature_humidity_distributions.png", 0.75, 1.75, 5.8, 5.0,
        "Fig 1: Air Temp (mean 34.28°C) vs. wider LST spread (mean 35.89°C, max 55.35°C) and bimodal humidity."
    )
    add_image_box(
        s8, "02_core_variable_boxplots.png", 6.8, 1.75, 5.8, 5.0,
        "Fig 2: Tukey 1.5×IQR boxplots — 0 outliers in air temp, humidity, UHI; 17 upper-tail May LST points."
    )

    # --- SLIDE 9: GRAPH 2 (NDVI/NDBI & CORRELATION) ---
    s9 = prs.slides.add_slide(blank)
    add_bg(s9)
    add_header(s9, "Bivariate & Correlation Analysis", "Important Graphs: Spectral Drivers & Correlation Matrix", 9)
    add_image_box(
        s9, "05_lst_vs_vegetation_indices.png", 0.75, 1.75, 5.8, 5.0,
        "Fig 5: NDVI associates with lower LST (r = -0.307) while built-up NDBI drives heating (r = +0.369)."
    )
    add_image_box(
        s9, "06_core_correlation_matrix.png", 6.8, 1.75, 5.8, 5.0,
        "Fig 6: Pearson matrix — Air Temp (r = +0.94) and Solar (r = +0.59) strongly co-vary with LST."
    )

    # --- SLIDE 10: GRAPH 3 (ZONES & MONTHLY TRENDS) ---
    s10 = prs.slides.add_slide(blank)
    add_bg(s10)
    add_header(s10, "Multivariate & Temporal Patterns", "Important Graphs: Zone Disparities & Monthly Trends", 10)
    add_image_box(
        s10, "03_station_level_lst_by_zone.png", 0.75, 1.75, 5.8, 5.0,
        "Fig 3: Industrial (38.47°C) & Road (38.22°C) zones run ~9°C hotter than Waterbody (29.48°C) & Park."
    )
    add_image_box(
        s10, "07_monthly_temperature_patterns.png", 6.8, 1.75, 5.8, 5.0,
        "Fig 7: Pre-monsoon heat peaks in May (43.58°C mean LST, 40.80°C air) and dips in October (28.12°C LST)."
    )

    # --- SLIDE 11: KEY FINDINGS ---
    s11 = prs.slides.add_slide(blank)
    add_bg(s11)
    add_header(s11, "Empirical Evidence", "Key Analytical Findings", 11)
    add_card(s11, 0.75, 1.85, 5.7, 4.75, "Thermal Disparities & Seasonal Peaks", [
        "8.99°C inter-zone mean LST gap: Industrial (38.47°C) vs. Waterbody (29.48°C).",
        "One-Way ANOVA F = 2895.32 and Kruskal-Wallis H = 18866.46 (p < 0.001).",
        "May records peak thermal stress (43.58°C mean LST, 55.35°C max LST).",
        "34.08% of records (51,118) carry High or Very High source risk labels.",
    ], accent=c_orange)
    add_card(s11, 6.85, 1.85, 5.7, 4.75, "Biophysical Drivers & Predictive Model", [
        "Vegetation cover (r = -0.388) and NDVI (r = -0.307) show cooling associations.",
        "Built-up index NDBI (r = +0.369) and imperviousness (r = +0.348) amplify LST.",
        "7-predictor OLS accounts for 96.18% of LST variance (RMSE = 1.360°C, VIF < 4).",
        "Site-level sensitivity model (N = 100 stations) confirms stability (R² = 0.9830).",
    ], accent=c_blue)

    # --- SLIDE 12: CONCLUSION ---
    s12 = prs.slides.add_slide(blank)
    add_bg(s12)
    add_header(s12, "Summary & Limitations", "Conclusion & Responsible Interpretation", 12)
    add_card(s12, 0.75, 1.85, 5.7, 4.7, "Conclusion", [
        "Audited and integrated all 5 CSV tables and Excel dictionary with 100% completeness.",
        "Identified Industrial, Road, and Commercial corridors during April–May as priority hotspots.",
        "Vegetated parks and waterbodies consistently correspond to cooler microclimates.",
        "Results directly power HeatShield's Dashboard, GIS Heat Map, and Data Explorer.",
    ], accent=c_emerald)
    add_card(s12, 6.85, 1.85, 5.7, 4.7, "Academic Boundaries & Next Steps", [
        "Synthetic academic simulation data — not verified live IMD weather observations.",
        "326 missing calendar days and daytime-only UTC hours (08:00–20:00) exclude nocturnal UHI.",
        "Correlations are descriptive associations, not experimental causal proof.",
        "Future work: integrate real ground-sensor IoT feeds and Landsat/Sentinel GeoTIFFs.",
    ], accent=c_blue)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out_path))
    print(f"Presentation saved successfully to: {out_path}")
    return out_path


if __name__ == "__main__":
    build_eda_presentation()
