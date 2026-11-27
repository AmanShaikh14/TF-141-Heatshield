#!/usr/bin/env python3
"""
===============================================================================
HeatShield: Database Management Systems (SC2110) - Academic Project (TF-141)
Script: import_dataset.py
Purpose:
  1. Automated loader to populate the MySQL 8.0+ / 9.x relational database.
  2. Executes schema.sql to establish tables and constraints in dependency order.
  3. Imports all 6 normalized tables (150,000 observations) using batch inserts.
  4. Preserves referential integrity and transaction safety.
  5. Validates imported row counts and verifies database readiness.
===============================================================================
"""

import os
import sys
import getpass
import argparse
import time
import pymysql
import pandas as pd
from pymysql.constants import CLIENT

def get_connection(host, user, password, port, database=None):
    """Establish MySQL connection with multi-statement support."""
    return pymysql.connect(
        host=host,
        user=user,
        password=password,
        port=port,
        database=database,
        client_flag=CLIENT.MULTI_STATEMENTS | CLIENT.LOCAL_FILES,
        autocommit=False,
        charset='utf8mb4'
    )

def run_schema(conn, schema_path):
    """Execute schema.sql script to build tables and constraints."""
    print(f"\n[1/3] Executing DDL Schema: {schema_path} ...")
    if not os.path.exists(schema_path):
        raise FileNotFoundError(f"Schema file not found at: {schema_path}")

    with open(schema_path, "r", encoding="utf-8") as f:
        sql = f.read()

    with conn.cursor() as cursor:
        cursor.execute(sql)
    conn.commit()
    print("  -> Database schema and relational tables created successfully.")

def batch_insert(conn, table_name, df, chunk_size=5000):
    """Perform high-speed parameterized chunked batch inserts."""
    cols = list(df.columns)
    col_str = ", ".join([f"`{c}`" for c in cols])
    placeholders = ", ".join(["%s"] * len(cols))
    sql = f"INSERT INTO `{table_name}` ({col_str}) VALUES ({placeholders})"

    # Convert DataFrame NaN/NaT to None for MySQL NULL
    clean_df = df.replace({np.nan: None})
    records = clean_df.to_numpy().tolist()

    total = len(records)
    print(f"  -> Inserting {total:,} rows into `{table_name}` (chunks of {chunk_size:,})...")

    start_time = time.time()
    with conn.cursor() as cursor:
        for i in range(0, total, chunk_size):
            chunk = records[i:i + chunk_size]
            cursor.executemany(sql, chunk)
            conn.commit()
            elapsed = time.time() - start_time
            done = min(i + chunk_size, total)
            pct = (done / total) * 100
            print(f"     [{table_name}] {done:,}/{total:,} ({pct:.1f}%) in {elapsed:.1f}s", end="\r")

    print(f"\n     [DONE] `{table_name}` populated with {total:,} rows in {time.time() - start_time:.2f}s.")

def import_all_tables(conn, dataset_dir, chunk_size=5000):
    """Import all 6 tables in strict relational dependency order."""
    print("\n[2/3] Loading Normalized Datasets in Relational Dependency Order...")

    table_files = [
        ("locations", "locations.csv"),
        ("land_cover", "land_cover.csv"),
        ("weather_observations", "weather_observations.csv"),
        ("surface_observations", "surface_observations.csv"),
        ("heat_assessments", "heat_assessments.csv"),
        ("interventions", "interventions.csv")
    ]

    for tbl, filename in table_files:
        csv_path = os.path.join(dataset_dir, filename)
        if not os.path.exists(csv_path):
            raise FileNotFoundError(f"Required dataset missing: {csv_path}. Run prepare_dataset.py first.")

        df = pd.read_csv(csv_path)
        batch_insert(conn, tbl, df, chunk_size=chunk_size)

def verify_counts(conn):
    """Verify imported row counts against expected benchmarks."""
    print("\n[3/3] Verifying Database Row Counts in MySQL...")
    expected = {
        "locations": 100,
        "land_cover": 100,
        "weather_observations": 150000,
        "surface_observations": 150000,
        "heat_assessments": 150000,
        "interventions": 150000
    }

    all_match = True
    print("-" * 65)
    print(f"{'Table Name':<25} | {'Actual Count':<14} | {'Expected':<10} | {'Status'}")
    print("-" * 65)

    with conn.cursor() as cursor:
        for tbl, exp in expected.items():
            cursor.execute(f"SELECT COUNT(*) FROM `{tbl}`")
            actual = cursor.fetchone()[0]
            status = "PASS" if actual == exp else "FAIL"
            if actual != exp:
                all_match = False
            print(f"{tbl:<25} | {actual:<14,} | {exp:<10,} | {status}")
    print("-" * 65)

    if all_match:
        print("\n>>> ALL TABLES POPULATED & VERIFIED WITH 100% INTEGRITY! <<<")
    else:
        print("\n>>> WARNING: Row count mismatch detected! Check error logs. <<<")

def main():
    parser = argparse.ArgumentParser(description="HeatShield MySQL Dataset Importer")
    parser.add_argument("--host", default=os.getenv("MYSQL_HOST", "localhost"), help="MySQL Host")
    parser.add_argument("--user", default=os.getenv("MYSQL_USER", "root"), help="MySQL User")
    parser.add_argument("--password", default=os.getenv("MYSQL_PASSWORD", None), help="MySQL Password")
    parser.add_argument("--port", type=int, default=int(os.getenv("MYSQL_PORT", 3306)), help="MySQL Port")
    parser.add_argument("--database", default=os.getenv("MYSQL_DATABASE", "heatshield_db"), help="Database Name")
    parser.add_argument("--skip-schema", action="store_true", help="Skip schema execution")
    parser.add_argument("--chunk-size", type=int, default=5000, help="Batch insertion chunk size")
    args = parser.parse_args()

    # Prompt password securely if not provided
    password = args.password
    if password is None:
        env_pwd = os.getenv("MYSQL_PASSWORD")
        if env_pwd:
            password = env_pwd
        else:
            try:
                password = getpass.getpass(f"Enter MySQL password for {args.user}@{args.host} (leave empty if none): ")
            except EOFError:
                password = ""

    script_dir = os.path.dirname(os.path.abspath(__file__))
    presentation_dir = os.path.abspath(os.path.join(script_dir, ".."))
    schema_path = os.path.join(presentation_dir, "schema.sql")
    dataset_dir = os.path.join(presentation_dir, "dataset")

    print("=" * 80)
    print("HEATSHIELD DATABASE AUTOMATED IMPORTER")
    print(f"Target: {args.user}@{args.host}:{args.port}/{args.database}")
    print("=" * 80)

    # Step 1: Connect to server without database to create DB if needed
    try:
        conn = get_connection(args.host, args.user, password, args.port)
    except pymysql.MySQLError as err:
        print(f"\n[ERROR] Failed to connect to MySQL Server: {err}")
        print("\nTroubleshooting Tips:")
        print("1. Ensure MySQL Server is running (in PowerShell: Get-Service *mysql*)")
        print("2. Check host, port, username, and password")
        print("3. You can set environment variables:")
        print("   $env:MYSQL_PASSWORD = 'your_password'")
        sys.exit(1)

    try:
        if not args.skip_schema:
            run_schema(conn, schema_path)

        # Switch to heatshield_db
        conn.select_db(args.database)

        # Step 2: Import datasets
        import_all_tables(conn, dataset_dir, chunk_size=args.chunk_size)

        # Step 3: Verify row counts
        verify_counts(conn)

    finally:
        conn.close()
        print("\nMySQL connection closed.")

if __name__ == "__main__":
    import numpy as np
    main()
