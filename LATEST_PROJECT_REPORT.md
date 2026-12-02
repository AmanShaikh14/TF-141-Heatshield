# HeatShield — Latest Project Updated Report

**Project:** HeatShield — Urban Heat Exposure Analysis and Cooling Intelligence Platform  
**Team:** TF-141 — MIT Vishwaprayag University (MIT-VPU), Solapur, Maharashtra, India  
**Course Track:** Semester III Integrated Capstone Project (FSD-1 + DBMS + EDADV)  
**Report Date:** December 2, 2026  
**Repository Branch:** `feature/frontend-improvements` (synced with `main` and `origin/main` at commit `2d1beb7`, December 1, 2026)  
**Supersedes:** [AUDIT_REPORT.md](AUDIT_REPORT.md) (October 29, 2026) and [final_project_readiness_report.md](edadv/reports/final_project_readiness_report.md) (October 28, 2026)

---

## 1. Executive Summary

**HeatShield** is an integrated academic urban microclimate analytics, relational database, and spatial visualization platform centered on the **Solapur Urban Agglomeration, Maharashtra, India** (`17.6120°N–17.7220°N`, `75.8360°E–75.9620°E`). Since the prior audit on October 29, 2026, the repository has undergone substantial expansion across all three academic pillars:

1. **Global Theme & UI Architecture (Oct 29 – Nov 18, 2026):** Deployed a full Light/Dark/System theme system (`ThemeContext`, `ThemeToggle`, anti-flash boot script), added an interactive **System Architecture** view (`/system-architecture` with Framer Motion circuit-board diagram), added a **3D Research Archive Bookshelf** on `/methodology` (`three` + `@react-three/fiber`), upgraded desktop navigation with `MagneticNav`, added `HoverTransition` team cards, and refined Inter display letter-spacing.
2. **EDADV Remediation & Phase 1 Submission (Oct 29 – Nov 3, 2026):** Completed inferential statistics (`statistical_inference.py` — One-Way/Welch ANOVA, Kruskal-Wallis, Tukey HSD, 7-predictor OLS with HC3 robust SEs & VIF), added Figures 13–14, authored a validated 21-cell Jupyter notebook (`heatshield_eda.ipynb`), added an 18-section viva prep guide, and delivered the `Phase 1 - EDADV Presentation/` package.
3. **DBMS Presentation Package (Nov 27 – Nov 30, 2026):** Delivered a comprehensive SC2110 DBMS package in `DBMS Presentation/` featuring a 6-table BCNF/3NF MySQL schema, 28 categorized SQL queries, 24 automated verification checks, formal normalization & functional dependency proofs, ER/relational diagrams, Python ETL/validation tooling, and a 14-slide PowerPoint deck (`HeatShield DBMS Presentation.pptx`).
4. **Team Leadership Formalization (Dec 1, 2026):** Formally assigned **Bhavin Shankur (`SCFU425014`)** as **Team Leader & Project Lead** consistently across `teamData.js`, UI pages/components, and `README.md`.

### Current Readiness Verdict
- **Academic Deliverables (FSD-1, DBMS, EDADV):** **Feature-complete** across web UI, relational database design/presentations, and statistical analysis.
- **Production / Live Release Verification:** **Pending final checks** — local build and Python validators were not re-executed in this inspection environment (`node_modules/` absent, `python.exe` unavailable in sandbox), the column-level `profiles` security migration (`20261028000001`) remains unapplied per prior readiness tracking, authenticated write flows remain unverified end-to-end, and several documentation/config discrepancies identified below should be cleaned up before final submission.

---

## 2. Team Structure & Work Distribution

Updated per commit `2d1beb7` (December 1, 2026) and [`src/components/team/teamData.js`](src/components/team/teamData.js):

| Member | PRN | Position & Role | Core Deliverables in Repository |
|---|---|---|---|
| **Bhavin Shankur** | `SCFU425014` | **Team Leader & Project Lead**<br/>Backend Development & DBMS | Project coordination, Supabase PostgreSQL schema & RLS policies, 3NF/BCNF MySQL deliverables (`DBMS Presentation/`), streaming Node.js/Python ETL scripts (`scripts/`), and end-to-end system integration. |
| **Furqan Bagwan** | `SCFU425004` | **Team Member**<br/>Frontend Development (FSD-1) | React 18 SPA architecture, Apple-inspired design system (`tailwind.config.js`, `src/index.css`), Leaflet GIS views, responsive components, authentication UI, and Light/Dark theming. |
| **Aman Shaikh** | `SCFU425013` | **Team Member**<br/>EDA & Data Visualization (EDADV) | Data cleaning, descriptive & inferential statistics (`edadv/`), 25-question Phase 1 analysis (`Phase 1 - EDADV Presentation/`), 14+10 publication figures, Jupyter notebook, and viva documentation. |

