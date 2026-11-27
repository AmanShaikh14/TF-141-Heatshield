import duckdb
import os

p_dir = r"F:\MIT VishwaPrayag University\3 - Semester\FSD - DBMS - EDADV Combined Project - TF-141\DBMS Presentation\dataset"
con = duckdb.connect()

tables = ['locations', 'land_cover', 'weather_observations', 'surface_observations', 'heat_assessments', 'interventions']
for t in tables:
    csv_p = os.path.join(p_dir, f"{t}.csv").replace("\\", "/")
    con.execute(f"CREATE TABLE {t} AS SELECT * FROM read_csv_auto('{csv_p}');")

print("DuckDB: All 6 tables loaded successfully!")

q9 = con.execute("""
SELECT COUNT(*) AS total_observations, 
       MIN(air_temperature_c) AS min_air_temp, 
       MAX(air_temperature_c) AS max_air_temp, 
       ROUND(AVG(air_temperature_c), 2) AS avg_air_temp, 
       ROUND(AVG(relative_humidity_pct), 2) AS avg_humidity 
FROM weather_observations;
""").fetchdf()
print("\n[Query 9 - Weather Aggregates]:\n", q9)

q13 = con.execute("""
SELECT l.zone_type, 
       COUNT(DISTINCT s.location_id) AS station_count, 
       ROUND(AVG(s.land_surface_temperature_c), 2) AS avg_surface_temp, 
       ROUND(AVG(s.vegetation_cover_pct), 1) AS avg_veg_pct, 
       ROUND(AVG(s.impervious_surface_pct), 1) AS avg_impervious_pct 
FROM surface_observations s 
JOIN locations l ON s.location_id = l.location_id 
GROUP BY l.zone_type 
ORDER BY avg_surface_temp DESC;
""").fetchdf()
print("\n[Query 13 - Zone LST & Veg Cover]:\n", q13)

q28 = con.execute("""
SELECT year, 
       COUNT(*) AS total_annual_readings, 
       ROUND(AVG(air_temperature_c), 2) AS annual_mean_temp, 
       ROUND(MAX(air_temperature_c), 2) AS annual_absolute_max_temp, 
       SUM(CASE WHEN air_temperature_c >= 40.0 THEN 1 ELSE 0 END) AS extreme_heat_ge_40c 
FROM weather_observations 
GROUP BY year 
ORDER BY year ASC;
""").fetchdf()
print("\n[Query 28 - Annual Heat Trend]:\n", q28)
