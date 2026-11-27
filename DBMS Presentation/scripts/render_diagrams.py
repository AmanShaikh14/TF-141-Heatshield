import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

def draw_er_diagram(out_png, out_pdf):
    fig, ax = plt.subplots(figsize=(20, 13), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    # Background
    fig.patch.set_facecolor('#F8FAFC')
    ax.set_facecolor('#F8FAFC')

    # Title Block
    ax.text(50, 97.5, "HEATSHIELD: 3NF RELATIONAL ENTITY-RELATIONSHIP (ER) DIAGRAM", 
            fontsize=18, fontweight='bold', ha='center', va='center', color='#0F172A', fontfamily='sans-serif')
    ax.text(50, 95.0, "Database Management Systems (SC2110) | Team TF-141 | Solapur Urban Heat Study Area (150,000 Records)", 
            fontsize=11, ha='center', va='center', color='#475569', fontfamily='sans-serif')

    # Entity card definitions: (x, y, w, h, title, subtitle, header_color, body_color, border_color, attributes)
    entities = [
        {
            "id": "loc",
            "x": 6, "y": 52, "w": 26, "h": 38,
            "title": "LOCATIONS",
            "subtitle": "Geospatial Station Dimension (100 Rows)",
            "hdr": "#1E3A8A", "body": "#EFF6FF", "bdr": "#3B82F6",
            "attrs": [
                ("[PK] location_id : VARCHAR(20)", True),
                ("[UK] location_name : VARCHAR(120)", False),
                ("zone_type : VARCHAR(30)", False),
                ("city, state, country : VARCHAR(50)", False),
                ("latitude, longitude : DECIMAL(9,6)", False),
                ("elevation_m : SMALLINT", False),
                ("population_density_per_km2 : INT", False),
                ("distance_to_green_space_m : INT", False),
                ("distance_to_water_m : INT", False),
                ("cooling_infrastructure_present : BOOL", False),
                ("cooling_infrastructure_type : VARCHAR", False),
                ("vulnerable_population_index : DECIMAL", False)
            ]
        },
        {
            "id": "lc",
            "x": 6, "y": 8, "w": 26, "h": 36,
            "title": "LAND_COVER",
            "subtitle": "Morphological Baseline (100 Rows)",
            "hdr": "#065F46", "body": "#ECFDF5", "bdr": "#10B981",
            "attrs": [
                ("[PK, FK] location_id : VARCHAR(20)", True),
                ("zone_type : VARCHAR(30)", False),
                ("base_vegetation_cover_pct : DECIMAL", False),
                ("base_impervious_surface_pct : DECIMAL", False),
                ("base_building_density_index : DECIMAL", False),
                ("base_road_density_km_per_km2 : DECIMAL", False),
                ("base_tree_canopy_cover_pct : DECIMAL", False),
                ("surface_albedo : DECIMAL(3,2)", False)
            ]
        },
        {
            "id": "weather",
            "x": 37, "y": 48, "w": 26, "h": 42,
            "title": "WEATHER_OBSERVATIONS",
            "subtitle": "Meteorological Fact Table (150,000 Rows)",
            "hdr": "#B45309", "body": "#FFFBEB", "bdr": "#F59E0B",
            "attrs": [
                ("[PK] record_id : VARCHAR(30)", True),
                ("[FK] location_id : VARCHAR(20)", True),
                ("[UQ] (location_id, observation_datetime)", True),
                ("observation_date : DATE", False),
                ("year, month, day : INT", False),
                ("season : VARCHAR(20)", False),
                ("air_temperature_c : DECIMAL(5,2)", False),
                ("max_air_temperature_c : DECIMAL", False),
                ("min_air_temperature_c : DECIMAL", False),
                ("relative_humidity_pct : DECIMAL", False),
                ("wind_speed_mps, direction : DECIMAL", False),
                ("solar_radiation_w_m2 : DECIMAL", False),
                ("precipitation_mm, cloud_cover : DEC", False),
                ("atmospheric_pressure_hpa : DECIMAL", False)
            ]
        },
        {
            "id": "surf",
            "x": 68, "y": 68, "w": 26, "h": 22,
            "title": "SURFACE_OBSERVATIONS",
            "subtitle": "Remote Sensing Fact (150,000 Rows)",
            "hdr": "#0F766E", "body": "#F0FDFA", "bdr": "#14B8A6",
            "attrs": [
                ("[PK, FK] record_id : VARCHAR(30)", True),
                ("[FK] location_id : VARCHAR(20)", True),
                ("land_surface_temperature_c : DECIMAL", False),
                ("surface_temperature_anomaly_c : DEC", False),
                ("ndvi, ndbi, ndwi : DECIMAL(4,3)", False),
                ("vegetation_cover_pct, impervious : %", False),
                ("tree_canopy_pct, shade_availability : %", False)
            ]
        },
        {
            "id": "assess",
            "x": 68, "y": 38, "w": 26, "h": 22,
            "title": "HEAT_ASSESSMENTS",
            "subtitle": "Thermal Risk Fact (150,000 Rows)",
            "hdr": "#BE123C", "body": "#FFF1F2", "bdr": "#F43F5E",
            "attrs": [
                ("[PK, FK] record_id : VARCHAR(30)", True),
                ("[FK] location_id : VARCHAR(20)", True),
                ("urban_heat_island_intensity_c : DEC", False),
                ("pedestrian, traffic, built_up_idx : DEC", False),
                ("heat_exposure_index : DECIMAL(4,1)", False),
                ("vulnerable_population_index : DECIMAL", False),
                ("heat_risk_category : VARCHAR(20)", False)
            ]
        },
        {
            "id": "interv",
            "x": 68, "y": 8, "w": 26, "h": 22,
            "title": "INTERVENTIONS",
            "subtitle": "Cooling Decision Fact (150,000 Rows)",
            "hdr": "#6D28D9", "body": "#FAF5FF", "bdr": "#A855F7",
            "attrs": [
                ("[PK, FK] record_id : VARCHAR(30)", True),
                ("[FK] location_id : VARCHAR(20)", True),
                ("shade_gap_index : DECIMAL(4,1)", False),
                ("green_cover_deficit_pct : DECIMAL(4,1)", False),
                ("cooling_priority_score : DECIMAL(4,1)", False),
                ("recommended_intervention : VARCHAR(120)", False),
                ("estimated_cooling_potential_c : DEC", False)
            ]
        }
    ]

    # Draw each entity box
    for ent in entities:
        x, y, w, h = ent["x"], ent["y"], ent["w"], ent["h"]
        # Outer box
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=1.0",
                                      linewidth=1.8, edgecolor=ent["bdr"], facecolor=ent["body"])
        ax.add_patch(rect)

        # Header box
        hdr_h = 4.2
        hdr_rect = patches.FancyBboxPatch((x, y + h - hdr_h), w, hdr_h, boxstyle="round,pad=0.2,rounding_size=0.8",
                                          linewidth=1.2, edgecolor=ent["bdr"], facecolor=ent["hdr"])
        ax.add_patch(hdr_rect)

        # Header Text
        ax.text(x + w/2, y + h - 1.8, ent["title"], fontsize=11, fontweight='bold', ha='center', va='center', color='#FFFFFF')
        ax.text(x + w/2, y + h - 3.2, ent["subtitle"], fontsize=8, ha='center', va='center', color='#CBD5E1')

        # Attributes list
        start_y = y + h - hdr_h - 1.6
        for attr, is_key in ent["attrs"]:
            weight = 'bold' if is_key else 'normal'
            color = '#1E3A8A' if '[PK]' in attr else ('#047857' if '[FK]' in attr else '#334155')
            ax.text(x + 1.2, start_y, attr, fontsize=7.5, fontweight=weight, color=color, va='center')
            start_y -= 2.0

    # Draw relationship connector lines with arrows & cardinality labels
    def draw_rel(x1, y1, x2, y2, label, card1="1", card2="N", color="#475569"):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="->", color=color, lw=1.5, ls="-", shrinkA=4, shrinkB=4))
        mid_x = (x1 + x2) / 2
        mid_y = (y1 + y2) / 2
        ax.text(mid_x, mid_y + 1.0, label, fontsize=8, fontweight='bold', ha='center', va='center',
                bbox=dict(boxstyle="round,pad=0.2", facecolor="#FFFFFF", edgecolor=color, lw=0.8))
        ax.text(x1 + (1.5 if x2 > x1 else -1.5), y1, card1, fontsize=8, fontweight='bold', color=color)
        ax.text(x2 + (-1.5 if x2 > x1 else 1.5), y2, card2, fontsize=8, fontweight='bold', color=color)

    # Relationship 1: LOCATIONS -> LAND_COVER (1:1)
    draw_rel(19, 52, 19, 44, "has baseline", card1="1", card2="1", color="#059669")

    # Relationship 2: LOCATIONS -> WEATHER_OBSERVATIONS (1:N)
    draw_rel(32, 70, 37, 70, "monitors", card1="1", card2="N", color="#2563EB")

    # Relationship 3: WEATHER -> SURFACE (1:1)
    draw_rel(63, 76, 68, 76, "co-registers", card1="1", card2="1", color="#0D9488")

    # Relationship 4: WEATHER -> HEAT_ASSESSMENTS (1:1)
    draw_rel(63, 60, 68, 52, "evaluates", card1="1", card2="1", color="#E11D48")

    # Relationship 5: WEATHER -> INTERVENTIONS (1:1)
    draw_rel(50, 48, 68, 22, "prioritizes", card1="1", card2="1", color="#7C3AED")

    # Legend / Metadata footer
    ax.text(50, 3.0, "Entity Cardinality:  [1:1] Strict One-to-One Extension  |  [1:N] One-to-Many Station Panel Observation  |  Engine: MySQL InnoDB  |  Normal Form: BCNF / 3NF",
            fontsize=9, ha='center', va='center', color='#64748B', style='italic')

    plt.tight_layout()
    plt.savefig(out_png, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none', bbox_inches='tight')
    plt.savefig(out_pdf, facecolor=fig.get_facecolor(), edgecolor='none', bbox_inches='tight')
    plt.close()
    print(f"Generated: {out_png}")
    print(f"Generated: {out_pdf}")


def draw_relational_schema(out_png):
    fig, ax = plt.subplots(figsize=(20, 12), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')

    fig.patch.set_facecolor('#F8FAFC')
    ax.set_facecolor('#F8FAFC')

    # Title Block
    ax.text(50, 97.5, "HEATSHIELD: NORMALIZED RELATIONAL SCHEMA & FOREIGN KEY TOPOLOGY", 
            fontsize=18, fontweight='bold', ha='center', va='center', color='#0F172A')
    ax.text(50, 95.0, "Physical Database Model | InnoDB Storage Engine | MySQL 8.0+ / 9.x Compatible", 
            fontsize=11, ha='center', va='center', color='#475569')

    # Schema boxes
    tables = [
        {
            "name": "locations (Dimension Table)",
            "x": 5, "y": 55, "w": 26, "h": 36, "col": "#1E40AF", "bg": "#EFF6FF",
            "schema": [
                "location_id : VARCHAR(20) [PK]",
                "location_name : VARCHAR(120) [UNIQUE]",
                "zone_type : VARCHAR(30) [INDEX]",
                "city, state, country : VARCHAR(50)",
                "latitude, longitude : DECIMAL(9,6)",
                "elevation_m : SMALLINT",
                "population_density_per_km2 : INT",
                "distance_to_green_space_m : INT",
                "distance_to_water_m : INT",
                "cooling_infrastructure_present : BOOL",
                "cooling_infrastructure_type : VARCHAR",
                "vulnerable_population_index : DECIMAL"
            ]
        },
        {
            "name": "land_cover (Morphological Baseline)",
            "x": 5, "y": 12, "w": 26, "h": 32, "col": "#065F46", "bg": "#ECFDF5",
            "schema": [
                "location_id : VARCHAR(20) [PK, FK -> locations]",
                "zone_type : VARCHAR(30) [INDEX]",
                "base_vegetation_cover_pct : DECIMAL(4,1)",
                "base_impervious_surface_pct : DECIMAL(4,1)",
                "base_building_density_index : DECIMAL(3,2)",
                "base_road_density_km_per_km2 : DECIMAL",
                "base_tree_canopy_cover_pct : DECIMAL(4,1)",
                "surface_albedo : DECIMAL(3,2)"
            ]
        },
        {
            "name": "weather_observations (Meteorological Fact)",
            "x": 37, "y": 48, "w": 26, "h": 43, "col": "#9A3412", "bg": "#FFFBEB",
            "schema": [
                "record_id : VARCHAR(30) [PK]",
                "location_id : VARCHAR(20) [FK -> locations]",
                "observation_datetime : DATETIME",
                "observation_date : DATE [INDEX]",
                "year, month, day : INT",
                "season : VARCHAR(20) [INDEX]",
                "air_temperature_c : DECIMAL(5,2)",
                "max_air_temperature_c : DECIMAL(5,2)",
                "min_air_temperature_c : DECIMAL(5,2)",
                "relative_humidity_pct : DECIMAL(4,1)",
                "wind_speed_mps : DECIMAL(4,2)",
                "solar_radiation_w_m2 : DECIMAL(6,1)",
                "precipitation_mm : DECIMAL(5,1)",
                "cloud_cover_pct : DECIMAL(4,1)",
                "atmospheric_pressure_hpa : DECIMAL"
            ]
        },
        {
            "name": "surface_observations (Remote Sensing Fact)",
            "x": 68, "y": 68, "w": 26, "h": 23, "col": "#0F766E", "bg": "#F0FDFA",
            "schema": [
                "record_id : VARCHAR(30) [PK, FK -> weather]",
                "location_id : VARCHAR(20) [FK -> locations]",
                "observation_datetime : DATETIME",
                "land_surface_temperature_c : DECIMAL",
                "surface_temperature_anomaly_c : DEC",
                "ndvi, ndbi, ndwi : DECIMAL(4,3)",
                "vegetation_cover_pct, impervious : %"
            ]
        },
        {
            "name": "heat_assessments (Public Health Fact)",
            "x": 68, "y": 40, "w": 26, "h": 22, "col": "#9F1239", "bg": "#FFF1F2",
            "schema": [
                "record_id : VARCHAR(30) [PK, FK -> weather]",
                "location_id : VARCHAR(20) [FK -> locations]",
                "urban_heat_island_intensity_c : DEC",
                "pedestrian_activity_index : DECIMAL",
                "traffic_intensity_index : DECIMAL",
                "heat_exposure_index : DECIMAL(4,1)",
                "heat_risk_category : VARCHAR(20) [INDEX]"
            ]
        },
        {
            "name": "interventions (Cooling Action Fact)",
            "x": 68, "y": 12, "w": 26, "h": 22, "col": "#5B21B6", "bg": "#FAF5FF",
            "schema": [
                "record_id : VARCHAR(30) [PK, FK -> weather]",
                "location_id : VARCHAR(20) [FK -> locations]",
                "shade_gap_index : DECIMAL(4,1)",
                "green_cover_deficit_pct : DECIMAL(4,1)",
                "cooling_priority_score : DEC [INDEX]",
                "recommended_intervention : VARCHAR(120)",
                "estimated_cooling_potential_c : DEC"
            ]
        }
    ]

    for tbl in tables:
        x, y, w, h = tbl["x"], tbl["y"], tbl["w"], tbl["h"]
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=0.8",
                                      linewidth=1.6, edgecolor=tbl["col"], facecolor=tbl["bg"])
        ax.add_patch(rect)

        hdr_h = 3.6
        hdr = patches.FancyBboxPatch((x, y + h - hdr_h), w, hdr_h, boxstyle="round,pad=0.2,rounding_size=0.6",
                                     linewidth=1.2, edgecolor=tbl["col"], facecolor=tbl["col"])
        ax.add_patch(hdr)
        ax.text(x + w/2, y + h - 1.8, tbl["name"], fontsize=9.5, fontweight='bold', ha='center', va='center', color='#FFFFFF')

        start_y = y + h - hdr_h - 1.5
        for col_def in tbl["schema"]:
            is_pk = "[PK" in col_def
            is_fk = "[FK" in col_def
            txt_col = '#1E3A8A' if is_pk else ('#047857' if is_fk else '#334155')
            weight = 'bold' if (is_pk or is_fk) else 'normal'
            ax.text(x + 1.2, start_y, col_def, fontsize=7.2, fontweight=weight, color=txt_col, va='center')
            start_y -= 1.8

    # Foreign Key connectors
    def draw_fk(x1, y1, x2, y2, fk_name, col="#3B82F6"):
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle="->", color=col, lw=1.6, ls="--", shrinkA=4, shrinkB=4))
        mid_x = (x1 + x2) / 2
        mid_y = (y1 + y2) / 2
        ax.text(mid_x, mid_y + 0.8, fk_name, fontsize=7, fontweight='bold', ha='center', va='center',
                bbox=dict(boxstyle="round,pad=0.15", facecolor="#FFFFFF", edgecolor=col, lw=0.6))

    draw_fk(18, 55, 18, 44, "FK: location_id", col="#059669")
    draw_fk(31, 72, 37, 72, "FK: location_id", col="#2563EB")
    draw_fk(63, 76, 68, 76, "FK: record_id", col="#0D9488")
    draw_fk(63, 62, 68, 54, "FK: record_id", col="#E11D48")
    draw_fk(50, 48, 68, 24, "FK: record_id", col="#7C3AED")

    ax.text(50, 4.0, "Legend:  Solid Blue = Station Dimension  |  Dashed Connector = Foreign Key Link  |  Engine: MySQL InnoDB  |  Charset: utf8mb4",
            fontsize=9, ha='center', va='center', color='#64748B', style='italic')

    plt.tight_layout()
    plt.savefig(out_png, dpi=300, facecolor=fig.get_facecolor(), edgecolor='none', bbox_inches='tight')
    plt.close()
    print(f"Generated: {out_png}")

if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    presentation_dir = os.path.abspath(os.path.join(script_dir, ".."))
    diag_dir = os.path.join(presentation_dir, "diagrams")
    os.makedirs(diag_dir, exist_ok=True)

    draw_er_diagram(os.path.join(diag_dir, "er_diagram.png"), os.path.join(diag_dir, "er_diagram.pdf"))
    draw_relational_schema(os.path.join(diag_dir, "relational_schema.png"))
