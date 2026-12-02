# HeatShield — Latest Project Report

**Project:** HeatShield — Urban Heat Exposure Analysis and Cooling Intelligence Platform  
**Team:** TF-141 — MIT Vishwaprayag University (MIT-VPU), Solapur, Maharashtra, India  
**Course Track:** Semester III Integrated Capstone Project (FSD-1 + DBMS + EDADV)  
**Report Date:** December 2, 2026  
**Repository Branch:** `main` (commit `211bfaa`, December 2, 2026)  
**Supersedes:** Prior [LATEST_PROJECT_REPORT.md](LATEST_PROJECT_REPORT.md) draft (commit `db8c845`, `2d1beb7` snapshot) and [AUDIT_REPORT.md](AUDIT_REPORT.md) (October 29, 2026)

---

## 1. Executive Summary

**HeatShield** is an integrated academic urban microclimate analytics, relational database, and spatial visualization platform centered on the **Solapur Urban Agglomeration, Maharashtra, India** (`17.6120°N–17.7220°N`, `75.8360°E–75.9620°E`). Since the prior `2d1beb7` snapshot, Team TF-141 has merged **13 Pull Requests** across Frontend Engineering, EDADV Analytics, Security & Production Hardening, and Documentation:

1. **Frontend Stack Upgrades, UI Polish & Interactive Typography:** Upgraded `vite` to `7.3.8` and `react-router-dom` to `^7.18.7`, removed unused `@supabase/ssr`, completed Phases 1–3 of `feature/frontend-improvements` (Hero CTA, `TeamMemberCard` + `HoverTransition`, `Navbar` + `Sidebar` drawer transitions, `#main-content` skip link), and integrated selective `@componentry/text-repel` pointer physics via [`src/components/ui/TextRepel.jsx`](src/components/ui/TextRepel.jsx) with automatic `(hover: hover) and (pointer: fine)` + `prefers-reduced-motion` gating.
2. **Security Audit & Production Hardening (`SECURITY_AUDIT/`, `SECURITY_AND_PRODUCTION/`):** Performed a full codebase/OWASP security assessment and implemented end-to-end hardening: PKCE authentication, strong password validation, progressive login cooldowns (`5s`–`60s`), `60`-minute inactivity timeout, `PASSWORD_RECOVERY` gating on `/reset-password`, verified-email route & database enforcement on `/submit-reading`, strict CSP (`script-src 'self'` via external `public/theme-init.js`), unified HSTS/`X-Frame-Options: DENY` headers across Netlify/Vercel/Render, locally bundled Leaflet markers, CSV formula-injection neutralization, ILIKE filter escaping, migration `20261201000001_security_hardening.sql`, and Edge Functions (`submit-contact`, `delete-account`).
3. **EDADV Expansion & Complete Presentation Packages:** Expanded `edadv/` with automated preprocessing (`preprocess_dataset.py`), descriptive/risk/correlation/outlier/vegetation scripts, Figures `15`–`23` (bringing `edadv/figures/` to 23 publication PNGs), `HeatShield_Complete_EDA.ipynb`, `EDA_Project_Report.md`, and presentation generators (`edadv/presentation/`), alongside FSD presentation decks in [`FSD Presentation/`](FSD%20Presentation/) and [`Full Stack Development - Presentation/`](Full%20Stack%20Development%20-%20Presentation/), and the SC2110 [`DBMS Presentation/`](DBMS%20Presentation/) suite.
4. **Documentation Synchronization:** Updated [`README.md`](README.md) (`211bfaa`) to reflect Vite `7.3`, React Router `v7`, `Node >=20.19.0`, `TextRepel`, all 4 SQL migrations, Edge Functions, security suites, and exact Render/Netlify/Vercel headers.

### Current Readiness Verdict
- **Academic Deliverables (FSD-1, DBMS, EDADV):** **Complete and verified** across frontend SPA, relational MySQL/PostgreSQL BCNF/3NF suites, EDADV notebooks/scripts/23+10 figures, and submission slide decks.
- **Build & Dependency Security:** **Verified passing** (`npm run build` exited `0` across `2728` modules; `npm audit --audit-level=high` reported `0` vulnerabilities).
- **Live Browser UI Verification:** **Verified passing in headless Playwright Chromium** across `/`, `/team`, `/system-architecture`, and `/methodology` (`0` console errors, `0` warnings, verified `TextRepel` displacement, `prefers-reduced-motion` static fallback, mobile `390x844` zero overflow, and dark mode).
- **Cloud Deployment Prerequisite:** Remote Supabase CLI push/Edge Function deployment (`20261201000001_security_hardening.sql`, `submit-contact`, `delete-account`) and minor remaining static config string cleanups (Section 6) remain pending final target-environment deployment.

