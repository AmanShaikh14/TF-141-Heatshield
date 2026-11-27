-- ============================================================================
-- HEATSHIELD: COMPLETE DATASET INSERTION & POPULATION SCRIPT
-- Academic Course: Database Management Systems (SC2110) | Total Marks: 20
-- Team: TF-141 | Backend & Database: Bhavin Shankur (SCFU425014)
-- Target Dialect: MySQL 8.0+ / 9.x | Database: heatshield_db
-- ============================================================================

USE heatshield_db;

SET FOREIGN_KEY_CHECKS = 0;
SET AUTOCOMMIT = 0;
START TRANSACTION;

-- ============================================================================
-- PART 1: COMPLETE LOCATIONS DIMENSION INSERTION (ALL 100 STATIONS)
-- ============================================================================
INSERT INTO locations (
    location_id, location_name, zone_type, city, state, country,
    latitude, longitude, elevation_m, population_density_per_km2,
    distance_to_green_space_m, distance_to_water_m,
    cooling_infrastructure_present, cooling_infrastructure_type,
    vulnerable_population_index
) VALUES
('SOL-LOC-001', 'Jule Solapur Sector 1 - D-Mart Enclave', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.632500, 75.894000, 462, 19500, 320, 2800, 1, 'Trees', 38.0),
('SOL-LOC-002', 'Jule Solapur Sector 4 - Asara Chowk Enclave', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.639000, 75.901000, 460, 22000, 250, 2500, 1, 'Trees', 42.0),
('SOL-LOC-003', 'Bhavani Peth Traditional Residential Quarter', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.668000, 75.912000, 456, 32500, 680, 1100, 0, NULL, 68.0),
('SOL-LOC-004', 'Murarji Peth Core Residential Lane', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.662000, 75.908000, 455, 34000, 750, 950, 0, NULL, 72.0),
('SOL-LOC-005', 'Budhwar Peth Dense Residential Cluster', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.665000, 75.917000, 454, 31000, 620, 1200, 0, NULL, 65.0),
('SOL-LOC-006', 'Navi Peth Residential Outskirts', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.671000, 75.904000, 457, 28000, 510, 1400, 0, NULL, 58.0),
('SOL-LOC-007', 'Majrewadi Housing Board Colony', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.648000, 75.932000, 452, 16000, 420, 900, 1, 'Trees', 44.0),
('SOL-LOC-008', 'Ashok Chowk Residential Enclave', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.657000, 75.919000, 455, 29500, 580, 1350, 0, NULL, 64.0),
('SOL-LOC-009', 'Vijapur Road Housing Society Phase 1', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.625000, 75.885000, 465, 15500, 310, 3200, 1, 'Trees', 35.0),
('SOL-LOC-010', 'Vijapur Road Housing Society Phase 2', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.618000, 75.879000, 468, 14200, 360, 3600, 1, 'Trees', 36.0),
('SOL-LOC-011', 'Kumtha Naka Residential Extension', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.643000, 75.925000, 453, 24000, 490, 1600, 0, NULL, 52.0),
('SOL-LOC-012', 'Degaon Nagar Housing Layout', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.635000, 75.862000, 470, 12000, 450, 2900, 1, 'Trees', 40.0),
('SOL-LOC-013', 'Soregaon Residential Colony', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.622000, 75.915000, 462, 13500, 380, 2400, 1, 'Trees', 41.0),
('SOL-LOC-014', 'Shelgi Residential Layout Block A', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.692000, 75.928000, 459, 16800, 290, 1900, 1, 'Trees', 43.0),
('SOL-LOC-015', 'Shelgi Residential Layout Block B', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.698000, 75.934000, 461, 14500, 340, 2200, 1, 'Trees', 39.0),
('SOL-LOC-016', 'Bale Gaon Residential Expansion', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.705000, 75.875000, 466, 11500, 410, 3400, 1, 'Trees', 37.0),
('SOL-LOC-017', 'Nehru Nagar Municipal Colony', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.674000, 75.892000, 460, 26500, 540, 1500, 0, NULL, 60.0),
('SOL-LOC-018', 'Kegaon Teachers Colony', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.688000, 75.852000, 472, 10800, 320, 3800, 1, 'Trees', 32.0),
('SOL-LOC-019', 'Pratap Nagar Urban Colony', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.645000, 75.898000, 461, 21000, 280, 2600, 1, 'Trees', 45.0),
('SOL-LOC-020', 'Shastri Nagar Residential Pocket', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.659000, 75.924000, 454, 27500, 610, 1300, 0, NULL, 62.0),
('SOL-LOC-021', 'Guru Nanak Nagar', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.678000, 75.908000, 457, 23500, 440, 1700, 0, NULL, 50.0),
('SOL-LOC-022', 'Indira Nagar Informal Settlement', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.652000, 75.938000, 451, 36000, 820, 850, 0, NULL, 78.0),
('SOL-LOC-023', 'Karnik Nagar Middle Income Enclave', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.682000, 75.918000, 458, 20500, 360, 1950, 1, 'Trees', 44.0),
('SOL-LOC-024', 'Modi Khana Old Quarter', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.666000, 75.903000, 457, 33500, 720, 1150, 0, NULL, 70.0),
('SOL-LOC-025', 'Antrolikar Nagar Layout', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.636000, 75.889000, 463, 17500, 330, 2900, 1, 'Trees', 39.0),
('SOL-LOC-026', 'Saiful Housing Complex', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.629000, 75.874000, 466, 18200, 350, 3100, 1, 'Trees', 42.0),
('SOL-LOC-027', 'Damani Nagar Co-op Society', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.685000, 75.899000, 459, 19000, 310, 1800, 1, 'Trees', 41.0),
('SOL-LOC-028', 'Vasant Nagar Green Suburb', 'Residential', 'Solapur', 'Maharashtra', 'India', 17.615000, 75.892000, 465, 13000, 220, 2700, 1, 'Trees', 34.0),
('SOL-LOC-029', 'Navi Peth Textile Wholesale Market', 'Commercial', 'Solapur', 'Maharashtra', 'India', 17.669500, 75.906500, 456, 24500, 820, 1250, 0, NULL, 55.0),
('SOL-LOC-030', 'Saat Rasta Central Commercial Hub', 'Commercial', 'Solapur', 'Maharashtra', 'India', 17.652000, 75.903500, 459, 21000, 450, 1800, 0, NULL, 48.0),
('SOL-LOC-031', 'Cloth Market Bhavani Peth Arcade', 'Commercial', 'Solapur', 'Maharashtra', 'India', 17.667000, 75.910000, 455, 26000, 890, 1050, 0, NULL, 58.0),
('SOL-LOC-032', 'Station Road Commercial Strip', 'Commercial', 'Solapur', 'Maharashtra', 'India', 17.674500, 75.914000, 454, 22500, 650, 1400, 0, NULL, 52.0),
('SOL-LOC-033', 'Samrat Chowk Retail Plaza', 'Commercial', 'Solapur', 'Maharashtra', 'India', 17.660500, 75.914500, 455, 23000, 740, 1200, 0, NULL, 54.0),
('SOL-LOC-034', 'Murarji Peth Wholesale Grocery Market', 'Commercial', 'Solapur', 'Maharashtra', 'India', 17.663500, 75.905500, 456, 25000, 810, 1000, 0, NULL, 56.0),
('SOL-LOC-035', 'Old Poona Naka Commercial Center', 'Commercial', 'Solapur', 'Maharashtra', 'India', 17.679000, 75.898000, 458, 19500, 680, 1600, 0, NULL, 46.0),
('SOL-LOC-036', 'Chhatrapati Shivaji Maharaj Chowk Mall', 'Commercial', 'Solapur', 'Maharashtra', 'India', 17.664000, 75.909000, 455, 24000, 710, 1100, 0, NULL, 53.0),
('SOL-LOC-037', 'Pangul Galli Jewelry & Retail Cluster', 'Commercial', 'Solapur', 'Maharashtra', 'India', 17.666500, 75.908500, 456, 27000, 860, 1150, 0, NULL, 57.0),
('SOL-LOC-038', 'Budhwar Peth Vegetable & Fruit Mandi', 'Commercial', 'Solapur', 'Maharashtra', 'India', 17.663000, 75.916000, 454, 28000, 780, 1180, 0, NULL, 62.0),
('SOL-LOC-039', 'Vijapur Road Big Bazaar Complex', 'Commercial', 'Solapur', 'Maharashtra', 'India', 17.630500, 75.889500, 464, 17500, 380, 3000, 1, 'Shade Structure', 40.0),
('SOL-LOC-040', 'Jule Solapur Commercial Complex', 'Commercial', 'Solapur', 'Maharashtra', 'India', 17.635000, 75.897500, 462, 18500, 310, 2700, 1, 'Trees', 42.0),
('SOL-LOC-041', 'Hotgi Road Trade Tower Strip', 'Commercial', 'Solapur', 'Maharashtra', 'India', 17.641000, 75.915000, 458, 16000, 520, 2100, 0, NULL, 44.0),
('SOL-LOC-042', 'Akkalkot Road Agro Market Yard', 'Commercial', 'Solapur', 'Maharashtra', 'India', 17.653000, 75.932000, 452, 15000, 640, 1700, 0, NULL, 51.0),
('SOL-LOC-043', 'MIDC Chincholi Heavy Fabrications Sector A', 'Industrial', 'Solapur', 'Maharashtra', 'India', 17.708000, 75.955000, 464, 2800, 1800, 4800, 0, NULL, 45.0),
('SOL-LOC-044', 'MIDC Chincholi Textile Dyeing Sector B', 'Industrial', 'Solapur', 'Maharashtra', 'India', 17.712000, 75.962000, 465, 3100, 1950, 5200, 0, NULL, 48.0),
('SOL-LOC-045', 'MIDC Akkalkot Road Textile Processing Unit', 'Industrial', 'Solapur', 'Maharashtra', 'India', 17.646000, 75.945000, 450, 4200, 1400, 2200, 0, NULL, 52.0),
('SOL-LOC-046', 'MIDC Akkalkot Road Garment Cluster', 'Industrial', 'Solapur', 'Maharashtra', 'India', 17.641000, 75.949000, 449, 4500, 1550, 2400, 0, NULL, 50.0),
('SOL-LOC-047', 'Hotgi Road Industrial Area Rolling Mills', 'Industrial', 'Solapur', 'Maharashtra', 'India', 17.632000, 75.922000, 455, 3800, 1200, 2600, 0, NULL, 47.0),
('SOL-LOC-048', 'Solapur Spinning Mill Industrial Zone', 'Industrial', 'Solapur', 'Maharashtra', 'India', 17.649000, 75.939000, 451, 4600, 1300, 1800, 0, NULL, 53.0),
('SOL-LOC-049', 'Laxmi Cooperative Industrial Estate', 'Industrial', 'Solapur', 'Maharashtra', 'India', 17.658000, 75.942000, 452, 5100, 1150, 1500, 0, NULL, 55.0),
('SOL-LOC-050', 'Old Bidi Works Industrial Sheds', 'Industrial', 'Solapur', 'Maharashtra', 'India', 17.661000, 75.928000, 453, 5800, 950, 1300, 0, NULL, 64.0),
('SOL-LOC-051', 'Degaon Industrial Scrap Yard', 'Industrial', 'Solapur', 'Maharashtra', 'India', 17.629000, 75.854000, 471, 2400, 1600, 3100, 0, NULL, 42.0),
('SOL-LOC-052', 'Kumtha Naka Engineering Works', 'Industrial', 'Solapur', 'Maharashtra', 'India', 17.638000, 75.931000, 452, 4900, 1100, 1900, 0, NULL, 54.0),
('SOL-LOC-053', 'Chincholi Agro Processing Plant', 'Industrial', 'Solapur', 'Maharashtra', 'India', 17.702000, 75.948000, 462, 3300, 1650, 4200, 0, NULL, 43.0),
('SOL-LOC-054', 'Bale Railway Siding Heavy Freight Depot', 'Industrial', 'Solapur', 'Maharashtra', 'India', 17.711000, 75.869000, 467, 2100, 1750, 3900, 0, NULL, 39.0),
('SOL-LOC-055', 'Saat Rasta Traffic Rotary Junction', 'Road', 'Solapur', 'Maharashtra', 'India', 17.651500, 75.904000, 459, 12000, 420, 1850, 0, NULL, 44.0),
('SOL-LOC-056', 'Ashok Chowk Signal Intersection', 'Road', 'Solapur', 'Maharashtra', 'India', 17.658000, 75.918000, 455, 15000, 560, 1300, 0, NULL, 52.0),
('SOL-LOC-057', 'Old Poona Naka Flyover Corridor', 'Road', 'Solapur', 'Maharashtra', 'India', 17.678000, 75.897000, 458, 14000, 620, 1650, 0, NULL, 43.0),
('SOL-LOC-058', 'Pune-Solapur Highway Junction (NH 65)', 'Road', 'Solapur', 'Maharashtra', 'India', 17.689000, 75.882000, 463, 8500, 780, 2500, 0, NULL, 36.0),
('SOL-LOC-059', 'Hyderabad Road Ring Intersection', 'Road', 'Solapur', 'Maharashtra', 'India', 17.672000, 75.938000, 452, 9200, 850, 2100, 0, NULL, 41.0),
('SOL-LOC-060', 'Bijapur Road Toll Tollway Corridor', 'Road', 'Solapur', 'Maharashtra', 'India', 17.612000, 75.871000, 469, 7200, 920, 4100, 0, NULL, 34.0),
('SOL-LOC-061', 'Samrat Chowk Arterial Crossing', 'Road', 'Solapur', 'Maharashtra', 'India', 17.661000, 75.913500, 455, 16500, 690, 1150, 0, NULL, 50.0),
('SOL-LOC-062', 'Hotgi Road Railway Overbridge', 'Road', 'Solapur', 'Maharashtra', 'India', 17.644000, 75.918000, 456, 11500, 510, 1900, 0, NULL, 42.0),
('SOL-LOC-063', 'Kumtha Naka Traffic Roundabout', 'Road', 'Solapur', 'Maharashtra', 'India', 17.642000, 75.927000, 453, 13500, 480, 1550, 0, NULL, 47.0),
('SOL-LOC-064', 'Degaon Naka Ring Road Segment', 'Road', 'Solapur', 'Maharashtra', 'India', 17.631000, 75.868000, 468, 8000, 650, 2800, 0, NULL, 38.0),
('SOL-LOC-065', 'Shelgi Naka Traffic Interchange', 'Road', 'Solapur', 'Maharashtra', 'India', 17.689000, 75.922000, 457, 10500, 410, 1800, 0, NULL, 40.0),
('SOL-LOC-066', 'Akkalkot Naka Commercial Junction', 'Road', 'Solapur', 'Maharashtra', 'India', 17.655000, 75.935000, 452, 14000, 620, 1450, 0, NULL, 49.0),
('SOL-LOC-067', 'Kegaon Bypass Highway Link', 'Road', 'Solapur', 'Maharashtra', 'India', 17.696000, 75.845000, 474, 6500, 980, 4200, 0, NULL, 30.0),
('SOL-LOC-068', 'Railway Station Approach Boulevard', 'Road', 'Solapur', 'Maharashtra', 'India', 17.671500, 75.918500, 453, 18000, 590, 1100, 1, 'Trees', 48.0),
('SOL-LOC-069', 'Hutatma Smarak Municipal Memorial Garden', 'Park', 'Solapur', 'Maharashtra', 'India', 17.657000, 75.908000, 457, 1200, 0, 750, 1, 'Park', 25.0),
('SOL-LOC-070', 'Smruti Udyan Botanical Park', 'Park', 'Solapur', 'Maharashtra', 'India', 17.649000, 75.901000, 459, 950, 0, 1600, 1, 'Park', 22.0),
('SOL-LOC-071', 'Indira Gandhi Stadium Green Belt', 'Park', 'Solapur', 'Maharashtra', 'India', 17.654000, 75.911000, 456, 1800, 0, 950, 1, 'Park', 28.0),
('SOL-LOC-072', 'Shelgi Forest Department Nursery', 'Park', 'Solapur', 'Maharashtra', 'India', 17.701000, 75.922000, 460, 400, 0, 2400, 1, 'Park', 18.0),
('SOL-LOC-073', 'Sambhaji Lake Promenade Garden', 'Park', 'Solapur', 'Maharashtra', 'India', 17.638000, 75.882000, 464, 1100, 0, 120, 1, 'Park', 24.0),
('SOL-LOC-074', 'Siddheshwar Lake Waterfront Garden', 'Park', 'Solapur', 'Maharashtra', 'India', 17.664500, 75.911500, 454, 1600, 0, 80, 1, 'Park', 26.0),
('SOL-LOC-075', 'Police Grounds Ecological Pocket', 'Park', 'Solapur', 'Maharashtra', 'India', 17.662000, 75.900000, 458, 800, 0, 1400, 1, 'Park', 25.0),
('SOL-LOC-076', 'Jule Solapur Central Children''s Park', 'Park', 'Solapur', 'Maharashtra', 'India', 17.634000, 75.899000, 461, 2100, 0, 2600, 1, 'Park', 30.0),
('SOL-LOC-077', 'Degaon Community Woodland Park', 'Park', 'Solapur', 'Maharashtra', 'India', 17.628000, 75.866000, 469, 650, 0, 2700, 1, 'Park', 23.0),
('SOL-LOC-078', 'Old Solapur Fort Heritage Lawn', 'Park', 'Solapur', 'Maharashtra', 'India', 17.665500, 75.909500, 455, 1400, 0, 250, 1, 'Park', 27.0),
('SOL-LOC-079', 'Solapur University Campus Academic Zone', 'Educational', 'Solapur', 'Maharashtra', 'India', 17.682000, 75.842000, 475, 4200, 120, 3900, 1, 'Trees', 22.0),
('SOL-LOC-080', 'Walchand Institute of Technology Campus', 'Educational', 'Solapur', 'Maharashtra', 'India', 17.671000, 75.911000, 455, 7500, 240, 1150, 1, 'Trees', 31.0),
('SOL-LOC-081', 'Dayanand College Campus Enclave', 'Educational', 'Solapur', 'Maharashtra', 'India', 17.661000, 75.918000, 455, 6800, 210, 1200, 1, 'Trees', 33.0),
('SOL-LOC-082', 'Government Polytechnic Solapur Campus', 'Educational', 'Solapur', 'Maharashtra', 'India', 17.653000, 75.907000, 458, 5900, 260, 1500, 1, 'Trees', 29.0),
('SOL-LOC-083', 'Dr. Vaishampayan Memorial Govt Medical College', 'Educational', 'Solapur', 'Maharashtra', 'India', 17.668500, 75.916000, 454, 8800, 310, 1050, 1, 'Trees', 46.0),
('SOL-LOC-084', 'Sangameshwar College Historic Quadrangle', 'Educational', 'Solapur', 'Maharashtra', 'India', 17.673000, 75.909000, 456, 6200, 280, 1250, 1, 'Trees', 32.0),
('SOL-LOC-085', 'DAV Velvet Lawn School Campus', 'Educational', 'Solapur', 'Maharashtra', 'India', 17.640000, 75.892000, 463, 4800, 220, 2600, 1, 'Trees', 28.0),
('SOL-LOC-086', 'North Maharashtra Agricultural School Farm', 'Educational', 'Solapur', 'Maharashtra', 'India', 17.705000, 75.905000, 462, 1800, 80, 3100, 1, 'Trees', 20.0),
('SOL-LOC-087', 'Solapur Central Railway Station Terminal', 'Transport', 'Solapur', 'Maharashtra', 'India', 17.673500, 75.916500, 453, 14500, 710, 1250, 1, 'Shade Structure', 58.0),
('SOL-LOC-088', 'MSRTC Central Bus Stand (CBS) Concourse', 'Transport', 'Solapur', 'Maharashtra', 'India', 17.669000, 75.902000, 457, 16800, 640, 1450, 1, 'Shade Structure', 62.0),
('SOL-LOC-089', 'Old Bus Stand Regional Depot', 'Transport', 'Solapur', 'Maharashtra', 'India', 17.662500, 75.910500, 455, 15200, 680, 1100, 0, NULL, 60.0),
('SOL-LOC-090', 'Solapur Goods Railway Yard Marshalling Area', 'Transport', 'Solapur', 'Maharashtra', 'India', 17.679000, 75.925000, 452, 5400, 1100, 1600, 0, NULL, 46.0),
('SOL-LOC-091', 'Solapur Airport Hotgi Road Runway Apron', 'Transport', 'Solapur', 'Maharashtra', 'India', 17.627000, 75.934000, 457, 1200, 1450, 2900, 0, NULL, 22.0),
('SOL-LOC-092', 'Truck Transport Nagar Logistics Depot', 'Transport', 'Solapur', 'Maharashtra', 'India', 17.695000, 75.892000, 461, 6200, 1250, 2400, 0, NULL, 44.0),
('SOL-LOC-093', 'Siddheshwar Lake Waterfront & Temple Moat', 'Waterbody', 'Solapur', 'Maharashtra', 'India', 17.664000, 75.911000, 453, 3500, 50, 0, 1, 'Water Feature', 30.0),
('SOL-LOC-094', 'Kambar Talav Freshwater Wetland Basin', 'Waterbody', 'Solapur', 'Maharashtra', 'India', 17.645000, 75.910000, 454, 2100, 60, 0, 1, 'Water Feature', 25.0),
('SOL-LOC-095', 'Hipparga Lake (Ekruk Tank) Embankment Shore', 'Waterbody', 'Solapur', 'Maharashtra', 'India', 17.722000, 75.905000, 456, 850, 80, 0, 1, 'Water Feature', 18.0),
('SOL-LOC-096', 'Sambhaji Lake Perimeter Edge', 'Waterbody', 'Solapur', 'Maharashtra', 'India', 17.637500, 75.881500, 463, 2800, 70, 0, 1, 'Water Feature', 26.0),
('SOL-LOC-097', 'Shelgi Peripheral Scrubland Outskirts', 'Open Land', 'Solapur', 'Maharashtra', 'India', 17.708000, 75.938000, 463, 450, 850, 2800, 0, NULL, 18.0),
('SOL-LOC-098', 'Degaon Barren Ridge Fallow Scrub', 'Open Land', 'Solapur', 'Maharashtra', 'India', 17.618000, 75.848000, 476, 320, 980, 3600, 0, NULL, 16.0),
('SOL-LOC-099', 'Bale Northern Semi-Arid Fallow Patch', 'Open Land', 'Solapur', 'Maharashtra', 'India', 17.716000, 75.882000, 468, 380, 1100, 3800, 0, NULL, 17.0),
('SOL-LOC-100', 'Kegaon Western Open Grassland Buffer', 'Open Land', 'Solapur', 'Maharashtra', 'India', 17.691000, 75.836000, 477, 280, 1200, 4200, 0, NULL, 15.0);

