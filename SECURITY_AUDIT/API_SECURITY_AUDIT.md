# HeatShield — API & Database Endpoint Security Audit

HeatShield is a **client-side React SPA** communicating directly with **Supabase PostgREST (`/rest/v1/*`)**, **Supabase GoTrue (`/auth/v1/*`)**, and an **optional external analytics API (`VITE_API_BASE_URL`)**. There is no custom Node/Express or Flask server in the active codebase.

---

## 1. Complete API & Data Endpoint Inventory

| Endpoint / Relation | HTTP Methods | Caller Role | Auth Required | Authorization Boundary | Input Validation | Rate Limiting | Risks Identified |
|---|---|---|---|---|---|---|---|
| `POST /rest/v1/contact_messages` | `POST` | `anon`, `authenticated` | No | RLS `WITH CHECK ((auth.uid() = user_id OR user_id IS NULL) AND status = 'new')`; `SELECT`/`UPDATE`/`DELETE` revoked | SQL `CHECK` on name (2–120), email regex (<=255), subject (3–200), message (10–3000), status='new' | **None** | **HIGH:** Open to unauthenticated spam flooding & storage exhaustion (`HS-SEC-001`). |
| `/rest/v1/heat_readings` | `GET`, `POST`, `PATCH`, `DELETE` | `authenticated` | Yes (JWT) | RLS `auth.uid() = user_id`; `INSERT`/`UPDATE`/`DELETE` require `status = 'pending'` | SQL `CHECK` on temp (-10..75), RH (0..100), surface (-10..95), lat/lon, text lengths | **None** | **HIGH:** `heat_index_c` has NO `CHECK` bounds; table-level `INSERT`/`UPDATE` allows `created_at` forgery; no unverified-email block (`HS-SEC-002`, `HS-SEC-008`). |
| `/rest/v1/profiles` | `GET`, `POST`, `PATCH` | `authenticated` | Yes (JWT) | RLS `auth.uid() = id`; migration `20261028000001` restricts `INSERT`/`UPDATE` to `(full_name, avatar_url, affiliation)` | **Missing** length & `avatar_url` scheme constraints | Supabase global only | **HIGH (if `20261028000001` not applied)** via docs omission (`HS-SEC-003`); **LOW** missing length/`https://` check on `avatar_url` (`HS-SEC-013`). |
| `/rest/v1/user_settings` | `GET`, `POST`, `PATCH` | `authenticated` | Yes (JWT) | RLS `auth.uid() = user_id`; table-level grants | SQL `CHECK` on `theme` & `units`; **NO size limit on `preferences` JSONB** | Supabase global only | **HIGH/MEDIUM:** Unbounded `preferences` JSONB (`HS-SEC-002`) + mass assignment in `AuthContext.updateSettings()` (`HS-SEC-007`). |
| `/rest/v1/saved_analyses` | `GET`, `POST`, `PATCH`, `DELETE` | `authenticated` | Yes (JWT) | RLS `auth.uid() = user_id` | SQL `CHECK` on title (1–200), description (<=1000), JSONB payloads `<= 262144` bytes | **None** | **LOW:** Unbounded row count per user; table-level `INSERT`/`UPDATE` allows `created_at` manipulation. |
| `GET /rest/v1/heatshield_master` | `GET` (Read-Only) | `anon`, `authenticated` | No (Public research) | RLS `SELECT USING (true)`; `INSERT`/`UPDATE`/`DELETE` strictly `service_role` only | `masterDataService.js` allowlists `MASTER_EXPLORE_SORT_FIELDS`, bounds `pageSize <= 100`, escapes `%`/`_` in `ilike` | PostgREST `max_rows = 1000` (in `config.toml`) | **LOW:** `count: 'exact'` on 150k rows during non-search queries can incur DB load under heavy scraping. |
| Optional `VITE_API_BASE_URL` (`/health`, `/heatmap`, `/heatmap/metadata`, `/heatmap/dates`, `/dashboard/summary`) | `GET` | Unauthenticated browser fetch | No | None in client | `fetchDashboardSummary` validates 4 numeric fields; `fetchHeatmapGeoJSON` spreads `{ ...data }` | Timeout `2.5s–3.5s` via `AbortSignal.timeout` | **LOW/INFO:** Currently unset (`not_configured`); if ever enabled, client must enforce HTTPS origin & strict JSON schema validation. |

---

## 2. Database Security & Ingestion Pipeline Review

- **SQL Injection Resistance:**  
  All frontend queries use `@supabase/supabase-js` parameterized PostgREST builders (`eq`, `gte`, `lte`, `ilike`, `order`, `range`). No dynamic raw SQL strings exist in `src/` or `scripts/`.
- **Wildcard & Sort Parameter Hardening (`src/services/masterDataService.js`):**  
  - `MASTER_EXPLORE_SORT_FIELDS` (`lines 58–69, 248`) strictly validates `sortBy` before `.order()`.  
  - `normalizedSearch` (`lines 230–245`) restricts search to `SOL-LOC-` (`location_id`) or `HS-` (`record_id`) prefixes and escapes `%` / `_`.  
  - **Minor note:** Backslash (`\`) in `normalizedSearch` is not escaped prior to `%`/`_` escaping (`replace(/[%_]/g, '\\$&')` should escape `\` first: `replace(/[\\%_]/g, '\\$&')`).
- **Service-Role Key Separation (`scripts/importMasterDataset.js`, `scripts/import_master_dataset.py`):**  
  - `SUPABASE_SERVICE_ROLE_KEY` is read strictly from local environment / `.env` in CLI scripts and never prefixed with `VITE_`.  
  - Note: Both scripts do **not** wrap HTTP uploads in retry backoff, and `import_master_dataset.py` logs full `urllib` exceptions if network/HTTP errors occur; ensure logs never echo `Authorization` headers.
- **`SECURITY DEFINER` Functions (`20261020000001_heatshield_backend.sql`):**  
  Both `set_updated_at_timestamp()` and `handle_new_user()` lack `SET search_path = ''`.

---

## 3. Priority API & Database Fixes

1. Add CAPTCHA + rate-limited Edge Function for `contact_messages` (disable direct `anon` `INSERT`).
2. Add `octet_length(preferences::text) <= 32768` on `user_settings`, numeric `CHECK` on `heat_readings.heat_index_c`, and column-level `INSERT`/`UPDATE` grants on `user_settings`, `heat_readings`, and `saved_analyses`.
3. Pin `SET search_path = ''` on both `SECURITY DEFINER` PostgreSQL functions.
4. Enforce `updateSettings` field allowlist in `src/context/AuthContext.jsx`.