---

## 2. Team Structure & Work Distribution

Defined in [`src/components/team/teamData.js`](src/components/team/teamData.js) and showcased at `/team`:

| Member | PRN | Position & Role | Verified Contributions |
|---|---|---|---|
| **Bhavin Shankur** | `SCFU425014` | **Team Leader & Project Lead**<br/>Backend Development & DBMS | Overall leadership, team coordination & Git merge integration; Supabase PostgreSQL migrations (`1`–`4`), RLS, column grants & Edge Functions (`submit-contact`, `delete-account`); SC2110 BCNF/3NF [`DBMS Presentation/`](DBMS%20Presentation/); security audit/hardening (`SECURITY_AUDIT/`, `SECURITY_AND_PRODUCTION/`); Vite 7 / React Router v7 upgrade; `MagneticNav`, `HoverTransition`, `/system-architecture`, `NewsletterBookshelf`, `TextRepel`, and `README.md` sync. |
| **Furqan Bagwan** | `SCFU425004` | **Team Member**<br/>Frontend Development (FSD-1) | React SPA UI architecture, Apple-inspired design system (`tailwind.config.js`, `src/index.css`), Phases 1–3 frontend polish (`Home.jsx` Hero CTAs, `TeamMemberCard.jsx`, `Navbar.jsx`, `Sidebar.jsx`), Leaflet GIS views, authentication flows, FSD presentation decks, and EDADV utility script updates (`44a0c15`). |
| **Aman Shaikh** | `SCFU425013` | **Team Member**<br/>EDA & Data Visualization (EDADV) | Preprocessing (`preprocess_dataset.py`), descriptive & risk analysis, IQR outlier detection, Pearson correlation matrices, vegetation vs. thermal modeling, Figures `15`–`23`, [`HeatShield_Complete_EDA.ipynb`](edadv/notebooks/HeatShield_Complete_EDA.ipynb), [`EDA_Project_Report.md`](edadv/reports/EDA_Project_Report.md), [`Phase 1 - EDADV Presentation/`](Phase%201%20-%20EDADV%20Presentation/), and EDA presentation generator. |

---

## 3. Recent Development Timeline (Dec 1 – Dec 2, 2026)

Selected non-merge milestones merged onto `main` since commit `2d1beb7`:

| Date | Commit | Author | Summary of Changes |
|---|---|---|---|
| 2026-12-01 | `2d1beb7` | Bhavin Shankur | Formalized **Bhavin Shankur** as Team Leader & Project Lead across team data, UI, and documentation. |
| 2026-12-02 | `db8c845` | Furqan Bagwan | Added initial `LATEST_PROJECT_REPORT.md`. |
| 2026-12-02 | `589b9d5` – `e9d3cb9` | Furqan Bagwan | Completed frontend polish Phases 1–3 (Hero CTAs, Team Cards, Navbar/Sidebar drawer transitions & styles). |
| 2026-12-02 | `80dab8e` – `dba1e87` | Aman Shaikh | Added `edadv/` preprocessing (`heatshield_cleaned.csv`), descriptive/risk/correlation/outlier/vegetation scripts, Figures `15`–`23`, `HeatShield_Complete_EDA.ipynb`, `EDA_Project_Report.md`, and EDA presentation tooling (`#6`–`#11`). |
| 2026-12-02 | `44a0c15` | Furqan Bagwan | Added `edadv/dataset_utils.py` and updated EDADV helper paths across audit/Phase 2 scripts. |
| 2026-12-02 | `46643c7` | Bhavin Shankur | Added `SECURITY_AUDIT/`, `SECURITY_AND_PRODUCTION/`, migration `20261201000001_security_hardening.sql`, Edge Functions (`submit-contact`, `delete-account`), CSP-safe `public/theme-init.js`, strict security headers (`netlify.toml`, `vercel.json`, `render.yaml`), Vite `7.3.8` & React Router `7.18.7` upgrades, CI Node `22` + `npm audit`, `FSD Presentation/` + `Full Stack Development - Presentation/` decks, and [`TextRepel.jsx`](src/components/ui/TextRepel.jsx). |
| 2026-12-02 | `211bfaa` | Bhavin Shankur | Synchronized [`README.md`](README.md) with Vite 7.3, React Router v7, security hardening, migrations, Edge Functions, and `TextRepel`. |

