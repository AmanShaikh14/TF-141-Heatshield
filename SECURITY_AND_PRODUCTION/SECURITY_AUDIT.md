# HeatShield — Security Audit & Remediation Summary

**Project:** HeatShield — Urban Heat Exposure Analysis & Cooling Intelligence Platform  
**Team:** TF-141 (`MIT Vishwaprayag University, Solapur, Maharashtra, India`)  
**Audit & Upgrade Date:** 2026-12-01  

---

## 1. Current Security Architecture

HeatShield is a **React 18.3 + Vite 7.3 SPA** backed by **Supabase Cloud PostgreSQL 15+**, **Supabase Auth (GoTrue)**, and **PostgREST**, hosted as a static SPA on Netlify, Vercel, or Render.
- **Browser Client:** Uses `VITE_SUPABASE_URL` and `VITE_SUPABASE_PUBLISHABLE_KEY` only, configured with `flowType: 'pkce'`, `detectSessionInUrl: true`, and `autoRefreshToken: true` (`src/services/supabaseClient.js`).
- **Data Access Layer:** All queries run through parameterized PostgREST builders (`@supabase/supabase-js`) or `SECURITY DEFINER` RPCs; Row Level Security (RLS) isolates user-owned records (`auth.uid() = user_id`), while `heatshield_master` is strictly read-only for `anon`/`authenticated`.
- **Admin Batch Ingestion:** `scripts/importMasterDataset.js` and `scripts/import_master_dataset.py` run locally using `SUPABASE_SERVICE_ROLE_KEY`, strictly outside browser bundles.

---

## 2. Threat Model & Attack Surface

- **External Entry Points:**
  - 14 client routes (`src/App.jsx`), including public research views, auth flows (`/login`, `/register`, `/forgot-password`, `/reset-password`, `/auth/callback`), and protected user views (`/submit-reading`, `/profile`, `/settings`).
  - Public PostgREST tables (`heatshield_master` `SELECT`, `contact_messages` `INSERT`), authenticated RLS tables (`profiles`, `user_settings`, `heat_readings`, `saved_analyses`, `security_audit_logs`), and GoTrue endpoints.
  - External third-party origins: Google Fonts, OpenStreetMap/CARTO map tiles, and optional `VITE_API_BASE_URL`.
- **Primary Threat Actors:** Unauthenticated spam/DoS bots targeting public forms (`contact_messages`), credential-stuffing/enumeration attackers against GoTrue, malicious authenticated users attempting privilege escalation (`profiles.role`), mass assignment, or quota exhaustion (`heat_readings`, `user_settings.preferences`), and supply-chain/XSS risks.

---

## 3. Vulnerabilities Identified & Remediation Status