---

## 3. Development Timeline Since Previous Audit (Oct 29 – Dec 1, 2026)

| Date | Commit | Author | Summary of Changes |
|---|---|---|---|
| 2026-10-29 | `b7b5bc9` | Bhavin Shankur | Implemented global Dark/Light/System theme across all routes, Leaflet popups, Recharts, and Profile (`edadv/reports/theme_implementation_report.md`). |
| 2026-11-03 | `006833d` | Bhavin Shankur | Added `Phase 1 - EDADV Presentation/` (notebook, `EDADV.py`, cleaned/final CSVs, PPTX deck). |
| 2026-11-18 | `426ce2c` | Bhavin Shankur | Updated `README.md` documentation. |
| 2026-11-18 | `6216aec` | Bhavin Shankur | Redesigned `Navbar` and introduced `MagneticNav.jsx`. |
| 2026-11-18 | `3c94116` | Bhavin Shankur | Fixed text placement across views. |
| 2026-11-18 | `f8c089a` | Bhavin Shankur | Added `HoverTransition.jsx` interaction for team cards. |
| 2026-11-18 | `56e02ba` | Bhavin Shankur | Added `/system-architecture` (`SystemArchitecture.jsx`, `CircuitBoard.jsx`, `architectureData.js`), 3D `NewsletterBookshelf.jsx` on `/methodology` (`three`, `@react-three/fiber`, `framer-motion`), and softened Inter display tracking in `tailwind.config.js`. |
| 2026-11-27 | `523f949` | Bhavin Shankur | Added complete `DBMS Presentation/` folder (6 normalized CSVs, MySQL DDL, 28 queries, 24 verification checks, formal proofs, ER/relational diagrams, scripts, PPTX). |
| 2026-11-30 | `2a53b79` | Bhavin Shankur | Updated DBMS deck to `DBMS Presentation/presentation/HeatShield DBMS Presentation.pptx`. |
| 2026-12-01 | `2d1beb7` | Bhavin Shankur | Assigned Bhavin Shankur as Team Leader & Project Lead across UI components, `teamData.js`, `architectureData.js`, and `README.md`. |

---

## 4. Pillar-by-Pillar Technical Analysis

### 4.1 Frontend Application (FSD-1)
- **Framework & Dependencies ([`package.json`](package.json)):** React `18.3.1`, Vite `5.4.21`, React Router DOM `6.23.1`, Tailwind CSS `3.4.3`, `@supabase/supabase-js` `2.118.0`, `@supabase/ssr` `0.12.7`, `leaflet` `1.9.4`, `react-leaflet` `4.2.1`, `recharts` `2.12.7`, `framer-motion` `14.14.0`, `three` `0.187.0`, `@react-three/fiber` `8.18.0`, `lucide-react` `0.378.0`.
- **Routing ([`src/App.jsx`](src/App.jsx)):** Declares **16 `<Route>` definitions** (15 unique UI paths plus `/settings` aliasing `<Profile />`, and a `*` catch-all redirect to `/`), all code-split via `React.lazy()` + `Suspense`:
  - **Public (8):** `/`, `/dashboard`, `/heat-map`, `/explore-data`, `/methodology`, `/system-architecture`, `/team`, `/contact`
  - **Authentication (5):** `/login`, `/register`, `/forgot-password`, `/reset-password`, `/auth/callback`
  - **Protected (`ProtectedRoute`, 3 entries):** `/submit-reading`, `/profile`, `/settings`
- **Architecture & Data Layer:**
  - Runs as a Supabase BaaS client architecture (`src/services/supabaseClient.js`, `masterDataService.js`, `heatmapService.js`, `src/context/AuthContext.jsx`).
  - `ExploreData.jsx` performs server-side paginated queries against `public.heatshield_master` (selecting 8 display columns) with honest error/empty states and visible-row CSV export.
  - `Dashboard.jsx` presents bundled validated EDADV summaries (`src/data/edadvSummary.json`) separately from any optional `VITE_API_BASE_URL` live API payload (which must explicitly return `is_live_backend: true`).
  - `IndiaHeatMap.jsx` renders 100 synthetic station summaries via Leaflet `CircleMarker`s without unsampled surface interpolation.