---

## 4. Pillar-by-Pillar Technical Status

### 4.1 Frontend Application & UI Craft (FSD-1)
- **Framework & Dependencies ([`package.json`](package.json)):** React `18.3.1`, Vite `7.3.8`, React Router DOM `7.18.7`, Tailwind CSS `3.4.3`, `@supabase/supabase-js` `2.118.0`, `leaflet` `1.9.4`, `react-leaflet` `4.2.1`, `recharts` `2.12.7`, `framer-motion` `14.14.0`, `three` `0.187.0`, `@react-three/fiber` `8.18.0`, `lucide-react` `0.378.0` (`@supabase/ssr` removed). Declared Node engine: `>=20.19.0`.
- **Routing ([`src/App.jsx`](src/App.jsx)):** **16 `<Route>` declarations** (15 unique UI paths + `/settings` alias + `*` fallback), lazy-loaded with `React.lazy()` + `Suspense`:
  - **Public (8):** `/`, `/dashboard`, `/heat-map`, `/explore-data`, `/methodology`, `/system-architecture`, `/team`, `/contact`
  - **Authentication (5):** `/login`, `/register`, `/forgot-password`, `/reset-password`, `/auth/callback`
  - **Protected (3 entries):** `/submit-reading` (`requireVerifiedEmail`), `/profile`, `/settings`
- **Interactive Craft & Accessibility:**
  - `ThemeContext.jsx` + `ThemeToggle.jsx` + `public/theme-init.js` deliver zero-flash Light/Dark/System themes without inline JS (`script-src 'self'`).
  - `PageLayout.jsx` provides an accessible `Skip to main content` link (`#main-content`).
  - `MagneticNav.jsx`, `HoverTransition.jsx`, `CircuitBoard.jsx`, 3D `NewsletterBookshelf.jsx`, and selective [`TextRepel.jsx`](src/components/ui/TextRepel.jsx) (Hero headlines on `/`, `/team`, `/system-architecture`, `/methodology`, Capabilities `<h2>`, Team CTA `<h2>`, and Footer wordmark) all respect `prefers-reduced-motion` and touch/coarse pointer fallbacks.
- **Security Hardening in UI/Services:**
  - PKCE auth (`supabaseClient.js`), strong passwords + neutral messages + progressive login cooldowns (`authErrors.js`, `Login.jsx`, `Register.jsx`), `sanitizeInternalRedirect()` (`authRedirect.js`), 60-min inactivity auto-signout & `global` revocation (`AuthContext.jsx`), verified-email enforcement (`ProtectedRoute.jsx`, `SubmitReading.jsx`), local Leaflet markers (`LocationFields.jsx`), CSV formula-injection neutralization (`ExploreData.jsx`), ILIKE escaping (`masterDataService.js`), and dev-only error stacks (`ErrorBoundary.jsx`).
- **Presentation Decks:** [`FSD Presentation/FSD HeatShield Presentation.pdf`](FSD%20Presentation/FSD%20HeatShield%20Presentation.pdf) and [`Full Stack Development - Presentation/HeatShield FSD Presentation.pptx`](Full%20Stack%20Development%20-%20Presentation/HeatShield%20FSD%20Presentation.pptx).

### 4.2 Database Management Systems & Cloud Security (DBMS)
- **Supabase Cloud Migrations ([`supabase/migrations/`](supabase/migrations/)):**
  1. `20261020000001_heatshield_backend.sql` — Core tables (`profiles`, `user_settings`, `heat_readings`, `saved_analyses`, `contact_messages`) with RLS policies and triggers.
  2. `20261020000002_heatshield_master.sql` — 57-column `heatshield_master` repository (`record_id` PK, 5 B-tree/coordinate indexes, read-only public `SELECT`).
  3. `20261028000001_profiles_limit_self_writable_columns.sql` — Column-level privilege limits on `profiles`.
  4. `20261201000001_security_hardening.sql` — `SET search_path = ''` on `SECURITY DEFINER` functions, strict column-level grants on `user_settings` / `heat_readings` / `saved_analyses` / `contact_messages`, `CHECK` bounds (`preferences <= 32KB`, `heat_index_c` `-20.0` to `120.0`), rate-limit & verified-email triggers (`enforce_heat_readings_guard`, `enforce_saved_analyses_guard`, `enforce_contact_messages_guard`), `security_audit_logs`, and self-service privacy RPCs (`export_my_account_data`, `purge_my_account_data`).
