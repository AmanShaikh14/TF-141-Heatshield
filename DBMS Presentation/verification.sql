-- ============================================================================
-- HEATSHIELD: DATABASE POST-IMPORT VERIFICATION & AUDIT SUITE
-- Academic Course: Database Management Systems (SC2110) | Total Marks: 20
-- Academic Institution: MIT Vishwaprayag University (MIT-VPU), Solapur
-- Team: TF-141 | Backend & Database Lead: Bhavin Shankur (SCFU425014)
-- Target Dialect: MySQL 8.0+ / 9.x | Database: heatshield_db
-- ============================================================================

USE heatshield_db;

-- ----------------------------------------------------------------------------
-- SECTION 1: TABLE RECORD COUNTS & COMPLETENESS AUDIT
-- Expected: 100 stations, 100 land cover, 150,000 observations per fact table.
-- ----------------------------------------------------------------------------
SELECT '1. Record Count: locations' AS audit_check, 
       COUNT(*) AS actual_value, 
       100 AS expected_value,
       CASE WHEN COUNT(*) = 100 THEN 'PASS' ELSE 'FAIL' END AS status
FROM locations
UNION ALL
SELECT '2. Record Count: land_cover', 
       COUNT(*), 
       100,
       CASE WHEN COUNT(*) = 100 THEN 'PASS' ELSE 'FAIL' END
FROM land_cover
UNION ALL
SELECT '3. Record Count: weather_observations', 
       COUNT(*), 
       150000,
       CASE WHEN COUNT(*) = 150000 THEN 'PASS' ELSE 'FAIL' END
FROM weather_observations
UNION ALL
SELECT '4. Record Count: surface_observations', 
       COUNT(*), 
       150000,
       CASE WHEN COUNT(*) = 150000 THEN 'PASS' ELSE 'FAIL' END
FROM surface_observations
UNION ALL
SELECT '5. Record Count: heat_assessments', 
       COUNT(*), 
       150000,
       CASE WHEN COUNT(*) = 150000 THEN 'PASS' ELSE 'FAIL' END
FROM heat_assessments
UNION ALL
SELECT '6. Record Count: interventions', 
       COUNT(*), 
       150000,
       CASE WHEN COUNT(*) = 150000 THEN 'PASS' ELSE 'FAIL' END
FROM interventions;


-- ----------------------------------------------------------------------------
-- SECTION 2: PRIMARY KEY UNIQUENESS & DUPLICATE IDENTIFICATION
-- Expected: Zero duplicate primary keys across any table.
-- ----------------------------------------------------------------------------
SELECT 'Duplicate PKs: locations' AS audit_check,
       COUNT(*) - COUNT(DISTINCT location_id) AS duplicate_count,
       0 AS expected_duplicates,
       CASE WHEN COUNT(*) = COUNT(DISTINCT location_id) THEN 'PASS' ELSE 'FAIL' END AS status
FROM locations
UNION ALL
SELECT 'Duplicate PKs: land_cover',
       COUNT(*) - COUNT(DISTINCT location_id),
       0,
       CASE WHEN COUNT(*) = COUNT(DISTINCT location_id) THEN 'PASS' ELSE 'FAIL' END
FROM land_cover
UNION ALL
SELECT 'Duplicate PKs: weather_observations',
       COUNT(*) - COUNT(DISTINCT record_id),
       0,
       CASE WHEN COUNT(*) = COUNT(DISTINCT record_id) THEN 'PASS' ELSE 'FAIL' END
FROM weather_observations
UNION ALL
SELECT 'Duplicate PKs: surface_observations',
       COUNT(*) - COUNT(DISTINCT record_id),
       0,
       CASE WHEN COUNT(*) = COUNT(DISTINCT record_id) THEN 'PASS' ELSE 'FAIL' END
FROM surface_observations
UNION ALL
SELECT 'Duplicate PKs: heat_assessments',
       COUNT(*) - COUNT(DISTINCT record_id),
       0,
       CASE WHEN COUNT(*) = COUNT(DISTINCT record_id) THEN 'PASS' ELSE 'FAIL' END
FROM heat_assessments
UNION ALL
SELECT 'Duplicate PKs: interventions',
       COUNT(*) - COUNT(DISTINCT record_id),
       0,
       CASE WHEN COUNT(*) = COUNT(DISTINCT record_id) THEN 'PASS' ELSE 'FAIL' END
FROM interventions;


-- ----------------------------------------------------------------------------
-- SECTION 3: CANDIDATE KEY INTEGRITY (COMPOSITE UNIQUE AUDIT)
-- Expected: Exactly 150,000 unique (location_id, observation_datetime) pairs.
-- ----------------------------------------------------------------------------
SELECT 'Unique (location_id, observation_datetime) Pairs' AS audit_check,
       COUNT(DISTINCT CONCAT(location_id, '_', observation_datetime)) AS actual_value,
       150000 AS expected_value,
       CASE WHEN COUNT(DISTINCT CONCAT(location_id, '_', observation_datetime)) = 150000 THEN 'PASS' ELSE 'FAIL' END AS status
FROM weather_observations;


-- ----------------------------------------------------------------------------
-- SECTION 4: REFERENTIAL INTEGRITY (ORPHANED RECORD DETECTION)
-- Expected: Exactly 0 orphaned foreign key references across all relationships.
-- ----------------------------------------------------------------------------
SELECT 'Orphaned land_cover (Invalid location_id)' AS audit_check,
       COUNT(*) AS actual_orphans,
       0 AS expected_orphans,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END AS status