- **Design System & Theming:**
  - `ThemeContext.jsx` + `ThemeToggle.jsx` support `light`, `dark`, and `system` modes persisted in `localStorage` (`heatshield-theme`), synced with `index.html` pre-render script to eliminate flash of unstyled theme.
  - Apple-inspired semantic color palette, fluid display scales, and `prefers-reduced-motion` compliance in `src/index.css` and `MagneticNav.jsx`.
- **Build & CI/CD:**
  - `vite.config.js` splits vendor bundles into `vendor-charts`, `vendor-three`, `vendor-maps`, `vendor-supabase`, and `vendor-framework`.
  - `.github/workflows/frontend-ci.yml` runs `npm ci` and `npm run build` on Node 20 for all branch pushes and PRs.
  - Deployment configs exist for Netlify (`netlify.toml`, `public/_redirects`), Vercel (`vercel.json`), and Render (`render.yaml`).

### 4.2 Database Management Systems (DBMS)
- **Operational Cloud Database ([`supabase/migrations/`](supabase/migrations/)):**
  1. `20261020000001_heatshield_backend.sql` — Creates `profiles`, `user_settings`, `heat_readings`, `saved_analyses`, and `contact_messages` with RLS policies, `handle_new_user()` trigger, and `updated_at` triggers.
  2. `20261020000002_heatshield_master.sql` — Creates `heatshield_master` (57 columns, `record_id` PK, 5 B-tree/coordinate indexes), public `SELECT` for `anon`/`authenticated`, and write restriction to `service_role`.
  3. `20261028000001_profiles_limit_self_writable_columns.sql` — Additive security hardening revoking table-level `INSERT`/`UPDATE` on `profiles` and granting only `(id, full_name, avatar_url, affiliation)` to `authenticated`. *(Documented as prepared, not yet applied to live Supabase in the Oct 28 readiness report.)*
- **Ingestion Pipelines ([`scripts/`](scripts/)):**
  - `importMasterDataset.js` (Node.js streaming batch importer via `csv-parse` with `--dry-run`, `--limit`, `--batch-size`).
  - `import_master_dataset.py` (Python mirror batch importer).
- **Academic SC2110 DBMS Deliverable ([`DBMS Presentation/`](DBMS%20Presentation/)):**
  - 6-table **BCNF/3NF normalized** MySQL schema (`schema.sql`): `locations` (100 rows), `land_cover` (100 rows), `weather_observations` (150,000 rows), `surface_observations` (150,000 rows), `heat_assessments` (150,000 rows), `interventions` (150,000 rows).
  - Full documentation: `requirements_and_design.md`, `normalization.md` (UNF → 1NF → 2NF → 3NF → BCNF), `functional_dependencies.md`, `data_dictionary.md` (74 columns across 6 tables), `execution_guide.md`, and `viva_preparation.md` (56 Q&As).
  - SQL & Diagram Suites: `queries.sql` (28 queries across 8 categories), `verification.sql` (24 integrity checks), `data.sql`, ER & relational schema diagrams (`.mmd`, `.png`, `.pdf`), Python scripts (`prepare_dataset.py`, `validate_dataset.py`, `import_dataset.py`, `test_queries.py`, `render_diagrams.py`, `create_presentation.py`), and `HeatShield DBMS Presentation.pptx`.
  - Reference PostgreSQL/MySQL DDLs also exist in [`Datasets/database/`](Datasets/database/).