| ID | Vulnerability | Severity | Evidence / Affected Files | Status |
|---|---|---|---|---|
| **HS-SEC-001** | Unthrottled `anon` & `authenticated` `contact_messages` inserts (Spam / Storage DoS) | 🟠 High | `20261020000001_heatshield_backend.sql`, `Contact.jsx` | **Fixed in Repo** (`enforce_contact_messages_guard()` trigger + honeypot + cooldown + optional `submit-contact` Turnstile Edge Function; DB migration pending cloud apply) |
| **HS-SEC-002** | Unbounded `user_settings.preferences` JSONB, missing `heat_index_c` bounds, unthrottled `heat_readings` | 🟠 High | `20261020000001_heatshield_backend.sql`, `SubmitReading.jsx` | **Fixed in Repo** (32 KB `preferences` cap, `heat_index_c` bounds, rate-limit triggers, column-level grants in `20261201000001_security_hardening.sql`) |
| **HS-SEC-003** | Manual setup docs omitted `20261028000001` (`profiles.role` escalation patch) | 🟠 High | `README.md`, `docs/SUPABASE_SETUP.md` | **Fixed** (Both docs updated to list all 4 migrations sequentially; verify live Supabase project) |
| **HS-SEC-004** | `vite` (`<=6.4.3`) & `esbuild` (`<=0.24.2`) dev/Windows advisories (`GHSA-587h-7wmj-h5pm`, etc.) | 🟠 High | `package.json`, `package-lock.json` | **Fixed & Verified** (Upgraded `vite` to `^7.3.8`; `npm audit` = `0` vulnerabilities) |
| **HS-SEC-005** | `react-router` / `react-router-dom` CVEs (`GHSA-wrjc-x8rr-h8h6`, `GHSA-337j-9hxr-rhxg`) | 🟡 Medium | `package.json`, `package-lock.json` | **Fixed & Verified** (Upgraded `react-router-dom` to `^7.18.7`; `npm audit` = `0` vulnerabilities) |
| **HS-SEC-006** | Weak `/reset-password` session boundary + weak `supabase/config.toml` auth defaults | 🟡 Medium | `ResetPassword.jsx`, `AuthContext.jsx`, `supabase/config.toml` | **Fixed in Code/Config** (Requires `PASSWORD_RECOVERY` flow + revokes all sessions; `config.toml` hardened; verify Supabase Dashboard settings) |
| **HS-SEC-007** | Mass assignment in `AuthContext.updateSettings()` & table-wide `user_settings` grant | 🟡 Medium | `AuthContext.jsx`, `20261020000001` | **Fixed** (Client field allowlist + `32KB` check + column-level SQL grant) |
| **HS-SEC-008** | Email verification not enforced on `/submit-reading` (`requireVerifiedEmail = false`) | 🟡 Medium | `App.jsx`, `ProtectedRoute.jsx`, `20261201000001` | **Fixed** (`requireVerifiedEmail` enabled on `/submit-reading` + DB trigger checks `auth.users.email_confirmed_at IS NOT NULL`) |
| **HS-SEC-009** | Incomplete CSP (`frame-ancestors` only on Netlify) & missing headers on Vercel/Render | 🟡 Medium | `netlify.toml`, `vercel.json`, `render.yaml`, `index.html`, `public/theme-init.js` | **Fixed** (Strict CSP without `'unsafe-inline'` scripts + HSTS + `DENY` + `nosniff` + `Permissions-Policy`) |
| **HS-SEC-010** | Account enumeration on registration & login error messages | 🟡 Medium | `Register.jsx`, `Login.jsx`, `authErrors.js` | **Fixed & Verified** (Neutral responses prevent email probing) |
| **HS-SEC-011** | `localStorage` JWT storage & missing session timeouts | 🟡 Medium | `supabaseClient.js`, `AuthContext.jsx`, `supabase/config.toml` | **Mitigated** (60-min idle timeout, global sign-out on password change, strict CSP, PKCE; static SPA limitation documented) |
| **HS-SEC-012** | `SECURITY DEFINER` functions lacked `SET search_path` | 🟡 Medium | `20261020000001_heatshield_backend.sql` | **Fixed in Migration** (`20261201000001` sets `SET search_path = ''` + schema-qualified calls) |
| **HS-SEC-013** | Missing `profiles` field limits / `https://` `avatar_url` validation | 🔵 Low | `20261020000001`, `AuthContext.jsx`, `Profile.jsx` | **Fixed** (DB `CHECK` constraints + trigger & client validation) |
| **HS-SEC-014** | Client validation gaps, raw DB error leakage, `ErrorBoundary` stack exposure, open-redirect guard | 🔵 Low | `SubmitReading.jsx`, `Contact.jsx`, `Profile.jsx`, `ErrorBoundary.jsx`, `Login.jsx` | **Fixed & Verified** (`sanitizeDatabaseError`, `DEV`-only error details, `sanitizeInternalRedirect`) |
| **HS-SEC-015** | External `unpkg.com` Leaflet assets, `postcss-selector-parser` CVE, unused `@supabase/ssr`, Node drift | 🔵 Low | `LocationFields.jsx`, `package.json`, `render.yaml` | **Fixed & Verified** (Bundled Leaflet PNGs locally, removed `@supabase/ssr`, `npm audit fix`, Node `>=20.19.0`) |

---

## 4. Fixes Remaining (External / Cloud Deployment Actions)