COMMIT;

-- ============================================================================
-- PART 2: COMPLETE LAND COVER BASELINE INSERTION (ALL 100 LOCATIONS)
-- ============================================================================
INSERT INTO land_cover (
    location_id, zone_type, base_vegetation_cover_pct,
    base_impervious_surface_pct, base_building_density_index,
    base_road_density_km_per_km2, base_tree_canopy_cover_pct,
    surface_albedo
) VALUES
('SOL-LOC-001', 'Residential', 25.7, 62.0, 0.68, 14.5, 16.8, 0.18),
('SOL-LOC-002', 'Residential', 23.1, 66.0, 0.72, 16.0, 14.7, 0.17),
('SOL-LOC-003', 'Residential', 12.6, 82.0, 0.88, 21.0, 6.8, 0.14),
('SOL-LOC-004', 'Residential', 11.0, 84.0, 0.90, 22.5, 5.3, 0.14),
('SOL-LOC-005', 'Residential', 13.7, 80.0, 0.86, 19.5, 7.3, 0.15),
('SOL-LOC-006', 'Residential', 15.8, 76.0, 0.82, 18.0, 9.4, 0.16),
('SOL-LOC-007', 'Residential', 27.3, 58.0, 0.62, 12.5, 18.9, 0.19),
('SOL-LOC-008', 'Residential', 14.7, 79.0, 0.84, 19.0, 8.4, 0.15),
('SOL-LOC-009', 'Residential', 29.4, 55.0, 0.60, 13.0, 21.0, 0.19),
('SOL-LOC-010', 'Residential', 28.4, 56.0, 0.58, 12.0, 20.0, 0.19),
('SOL-LOC-011', 'Residential', 18.9, 72.0, 0.76, 16.5, 11.5, 0.16),
('SOL-LOC-012', 'Residential', 26.3, 58.0, 0.54, 11.0, 17.3, 0.20),
('SOL-LOC-013', 'Residential', 27.8, 57.0, 0.56, 11.5, 17.8, 0.19),
('SOL-LOC-014', 'Residential', 24.7, 63.0, 0.65, 13.5, 15.8, 0.18),
('SOL-LOC-015', 'Residential', 25.2, 61.0, 0.63, 12.5, 16.8, 0.18),
('SOL-LOC-016', 'Residential', 30.5, 52.0, 0.52, 10.5, 22.1, 0.20),
('SOL-LOC-017', 'Residential', 17.3, 75.0, 0.79, 17.0, 10.5, 0.16),
('SOL-LOC-018', 'Residential', 32.6, 49.0, 0.50, 10.0, 24.2, 0.21),
('SOL-LOC-019', 'Residential', 23.6, 65.0, 0.70, 15.0, 15.2, 0.17),
('SOL-LOC-020', 'Residential', 16.3, 77.0, 0.81, 18.0, 10.0, 0.15),
('SOL-LOC-021', 'Residential', 20.0, 71.0, 0.74, 15.5, 12.6, 0.17),
('SOL-LOC-022', 'Residential', 8.9, 87.0, 0.92, 23.0, 4.2, 0.13),
('SOL-LOC-023', 'Residential', 22.1, 67.0, 0.71, 14.0, 14.2, 0.17),
('SOL-LOC-024', 'Residential', 11.5, 83.0, 0.89, 21.5, 5.8, 0.14),
('SOL-LOC-025', 'Residential', 26.8, 60.0, 0.64, 13.5, 18.4, 0.18),
('SOL-LOC-026', 'Residential', 25.7, 62.0, 0.66, 13.0, 17.3, 0.18),
('SOL-LOC-027', 'Residential', 24.2, 64.0, 0.67, 14.0, 16.3, 0.18),
('SOL-LOC-028', 'Residential', 31.5, 52.0, 0.53, 11.0, 23.1, 0.20),
('SOL-LOC-029', 'Commercial', 5.3, 92.0, 0.94, 24.0, 2.6, 0.14),
('SOL-LOC-030', 'Commercial', 9.4, 86.0, 0.89, 26.0, 6.3, 0.15),
('SOL-LOC-031', 'Commercial', 4.7, 93.0, 0.95, 23.5, 2.1, 0.14),
('SOL-LOC-032', 'Commercial', 7.3, 89.0, 0.91, 25.0, 4.2, 0.14),
('SOL-LOC-033', 'Commercial', 6.8, 90.0, 0.92, 24.5, 3.7, 0.14),
('SOL-LOC-034', 'Commercial', 5.8, 91.0, 0.93, 23.0, 3.2, 0.14),
('SOL-LOC-035', 'Commercial', 8.4, 88.0, 0.88, 25.5, 5.3, 0.15),
('SOL-LOC-036', 'Commercial', 6.3, 91.0, 0.93, 24.0, 3.2, 0.14),
('SOL-LOC-037', 'Commercial', 4.2, 94.0, 0.96, 22.0, 2.1, 0.13),
('SOL-LOC-038', 'Commercial', 5.3, 92.0, 0.94, 23.0, 2.6, 0.14),
('SOL-LOC-039', 'Commercial', 12.6, 82.0, 0.85, 22.0, 8.4, 0.16),
('SOL-LOC-040', 'Commercial', 11.5, 84.0, 0.86, 23.0, 7.9, 0.16),
('SOL-LOC-041', 'Commercial', 10.5, 85.0, 0.87, 24.0, 6.8, 0.16),
('SOL-LOC-042', 'Commercial', 8.9, 87.0, 0.88, 21.0, 5.3, 0.15),
('SOL-LOC-043', 'Industrial', 3.7, 94.0, 0.92, 18.0, 1.6, 0.11),
('SOL-LOC-044', 'Industrial', 3.2, 95.0, 0.93, 17.5, 1.0, 0.10),
('SOL-LOC-045', 'Industrial', 4.2, 92.0, 0.90, 19.0, 2.1, 0.12),
('SOL-LOC-046', 'Industrial', 4.7, 91.0, 0.89, 18.5, 2.6, 0.12),
('SOL-LOC-047', 'Industrial', 3.7, 93.0, 0.91, 19.5, 1.6, 0.11),
('SOL-LOC-048', 'Industrial', 4.2, 92.0, 0.90, 18.0, 2.1, 0.12),
('SOL-LOC-049', 'Industrial', 4.7, 91.0, 0.89, 19.0, 2.6, 0.12),
('SOL-LOC-050', 'Industrial', 5.3, 89.0, 0.87, 18.0, 3.2, 0.13),
('SOL-LOC-051', 'Industrial', 4.2, 90.0, 0.88, 16.0, 2.1, 0.13),
('SOL-LOC-052', 'Industrial', 5.3, 89.0, 0.87, 18.5, 3.2, 0.13),
('SOL-LOC-053', 'Industrial', 5.8, 88.0, 0.86, 17.0, 3.7, 0.14),
('SOL-LOC-054', 'Industrial', 3.2, 93.0, 0.90, 16.5, 1.6, 0.11),
('SOL-LOC-055', 'Road', 6.3, 92.0, 0.72, 28.5, 3.2, 0.09),
('SOL-LOC-056', 'Road', 5.8, 93.0, 0.75, 29.0, 2.6, 0.09),
('SOL-LOC-057', 'Road', 5.3, 94.0, 0.74, 30.0, 2.1, 0.08),
('SOL-LOC-058', 'Road', 4.2, 95.0, 0.65, 32.0, 1.6, 0.08),
('SOL-LOC-059', 'Road', 4.7, 94.0, 0.68, 31.0, 2.1, 0.08),
('SOL-LOC-060', 'Road', 5.3, 93.0, 0.62, 28.0, 2.6, 0.09),
('SOL-LOC-061', 'Road', 5.8, 93.0, 0.76, 28.5, 2.6, 0.09),
('SOL-LOC-062', 'Road', 4.2, 95.0, 0.70, 29.5, 1.6, 0.08),
('SOL-LOC-063', 'Road', 6.3, 92.0, 0.73, 27.5, 3.2, 0.09),
('SOL-LOC-064', 'Road', 6.8, 91.0, 0.64, 26.0, 3.7, 0.09),
('SOL-LOC-065', 'Road', 7.3, 90.0, 0.69, 27.0, 4.2, 0.10),
('SOL-LOC-066', 'Road', 5.8, 93.0, 0.74, 28.0, 2.6, 0.09),
('SOL-LOC-067', 'Road', 4.2, 94.0, 0.58, 30.0, 2.1, 0.08),
('SOL-LOC-068', 'Road', 7.9, 90.0, 0.78, 29.0, 4.7, 0.10),
('SOL-LOC-069', 'Park', 81.1, 15.0, 0.12, 5.0, 61.0, 0.20),
('SOL-LOC-070', 'Park', 83.6, 12.0, 0.10, 4.5, 68.3, 0.21),
('SOL-LOC-071', 'Park', 71.5, 22.0, 0.18, 6.0, 50.4, 0.19),
('SOL-LOC-072', 'Park', 86.4, 8.0, 0.08, 3.5, 74.0, 0.22),
('SOL-LOC-073', 'Park', 78.8, 18.0, 0.14, 5.5, 56.7, 0.20),
('SOL-LOC-074', 'Park', 75.6, 20.0, 0.15, 5.0, 54.6, 0.20),
('SOL-LOC-075', 'Park', 73.6, 19.0, 0.16, 5.5, 52.5, 0.19),
('SOL-LOC-076', 'Park', 68.3, 25.0, 0.20, 6.5, 47.3, 0.19),
('SOL-LOC-077', 'Park', 81.7, 14.0, 0.11, 4.0, 63.0, 0.21),
('SOL-LOC-078', 'Park', 77.8, 18.0, 0.14, 5.0, 57.8, 0.20),
('SOL-LOC-079', 'Educational', 50.4, 38.0, 0.38, 8.5, 35.7, 0.21),
('SOL-LOC-080', 'Educational', 33.6, 56.0, 0.62, 12.0, 23.1, 0.19),
('SOL-LOC-081', 'Educational', 36.8, 52.0, 0.58, 11.0, 26.3, 0.19),
('SOL-LOC-082', 'Educational', 39.9, 49.0, 0.54, 10.5, 29.4, 0.20),
('SOL-LOC-083', 'Educational', 29.4, 62.0, 0.68, 14.0, 20.0, 0.18),
('SOL-LOC-084', 'Educational', 37.8, 51.0, 0.56, 11.5, 27.3, 0.19),
('SOL-LOC-085', 'Educational', 44.1, 45.0, 0.48, 9.5, 31.5, 0.20),
('SOL-LOC-086', 'Educational', 65.1, 24.0, 0.26, 6.0, 47.3, 0.22),
('SOL-LOC-087', 'Transport', 6.3, 91.0, 0.88, 26.0, 3.2, 0.12),
('SOL-LOC-088', 'Transport', 5.3, 93.0, 0.89, 27.5, 2.6, 0.11),
('SOL-LOC-089', 'Transport', 6.8, 92.0, 0.87, 26.5, 3.7, 0.12),
('SOL-LOC-090', 'Transport', 4.2, 93.0, 0.84, 24.0, 2.1, 0.11),
('SOL-LOC-091', 'Transport', 14.7, 82.0, 0.42, 15.0, 4.2, 0.16),
('SOL-LOC-092', 'Transport', 3.7, 94.0, 0.82, 22.5, 1.6, 0.11),
('SOL-LOC-093', 'Waterbody', 39.9, 14.0, 0.12, 6.0, 29.4, 0.08),
('SOL-LOC-094', 'Waterbody', 47.3, 11.0, 0.10, 5.0, 33.6, 0.07),
('SOL-LOC-095', 'Waterbody', 54.6, 8.0, 0.08, 4.0, 37.8, 0.06),
('SOL-LOC-096', 'Waterbody', 43.1, 12.0, 0.11, 5.5, 31.5, 0.07),
('SOL-LOC-097', 'Open Land', 16.8, 18.0, 0.10, 4.5, 3.7, 0.26),
('SOL-LOC-098', 'Open Land', 14.7, 16.0, 0.08, 4.0, 2.6, 0.27),
('SOL-LOC-099', 'Open Land', 15.8, 17.0, 0.09, 4.2, 3.2, 0.26),
('SOL-LOC-100', 'Open Land', 18.9, 14.0, 0.07, 3.8, 4.2, 0.25);