### 4.3 Exploratory Data Analysis & Visualization (EDADV)
- **Source Dataset Profile:** Synthetic academic simulation covering Solapur (2021–2025): **150,000 records × 57 attributes**, 100 stations across 9 urban zones, **0 missing values**, **0 duplicate `record_id`s**, SHA-256 `b9e73ed10d0dc7c824063e7f1b868a95b11a435758f2ed940d63aa30f45e1b83`.
- **Academic Integrity & Scope:** Explicit synthetic simulation disclosures appear across UI pages, `README.md`, `edadv/README.md`, and `DBMS Presentation/README.md`. Dataset limitations (daytime-only 08:00–20:00 UTC window, 326 unrecorded calendar dates, longitudinal dependence across 100 stations, non-causal correlations, and unverified WRF-Chem/ERA5-Land/IMD provenance claims) are transparently documented.
- **Reproducible Pipeline ([`edadv/`](edadv/)):**
  - Scripts: `audit_dataset.py`, `run_phase2_eda.py`, `statistical_inference.py`, `prepare_phase3_figures.py`, `validate_phase3.py`, `export_web_summary.py`, `build_notebook.py`, `rebuild_compare_phase2.py`.
  - Notebook & Dependencies: `edadv/notebooks/heatshield_eda.ipynb` (21 sections) and `edadv/requirements.txt`.
  - Visual Assets: 14 figures in `edadv/figures/` (300 DPI), 2 annotated Phase 3 figures in `edadv/figures_phase3/`, and 10 legacy figures in `Datasets/charts/`.
  - Statistical Results (as recorded in `edadv/reports/EDADV_Remediation_Final_Report.md`):
    - NDVI vs. LST correlation: $r = -0.31$ (cooling effect); NDBI vs. LST: $r = +0.37$ (built-up heating effect).
    - Zone omnibus tests across 9 zones: One-Way ANOVA $F = 2895.32$, Welch's ANOVA $F = 2829.41$, Kruskal-Wallis $H = 18866.46$ ($p < 0.001$).
    - 7-predictor OLS regression for LST: $R^2 = 0.9618$, $RMSE = 1.359^\circ\text{C}$, VIF $< 1.5$; station-level ($N=100$) sensitivity OLS $R^2 = 0.9830$.
- **Phase 1 Deliverables ([`Phase 1 - EDADV Presentation/`](Phase%201%20-%20EDADV%20Presentation/)):** `EDADV Assignment 3.ipynb`, `EDADV.py`, `heatshield_clean.csv`, `HeatShield_EDADV_Assignment3_Final.csv`, and `HeatShield - EDADV Presentation.pptx`.

---

## 5. Verification Status & Inspection Observations

| Check | Status in This Inspection (Dec 2, 2026) | Notes & Evidence |
|---|---|---|
| **Git Repository State** | **Verified Clean** | Branch `feature/frontend-improvements` synced with `main` / `origin/main` at `2d1beb7`; no uncommitted edits prior to this report. |
| **Security & Secrets Hygiene** | **Verified Static** | `.env` is ignored by `.gitignore`; `.env.example` contains empty placeholders; no `SUPABASE_SERVICE_ROLE_KEY` found in `src/`. |
| **Frontend Build (`npm run build`)** | **Not Run (Blocked Locally)** | Node `v24.22.0` present, but `node_modules/` is not installed in workspace (`vite` binary missing). Historical build passed on Oct 29 prior to Nov/Dec commits (`theme_implementation_report.md`). |
| **EDADV / DBMS Python Validators** | **Not Run (Blocked Locally)** | `python.exe` failed to launch in sandbox (`ResourceUnavailable`). Historical `validate_phase3.py` passed 14/14 on Oct 28–29. |
| **Live Supabase & Auth Flows** | **Not Tested in This Session** | Pending migration `20261028000001` application, authenticated CRUD writes, OAuth/PKCE live token callback, and cross-user RLS verification remain unverified per `final_project_readiness_report.md`. |
| **Automated Test / Lint Suite** | **Absent** | `package.json` only defines `dev`, `build`, and `preview`; `.github/workflows/frontend-ci.yml` only runs `npm ci` + `npm run build`. |

---

## 6. Identified Gaps, Discrepancies & Recommended Fixes

