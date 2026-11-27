# HeatShield: Windows & MySQL Step-by-Step Execution Guide

**Course:** Database Management Systems (SC2110) | Total Marks: 20  
**Academic Institution:** MIT Vishwaprayag University (MIT-VPU), Solapur  
**Team:** TF-141 | Backend & Database: Bhavin Shankur (SCFU425014)  
**Target Environment:** Windows 10 / 11, MySQL 8.0+ / 9.x, Python 3.10+

---

## 1. Quick Overview

This guide provides end-to-end instructions for deploying, populating, querying, and auditing the HeatShield database on a local Windows machine. 

You can execute the project using either:
- **Method 1 (Recommended):** The automated Python pipeline (`scripts/import_dataset.py`), which loads the entire 150,000-record dataset into MySQL with zero configuration headaches.
- **Method 2:** The interactive **MySQL Workbench** GUI.
- **Method 3:** The native **MySQL Command Line Client (CLI)**.

---

## 2. Prerequisites & Environment Setup

1. **MySQL Server 8.0+ / 9.x:** Verify MySQL is running on your system.  
   Open Windows PowerShell and check:
   ```powershell
   Get-Service -Name *mysql*
   ```
   *If the status is 'Stopped', start it with:*
   ```powershell
   Start-Service MySQL97    # Replace MySQL97 with your service name (e.g. MySQL80)
   ```

2. **Python 3.10+ Environment:**  
   Ensure required Python packages (`pandas`, `pymysql`) are installed:
   ```powershell
   python -m pip install pandas pymysql
   ```

3. **Navigate to the Project Directory:**
   ```powershell
   cd "F:\MIT VishwaPrayag University\3 - Semester\FSD - DBMS - EDADV Combined Project - TF-141\DBMS Presentation"
   ```

---

## 3. Recommended Push-Button Execution (Automated)

### Step 1: Validate Normalized CSV Datasets
Before loading into MySQL, run the validation script to verify row counts, primary key uniqueness, foreign key integrity, and zero illegal nulls:
```powershell
python scripts/validate_dataset.py
```
*Expected Output:* `>>> AUDIT PASSED: ALL INTEGRITY & NORMALIZATION CONSTRAINTS SATISFIED! <<<`

---

### Step 2: Deploy Schema and Populate All 150,000 Records
Run the automated importer. It connects to MySQL, drops and creates the database `heatshield_db`, executes `schema.sql`, and batch-inserts all 6 normalized tables:
```powershell
python scripts/import_dataset.py --user root --password "your_mysql_password"
```
*(If you do not pass `--password`, the script will prompt you securely).*

**What this script does:**
1. Connects to `localhost:3306`.
2. Executes `schema.sql` (creating `heatshield_db` and all 6 InnoDB tables).
3. Inserts all 100 rows into `locations`.
4. Inserts all 100 rows into `land_cover`.
5. Inserts 150,000 rows into `weather_observations` (batches of 5,000).
6. Inserts 150,000 rows into `surface_observations`.
7. Inserts 150,000 rows into `heat_assessments`.
8. Inserts 150,000 rows into `interventions`.
9. Verifies imported row counts against expected benchmarks.

---

## 4. Manual Execution via MySQL Command Line Client (CLI)

### Step 1: Launch MySQL CLI with Local Infile Enabled
Because MySQL restricts file loading by default, always start the CLI with `--local-infile=1`:
```powershell
& "C:\Program Files\MySQL\MySQL Server 9.7\bin\mysql.exe" -u root -p --local-infile=1
```
*(Enter your MySQL root password when prompted).*

### Step 2: Enable Local Infile in Current Session
Once inside the MySQL prompt:
```sql
SET GLOBAL local_infile = 1;
```

### Step 3: Deploy the Relational Schema
Execute `schema.sql` to create `heatshield_db` and the 6 tables:
```sql
SOURCE F:/MIT VishwaPrayag University/3 - Semester/FSD - DBMS - EDADV Combined Project - TF-141/DBMS Presentation/schema.sql;
```
*(Note: Use forward slashes `/` in MySQL file paths).*