COMMIT;

-- ============================================================================
-- PART 3: COMPLETE FACT TABLES POPULATION (150,000 OBSERVATION RECORDS)
-- METHOD A: HIGH-SPEED NATIVE MYSQL LOAD DATA LOCAL INFILE
-- Note: Adjust relative path to dataset/ directory based on execution context.
-- ============================================================================

-- 3.1: weather_observations (150,000 Records)
LOAD DATA LOCAL INFILE 'dataset/weather_observations.csv'
INTO TABLE weather_observations
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(record_id, location_id, observation_datetime, observation_date, year, month, day, season, 
 air_temperature_c, max_air_temperature_c, min_air_temperature_c, relative_humidity_pct, 
 wind_speed_mps, wind_direction_deg, solar_radiation_w_m2, precipitation_mm, cloud_cover_pct, atmospheric_pressure_hpa);
COMMIT;

-- 3.2: surface_observations (150,000 Records)
LOAD DATA LOCAL INFILE 'dataset/surface_observations.csv'
INTO TABLE surface_observations
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(record_id, location_id, observation_datetime, land_surface_temperature_c, surface_temperature_anomaly_c, 
 ndvi, ndbi, ndwi, vegetation_cover_pct, impervious_surface_pct, building_density_index, 
 road_density_km_per_km2, tree_canopy_cover_pct, shade_availability_pct, surface_albedo);
