# HeatShield — Backup & Disaster Recovery Plan

---

## 1. Backup Scope & Locations

| Asset | Storage / Source of Truth | Backup Strategy | Retention |
|---|---|---|---|
| **Application Source Code & Migrations** | Git / GitHub (`TF-141-Heatshield`) | Distributed Git repository + tagged release commits | Indefinite (Git history) |
| **Master Simulation Dataset (`150k` rows)** | Local admin archive + `Datasets/` schemas (`Heat Shield Master Dataset(2).csv` excluded from Git via `.gitignore`) | Offline encrypted archive + reproducible ingestion scripts (`scripts/importMasterDataset.js`) | Permanent project archive |
| **Operational User Data (`profiles`, `user_settings`, `heat_readings`, `saved_analyses`, `contact_messages`, `security_audit_logs`)** | Supabase Cloud PostgreSQL | Automated Supabase daily backups (or PITR on Pro plan) + periodic encrypted `pg_dump` export | Per Supabase plan (7–30 days) |
| **Environment Secrets** | Hosting Dashboard (Netlify/Vercel/Render) & Supabase Vault/Secrets | Documented in password manager / secure institutional vault (never in Git) | Rotated periodically |

---

## 2. Logical Database Backup Command (Administrator Use)
```bash
# Export schema + user tables (excluding large static master corpus if backed up via CSV)
pg_dump --format=custom --no-owner --no-privileges \
  --exclude-table-data=public.heatshield_master \
  "$SUPABASE_DB_URL" -f heatshield_user_backup_$(date +%Y%m%d).dump
```
Store `.dump` files in encrypted, access-restricted storage—never inside the Git repository or `public/`.

---

## 3. Recovery Procedures

1. **Database Schema / Migration Recovery:**
   - Provision a clean Supabase PostgreSQL project and execute migrations in `supabase/migrations/` sequentially (`20261020000001`, `20261020000002`, `20261028000001`, `20261201000001`).
   - Re-ingest the 150,000-row master dataset via `node scripts/importMasterDataset.js --batch-size 500`.
2. **User Data Restoration:**
   - Restore from Supabase Dashboard backup snapshot (or `pg_restore` into a staging verification branch first—never overwrite live production directly without verifying integrity).
3. **Frontend Hosting Rollback:**
   - **Netlify:** Deploys → select last known-good deploy → **Publish deploy**.
   - **Vercel:** Deployments → select verified production deployment → **Promote to Production**.
   - **Render:** Events/Deploys → **Rollback** to verified commit.

---

## 4. Backup Verification Process
- **Quarterly / Pre-Submission Drill:** Restore a test dump into a **separate** local Supabase (`npx supabase start`) or staging project—never production—and verify:
  - Row counts match expectations.
  - RLS policies (`profiles`, `heat_readings`, `contact_messages`) remain enabled.
  - `export_my_account_data` and `heatshield_master` read queries succeed cleanly.