- **Supabase Edge Functions ([`supabase/functions/`](supabase/functions/)):**
  - [`submit-contact/index.ts`](supabase/functions/submit-contact/index.ts) — Hardened contact intake supporting optional Cloudflare Turnstile verification.
  - [`delete-account/index.ts`](supabase/functions/delete-account/index.ts) — Verified account purge including `auth.users` deletion.
- **Academic SC2110 DBMS Deliverable ([`DBMS Presentation/`](DBMS%20Presentation/)):** 6-table BCNF/3NF MySQL schema, 28 categorized SQL queries, 24 automated verification checks, formal normalization & FD proofs, diagrams, Python tooling, and `HeatShield DBMS Presentation.pptx`.
- **ETL Importers ([`scripts/`](scripts/)):** `importMasterDataset.js` (~140k rows/sec dry-run validation) and `import_master_dataset.py`.

### 4.3 Exploratory Data Analysis & Visualization (EDADV)
- **Dataset Scope:** Synthetic academic simulation covering Solapur (2021–2025): **150,000 rows × 57 attributes** across 100 locations and 9 urban zones (`0` missing values, `0` duplicate `record_id`s).
- **Analytics Suite ([`edadv/`](edadv/)):**
  - Core/inferential/QA scripts: `audit_dataset.py`, `dataset_utils.py`, `preprocess_dataset.py`, `run_phase2_eda.py`, `descriptive_analysis.py`, `temperature_risk_analysis.py`, `correlation_analysis.py`, `visualizations.py`, `outlier_detection.py`, `vegetation_temperature_analysis.py`, `statistical_inference.py`, `validate_phase3.py`, `export_web_summary.py`, `rebuild_compare_phase2.py`.
  - Notebooks & Reports: [`heatshield_eda.ipynb`](edadv/notebooks/heatshield_eda.ipynb), [`HeatShield_Complete_EDA.ipynb`](edadv/notebooks/HeatShield_Complete_EDA.ipynb), [`EDA_Project_Report.md`](edadv/reports/EDA_Project_Report.md), [`EDADV_Remediation_Final_Report.md`](edadv/reports/EDADV_Remediation_Final_Report.md).
  - Visual Outputs: **23 figures** in `edadv/figures/` + 2 Phase 3 figures in `edadv/figures_phase3/` + 10 figures in `Datasets/charts/`.
  - Key Statistical Benchmarks: NDVI vs. LST $r = -0.31$; NDBI vs. LST $r = +0.37$; 9-zone ANOVA $F = 2895.32$ ($p < 0.001$); 7-predictor OLS $R^2 = 0.9618$ ($RMSE = 1.359^\circ\text{C}$, VIF $< 1.5$).
- **Phase 1 Package ([`Phase 1 - EDADV Presentation/`](Phase%201%20-%20EDADV%20Presentation/)):** `EDADV Assignment 3.ipynb`, `EDADV.py`, cleaned/final CSVs, and `HeatShield - EDADV Presentation.pptx`.

---

## 5. Verification Status & Observed Results