1. Execute `supabase/migrations/20261201000001_security_hardening.sql` (and confirm `20261028000001` is applied) on the live Supabase Cloud project.
2. Confirm Supabase Dashboard Auth settings (`Confirm email: ON`, `Minimum password length: 8+`, password complexity, session timeouts, Redirect URLs allow-list, and optionally Enable TOTP MFA + Turnstile CAPTCHA).
3. Optionally deploy `supabase/functions/submit-contact` and `supabase/functions/delete-account` with required secrets if you want Edge-level CAPTCHA and full `auth.users` deletion.

---

## 5. Post-Upgrade Engineering Security Scorecard (Internal Assessment)

> Not a formal compliance certification. Scores reflect code/configuration state after repository upgrades (`2026-12-01`).

| Category | Score (/100) | Reasoning, Remaining Weaknesses & Improvements |
|---|---:|---|
| **Authentication** | **82** | Strong password validation, non-enumerating responses, PKCE flow, progressive login cooldown, and recovery-gated `/reset-password`; remaining gap: requires live Supabase Dashboard confirmation (`Confirm email`, Turnstile, TOTP MFA). |
| **Authorization** | **86** | Owner-scoped RLS across all user tables, column-level `INSERT`/`UPDATE` grants preventing `role`/timestamp tampering, `requireVerifiedEmail` on `/submit-reading` + DB trigger; pending live migration push. |
| **Session Security** | **76** | 60-min idle auto-signout, global session revocation on password change + `Sign Out All Devices`, PKCE flow; static SPA relies on `localStorage` instead of `HttpOnly` cookies (inherent without SSR/BFF server). |
| **API Security** | **84** | Allowlisted sort/update fields, escaped `ilike` wildcards, DB-level rate-limit & quota triggers, column grants; optional Turnstile Edge Function (`submit-contact`) awaits cloud deployment. |
| **Database Security** | **88** | RLS on all 6 tables, `SET search_path = ''` on `SECURITY DEFINER` functions, 32 KB JSONB cap, `heat_index_c` bounds, `security_audit_logs`; pending live cloud migration execution. |
| **Input Validation** | **85** | Client + PostgreSQL `CHECK` validation on temperatures, coordinates, lengths, `avatar_url` `https://` scheme, and internal redirect paths (`sanitizeInternalRedirect`). |
| **Secrets Management** | **95** | Zero secrets in `src/`, `public/`, `dist/`, or Git history; `SERVICE_ROLE_KEY` isolated to admin scripts & Edge Functions; `.env` strictly ignored. |
| **Frontend Security** | **90** | React JSX escaping, zero `dangerouslySetInnerHTML`/`eval`, `sourcemap: false`, local Leaflet assets (no `unpkg.com`), hardened CSV export, `DEV`-only error details, strict `script-src 'self'` CSP. |
| **Infrastructure Security** | **82** | Strict CSP, HSTS, `X-Frame-Options: DENY`, `nosniff`, `Permissions-Policy` unified across Netlify/Vercel/Render; DNS/WAF/CDN edge rules require live hosting setup. |
| **Dependency Security** | **95** | `npm audit` = **0 vulnerabilities** (`vite@7.3.8`, `react-router-dom@7.18.7`), unused `@supabase/ssr` removed, Node `>=20.19.0` aligned, CI audit step added. |
| **Privacy** | **84** | Minimal collection, `export_my_account_data()`, `purge_my_account_data()` + `delete-account` Edge Function, `PRIVACY_POLICY_DRAFT.md`; requires owner/legal review before public launch. |
| **Monitoring** | **72** | `public.security_audit_logs` records key account/submission events with RLS isolation; centralized alerting & Auth failure dashboards require Supabase Dashboard configuration. |
| **Backup & Recovery** | **78** | Comprehensive `BACKUP_AND_RECOVERY.md`, reproducible CSV ingestion, platform rollback steps; automated backup restoration drill not yet executed on staging. |
| **Accessibility** | **86** | Focus-visible outlines, `prefers-reduced-motion`, ARIA live regions/labels, keyboard-accessible cards, plus newly added invisible-until-focused `Skip to main content` link (`#main-content`). |
| **Reliability** | **84** | `ErrorBoundary` isolation, `AbortSignal.timeout` on optional API fetches, honest unavailable states, clean Vite 7 tree-shaken build (`8.56s`), Node runtime consistency. |