### High Priority (Fix Before Final Submission / Release)
1. **Remove Hardcoded Developer-Local Paths:**
   - [`tailwind.config.js`](tailwind.config.js#L6-L7) includes hardcoded `F:/MIT VishwaPrayag University/3 - Semester/FSD - DBMS - EDADV Combined Project - TF-141/...` in `content` globs.
   - [`DBMS Presentation/README.md`](DBMS%20Presentation/README.md#L148-L155) uses hardcoded `F:/MIT VishwaPrayag University/...` paths in MySQL `SOURCE` instructions. Replace with relative paths.
2. **Apply & Verify Pending Supabase Hardening Migration:**
   - Confirm target Supabase project reference and apply [`supabase/migrations/20261028000001_profiles_limit_self_writable_columns.sql`](supabase/migrations/20261028000001_profiles_limit_self_writable_columns.sql) so `authenticated` users cannot self-modify privileged profile columns.
3. **Verify Live Build & Authenticated Flows After Recent Commits:**
   - Run `npm ci && npm run build` locally to confirm the Nov 18–Dec 1 UI additions (`three`, `@react-three/fiber`, `framer-motion`, `SystemArchitecture.jsx`, `TeamMemberCard.jsx`) bundle cleanly.
   - Verify Supabase Auth Site URL / redirect allow-list and test authenticated login, callback, profile update, saved queries, and reading submission with a non-production test account.

### Medium Priority (Documentation & Config Alignment)
4. **Update Stale Route Counts, Chunk Names & Tree in `README.md` and `architectureData.js`:**
   - [`src/App.jsx`](src/App.jsx) defines **16 route entries** (15 unique UI paths including `/system-architecture`, plus `/settings` alias and `*` fallback), whereas [`README.md`](README.md#L35) and [`src/data/architectureData.js`](src/data/architectureData.js#L170) still say **"14 routes"**.
   - [`README.md`](README.md#L489) lists obsolete chunk names (`react-vendor`, `map-vendor`, `chart-vendor`, `supabase-vendor`, `icons-vendor`) instead of the actual [`vite.config.js`](vite.config.js#L33-L46) chunks (`vendor-charts`, `vendor-three`, `vendor-maps`, `vendor-supabase`, `vendor-framework`).
   - [`README.md`](README.md) omits `three`, `@react-three/fiber`, and `framer-motion` from its Technology Stack, omits the 3rd Supabase migration (`20261028000001`), omits `DBMS Presentation/` and `.github/workflows/frontend-ci.yml` from its Repository Structure tree, and lists `Heat Shield Master Dataset.csv` inside `Phase 1 - EDADV Presentation/` (it resides in `Datasets/datasets/`).
5. **Align Node.js Version Across Configs:**
   - Currently mismatched across [`package.json`](package.json#L12) (`>=18.0.0`), [`.github/workflows/frontend-ci.yml`](.github/workflows/frontend-ci.yml#L20) (`20`), [`render.yaml`](render.yaml#L41) (`20.18.0`), and [`netlify.toml`](netlify.toml#L6) (`24`). Standardize on a single LTS target (e.g., Node 20 or 22/24).
6. **Audit Large Tracked CSVs vs. `.gitignore` Policy:**
   - [`Datasets/datasets/Heat Shield Master Dataset.csv`](Datasets/datasets/Heat%20Shield%20Master%20Dataset.csv), [`Phase 1 - EDADV Presentation/`](Phase%201%20-%20EDADV%20Presentation/) CSVs, and [`DBMS Presentation/dataset/`](DBMS%20Presentation/dataset/) CSVs (four files with 150,001 lines each) are present in the working tree despite `.gitignore` comments stating large simulation CSV dumps are excluded. Confirm intentionally tracked vs. ignored deliverables to avoid repository bloat.

### Lower Priority (Accessibility & Polish)
7. **Add Skip-to-Content Link:** [`src/components/layout/PageLayout.jsx`](src/components/layout/PageLayout.jsx) still lacks an accessible skip-navigation link targeting `<main>`.
8. **Review Remaining Inline `style={{...}}` Usages:** 28 inline `style={{...}}` occurrences exist across 9 files in `src/` (mostly dynamic motion/3D/hover transforms in `CircuitBoard.jsx` and `HoverTransition.jsx`, plus a few static styles in `EDADVResearchSection.jsx`, `Home.jsx`, `TeamMemberCard.jsx`, `HeatMapLegend.jsx`, `LocationFields.jsx`, and `SubmitReading.jsx`).
9. **Add Lint / Smoke-Test Scripts:** Adding ESLint + a basic route/render smoke check to `package.json` and `frontend-ci.yml` will catch regressions automatically on PRs.
10. **Document Community Submission Moderation Workflow:** `heat_readings` inserts default to `pending`, so documenting the admin/reviewer verification procedure in `README.md` or `docs/` completes the operational loop.

---

## 7. Summary Conclusion

HeatShield (Team TF-141) has matured into a complete, well-structured, multi-disciplinary capstone repository spanning a 15-path React/Vite/Supabase web platform with Light/Dark theming and interactive 2D/3D visualizations, a formally normalized BCNF/3NF MySQL & PostgreSQL database suite, and a statistically validated EDADV research pipeline with full presentation decks for both DBMS and EDADV tracks. Resolving the minor path/documentation drift, aligning Node versions, running a clean `npm ci && npm run build`, and applying/testing the pending `profiles` column-grant migration on Supabase will bring the project to full submission and release readiness.