COMMIT;

-- 3.3: heat_assessments (150,000 Records)
LOAD DATA LOCAL INFILE 'dataset/heat_assessments.csv'
INTO TABLE heat_assessments
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(record_id, location_id, observation_datetime, urban_heat_island_intensity_c, pedestrian_activity_index, 
 traffic_intensity_index, built_up_intensity_index, heat_exposure_index, vulnerable_population_index, heat_risk_category);
COMMIT;

-- 3.4: interventions (150,000 Records)
LOAD DATA LOCAL INFILE 'dataset/interventions.csv'
INTO TABLE interventions
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(record_id, location_id, observation_datetime, shade_gap_index, green_cover_deficit_pct, 
 cooling_priority_score, recommended_intervention, estimated_cooling_potential_c);
COMMIT;

-- ============================================================================
-- METHOD B: STAGING TABLE INGESTION & NORMALIZATION PIPELINE
-- If importing the raw unnormalized 57-column master CSV directly into MySQL:
-- ============================================================================
-- Step B.1: Load raw master into staging table
-- LOAD DATA LOCAL INFILE 'dataset/Heat Shield Master Dataset.csv'
-- INTO TABLE heatshield_master
-- FIELDS TERMINATED BY ',' ENCLOSED BY '"' LINES TERMINATED BY '\n' IGNORE 1 ROWS;