| Check | Status (Dec 2, 2026) | Observed Evidence |
|---|---|---|
| **Git Repository State** | **Verified Clean** | On `main` at commit `211bfaa`; `git status -s` clean prior to generating this report. |
| **Dependency Security (`npm audit --audit-level=high`)** | **PASS (`0` vulnerabilities)** | Executed locally (`vite/7.3.8`, `node-v24.18.0`); also matches full `npm audit --json` clean record in [`SECURITY_TEST_RESULTS.md`](SECURITY_AND_PRODUCTION/SECURITY_TEST_RESULTS.md). |
| **Production Build (`npm run build`)** | **PASS (exit `0`)** | Executed after `TextRepel` integration (`46643c7`); `2728 modules transformed` in `19.89s` with `sourcemap: false`; zero changes to `src/` after build. |
| **Headless Playwright UI & A11y Verification** | **PASS (`0` errors / `0` warnings)** | Tested `http://localhost:4173/` across `/`, `/team`, `/system-architecture`, and `/methodology`: verified `TextRepel` radial letter transforms (`translateX`/`translateY`/`rotate`), `prefers-reduced-motion: reduce` instant static fallback (`interactiveRepels: 0`), mobile `390x844` layout (`scrollWidth: 382 <= 390`), and dark color scheme (`1432 <= 1440`). |
| **Security Utility Unit Assertions** | **PASS (Recorded Dec 1)** | Verified `sanitizeInternalRedirect()`, `validateStrongPassword()`, `sanitizeDatabaseError()`, `mapAuthError()`, zero DOM XSS sinks, and clean secrets history ([`SECURITY_TEST_RESULTS.md`](SECURITY_AND_PRODUCTION/SECURITY_TEST_RESULTS.md)). |
| **GitHub Actions CI Workflow** | **Updated (Config Verified)** | [`.github/workflows/frontend-ci.yml`](.github/workflows/frontend-ci.yml) runs `npm ci`, `npm audit --audit-level=high`, and `npm run build` on Node `22`. |
| **Live Hosted Supabase & Deployed Edge Functions** | **Not Executed Locally** | Migration `20261201000001_security_hardening.sql` and Edge Functions (`submit-contact`, `delete-account`) require pushing/deploying to the live target Supabase project and runtime testing with SMTP/Turnstile credentials. |
| **Chrome DevTools MCP Session** | **Unavailable on Host** | Remote debugging (`DevToolsActivePort`) unavailable on local Windows host; replaced with headless Playwright Chromium verification for UI/runtime checks. |

---

## 6. Remaining Housekeeping & Pre-Release Actions

The major security, dependency, CSP, skip-link, CI, and `README.md` issues from the prior report are **resolved**. Only the following minor cleanup and live-deployment steps remain:

1. **Apply Migration 4 & Deploy Edge Functions to Target Supabase Project:**
   - Run `supabase db push` (or execute [`20261201000001_security_hardening.sql`](supabase/migrations/20261201000001_security_hardening.sql)) against the live Supabase project, deploy [`submit-contact`](supabase/functions/submit-contact/index.ts) and [`delete-account`](supabase/functions/delete-account/index.ts), configure Auth Site URL / redirect allow-list, and verify end-to-end auth + RLS + export/purge flows.
2. **Clean Remaining Static Config Strings (Low Priority):**
   - [`tailwind.config.js`](tailwind.config.js#L6-L7) still retains two hardcoded `F:/MIT VishwaPrayag University/...` globs alongside relative `./index.html` and `./src/...` globs; remove the machine-specific paths for portability.
   - [`DBMS Presentation/README.md`](DBMS%20Presentation/README.md#L148-L155) still shows `F:/MIT VishwaPrayag University/...` paths in its MySQL `SOURCE` examples.
   - [`src/data/architectureData.js`](src/data/architectureData.js#L170-L176) (`Frontend` node card) still labels `"React 18 · Vite · 14 routes"` and `"Vite 5"`, `"React Router 6"` instead of 16 route declarations / Vite 7 / React Router 7.
3. **Review Root Duplicate CSV & Working CSV Artifacts:**
   - Check whether root `Heat Shield Master Dataset(2).csv` is temporary and can be removed, and confirm intended Git tracking vs. `.gitignore` rules for large generated CSVs (`edadv/outputs/heatshield_cleaned.csv`, `DBMS Presentation/dataset/*.csv`).

---

## 7. Summary Conclusion

HeatShield (**Team TF-141**, led by **Bhavin Shankur**) now stands as a production-hardened, build-verified, and academically complete integrated capstone platform across **FSD-1**, **DBMS**, and **EDADV**. With `Vite 7.3` + `React Router v7`, `0` high/critical/moderate dependency vulnerabilities, comprehensive OWASP/Supabase/CSP hardening, expanded 23-figure EDADV analytics, all three presentation decks (`FSD`, `DBMS`, `EDADV`), and Playwright-verified interactive `TextRepel` typography, the project is ready for academic evaluation and final live Supabase migration push upon deployment.