FROM land_cover lc
LEFT JOIN locations l ON lc.location_id = l.location_id
WHERE l.location_id IS NULL
UNION ALL
SELECT 'Orphaned weather_observations (Invalid location_id)',
       COUNT(*),
       0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM weather_observations w
LEFT JOIN locations l ON w.location_id = l.location_id
WHERE l.location_id IS NULL
UNION ALL
SELECT 'Orphaned surface_observations (Invalid record_id)',
       COUNT(*),
       0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM surface_observations s
LEFT JOIN weather_observations w ON s.record_id = w.record_id
WHERE w.record_id IS NULL
UNION ALL
SELECT 'Orphaned heat_assessments (Invalid record_id)',
       COUNT(*),
       0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM heat_assessments h
LEFT JOIN weather_observations w ON h.record_id = w.record_id
WHERE w.record_id IS NULL
UNION ALL
SELECT 'Orphaned interventions (Invalid record_id)',
       COUNT(*),
       0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM interventions i
LEFT JOIN weather_observations w ON i.record_id = w.record_id
WHERE w.record_id IS NULL;


-- ----------------------------------------------------------------------------
-- SECTION 5: DOMAIN CONSTRAINT & VALUE BOUNDARY VERIFICATION
-- Expected: All attributes adhere strictly to physical, spatial, and percentage boundaries.
-- ----------------------------------------------------------------------------
SELECT 'Geographic Bounds (Solapur Urban Box: 17.50-17.85 N, 75.75-76.10 E)' AS audit_check,
       COUNT(*) AS violations,
       0 AS expected_violations,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END AS status
FROM locations
WHERE latitude NOT BETWEEN 17.500000 AND 17.850000
   OR longitude NOT BETWEEN 75.750000 AND 76.100000
UNION ALL
SELECT 'Temperature Hierarchy (min_temp <= air_temp <= max_temp)',
       COUNT(*),
       0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM weather_observations
WHERE NOT (min_air_temperature_c <= air_temperature_c AND air_temperature_c <= max_air_temperature_c)
UNION ALL
SELECT 'Relative Humidity Domain (0.0 to 100.0 %)',
       COUNT(*),
       0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM weather_observations
WHERE relative_humidity_pct NOT BETWEEN 0.0 AND 100.0
UNION ALL
SELECT 'NDVI Spectral Index Domain (-1.000 to +1.000)',
       COUNT(*),
       0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM surface_observations
WHERE ndvi NOT BETWEEN -1.000 AND 1.000
UNION ALL
SELECT 'Surface Albedo Domain (0.00 to 1.00)',
       COUNT(*),
       0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM land_cover
WHERE surface_albedo NOT BETWEEN 0.00 AND 1.00
UNION ALL
SELECT 'Cooling Priority Score Domain (0.0 to 100.0)',
       COUNT(*),
       0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM interventions
WHERE cooling_priority_score NOT BETWEEN 0.0 AND 100.0
UNION ALL
SELECT 'Heat Risk Categories (Low, Moderate, High, Very High)',
       COUNT(*),
       0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM heat_assessments
WHERE heat_risk_category NOT IN ('Low', 'Moderate', 'High', 'Very High');


-- ----------------------------------------------------------------------------
-- SECTION 6: UNEXPECTED NULL VALUE AUDIT
-- Expected: Zero unexpected NULLs in all mandatory columns.
-- (Note: locations.cooling_infrastructure_type is nullable only when present = false).
-- ----------------------------------------------------------------------------
SELECT 'Illegal NULLs in locations' AS audit_check,
       COUNT(*) AS illegal_null_count,
       0 AS expected_nulls,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END AS status
FROM locations
WHERE location_id IS NULL 
   OR location_name IS NULL 
   OR zone_type IS NULL 
   OR latitude IS NULL 
   OR longitude IS NULL 
   OR (cooling_infrastructure_present = TRUE AND cooling_infrastructure_type IS NULL)
UNION ALL
SELECT 'Illegal NULLs in land_cover',
       COUNT(*),
       0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM land_cover
WHERE location_id IS NULL 
   OR base_vegetation_cover_pct IS NULL 
   OR base_impervious_surface_pct IS NULL 
   OR surface_albedo IS NULL
UNION ALL
SELECT 'Illegal NULLs in weather_observations',
       COUNT(*),
       0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM weather_observations
WHERE record_id IS NULL 
   OR location_id IS NULL 
   OR observation_datetime IS NULL 
   OR air_temperature_c IS NULL 
   OR relative_humidity_pct IS NULL
UNION ALL
SELECT 'Illegal NULLs in surface_observations',
       COUNT(*),
       0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM surface_observations
WHERE record_id IS NULL 
   OR location_id IS NULL 
   OR land_surface_temperature_c IS NULL 
   OR ndvi IS NULL
UNION ALL
SELECT 'Illegal NULLs in heat_assessments',
       COUNT(*),
       0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM heat_assessments
WHERE record_id IS NULL 
   OR location_id IS NULL 
   OR urban_heat_island_intensity_c IS NULL 
   OR heat_risk_category IS NULL
UNION ALL
SELECT 'Illegal NULLs in interventions',
       COUNT(*),
       0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM interventions
WHERE record_id IS NULL 
   OR location_id IS NULL 
   OR cooling_priority_score IS NULL 
   OR recommended_intervention IS NULL;

-- ============================================================================
-- END OF VERIFICATION SUITE
-- ============================================================================