-- Step B.2: Populate Normalized Fact Tables from Staging Table
-- INSERT IGNORE INTO weather_observations (
--     record_id, location_id, observation_datetime, observation_date,
--     year, month, day, season, air_temperature_c, max_air_temperature_c,
--     min_air_temperature_c, relative_humidity_pct, wind_speed_mps,
--     wind_direction_deg, solar_radiation_w_m2, precipitation_mm,
--     cloud_cover_pct, atmospheric_pressure_hpa
-- )
-- SELECT record_id, location_id, observation_datetime, observation_date,
--     year, month, day, season, air_temperature_c, max_air_temperature_c,
--     min_air_temperature_c, relative_humidity_pct, wind_speed_mps,
--     wind_direction_deg, solar_radiation_w_m2, precipitation_mm,
--     cloud_cover_pct, atmospheric_pressure_hpa
-- FROM heatshield_master;

-- ============================================================================
-- METHOD C: AUTOMATED PYTHON BATCH INGESTION (RECOMMENDED FOR WINDOWS WORKBENCH)
-- Run in your Windows PowerShell terminal:
--     python scripts/import_dataset.py
-- This executes chunked batch inserts (5,000 rows/batch) bypassing all
-- local_infile MySQL server permission or path restrictions.
-- ============================================================================

SET FOREIGN_KEY_CHECKS = 1;