### Step 4: Populate Data via `data.sql`
```sql
SOURCE F:/MIT VishwaPrayag University/3 - Semester/FSD - DBMS - EDADV Combined Project - TF-141/DBMS Presentation/data.sql;
```

### Step 5: Execute Post-Import Verification
Verify table row counts, foreign key integrity, and constraint adherence:
```sql
SOURCE F:/MIT VishwaPrayag University/3 - Semester/FSD - DBMS - EDADV Combined Project - TF-141/DBMS Presentation/verification.sql;
```
*Expected Output:* Every test row should display `PASS` in the `status` column.

### Step 6: Run Demonstration Queries
Run the curated queries for instructor presentation:
```sql
SOURCE F:/MIT VishwaPrayag University/3 - Semester/FSD - DBMS - EDADV Combined Project - TF-141/DBMS Presentation/queries.sql;
```

---

## 5. Execution via MySQL Workbench GUI

1. **Open MySQL Workbench** and connect to your local MySQL instance (`root@localhost:3306`).
2. **Open Schema Script:**
   - Go to `File` > `Open SQL Script...`
   - Select `DBMS Presentation/schema.sql`.
   - Click the **Execute (Lightning Bolt)** icon.
   - Refresh the Schema Navigator on the left to view `heatshield_db` and its 6 tables.
3. **Load Data:**
   - Open a terminal and run `python scripts/import_dataset.py`, OR
   - Open `DBMS Presentation/data.sql` in Workbench and click Execute.
4. **Run Verification:**
   - Open `DBMS Presentation/verification.sql` in Workbench and execute.
   - Check the Result Grid to confirm all audits output `PASS`.
5. **Run Demonstration Queries:**
   - Open `DBMS Presentation/queries.sql`.
   - Highlight individual queries (e.g., Query 9, Query 13, Query 19, Query 28) and execute with `Ctrl + Enter` to display tabular results and charts during viva!

---

## 6. Troubleshooting Common Windows & MySQL Issues

### Error 1: `ERROR 1045 (28000): Access denied for user 'root'@'localhost'`
- **Cause:** Incorrect MySQL root password.
- **Solution:** Verify the password entered during installation. If forgotten, reset the root password via MySQL Installer or start `mysqld` with `--skip-grant-tables`.

### Error 2: `ERROR 2068 (HY000): LOAD DATA LOCAL INFILE file request rejected due to restrictions on client/server`
- **Cause:** MySQL security policy disables local infile imports by default.
- **Solution:** 
  1. In MySQL CLI, run: `SET GLOBAL local_infile = 1;`
  2. Launch MySQL CLI with: `mysql -u root -p --local-infile=1`
  3. Alternatively, use `python scripts/import_dataset.py`, which uses parameterized chunked inserts and is immune to this restriction!

### Error 3: `ERROR 1146 (42S02): Table 'heatshield_db.locations' doesn't exist`
- **Cause:** Script was executed without selecting the database.
- **Solution:** Ensure `USE heatshield_db;` is executed before any query or table manipulation.

### Error 4: `ERROR 1452 (23000): Cannot add or update a child row: a foreign key constraint fails`
- **Cause:** Tables were loaded out of order.
- **Solution:** Always load parent tables before child tables:
  1. `locations` (Parent Dimension)
  2. `land_cover` (Child Dimension)
  3. `weather_observations` (Parent Fact)
  4. `surface_observations`, `heat_assessments`, `interventions` (Child Facts)
  The `import_dataset.py` script automatically enforces this exact sequence.

### Error 5: Windows Path Slashes in SQL `SOURCE` Command
- **Cause:** MySQL treats backslashes `\` as escape characters.
- **Solution:** In MySQL CLI, always replace Windows backslashes `\` with forward slashes `/`:
  - Incorrect: `SOURCE C:\HeatShield\schema.sql;`
  - Correct: `SOURCE C:/HeatShield/schema.sql;`
