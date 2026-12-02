# HeatShield — Master Security Audit Report

**Project:** HeatShield — Urban Heat Exposure Analysis & Cooling Intelligence Platform  
**Team:** TF-141 (`MIT Vishwaprayag University, Solapur, Maharashtra, India`)  
**Audit Date:** 2026-12-01  
**Deliverables Folder:** [`SECURITY_AUDIT/`](.)

---

## 1. Executive Summary

HeatShield is a React 18 + Vite 5 single-page application backed by Supabase Cloud PostgreSQL, Supabase Auth (GoTrue), and PostgREST. Across the codebase, key security fundamentals are well-constructed: no secrets or `SUPABASE_SERVICE_ROLE_KEY` credentials exist in client code or Git history; Row Level Security (RLS) is enabled across all 6 tables; frontend rendering uses React JSX escaping without `dangerouslySetInnerHTML`; and production source maps are disabled.

At the same time, **4 High-severity** and **7 Medium-severity** findings block an unrestricted public production launch:
- Unthrottled `anon` `INSERT` on `contact_messages` (storage/spam DoS).
- Unbounded `user_settings.preferences` JSONB, missing `heat_index_c` bounds, and missing submission rate limits on `heat_readings`.
- Setup documentation omitting the `20261028000001` `profiles.role` privilege-escalation patch.
- `vite`/`esbuild` dev toolchain advisories (`GHSA-587h-7wmj-h5pm` etc.) and `react-router` production CVEs (`GHSA-wrjc-x8rr-h8h6`, `GHSA-337j-9hxr-rhxg`).
- Missing verified-email enforcement (`requireVerifiedEmail = false`), weak password-update session boundary (`/reset-password`), mass assignment in `updateSettings()`, incomplete CSP/HSTS headers across deployment configs, account enumeration, and unpinned `search_path` on `SECURITY DEFINER` triggers.

See [EXECUTIVE_SUMMARY.md](EXECUTIVE_SUMMARY.md) for the complete executive briefing.

---

## 2. Project Security Overview

### Technology Stack
- **Frontend:** React 18.3.1, Vite 5.4.21, React Router DOM 6.30.6, Tailwind CSS 3.4.19, Leaflet 1.9.4, Recharts 2.15.4, Three.js 0.187.0, Framer Motion 14.14.0.
- **Backend / Database:** Supabase Cloud PostgreSQL (`@supabase/supabase-js` 2.118.0), PostgREST, GoTrue Auth, 3 SQL migrations in `supabase/migrations/`.
- **ETL Scripts (Local Admin):** `scripts/importMasterDataset.js` (Node.js) and `scripts/import_master_dataset.py` (Python).
- **Hosting Targets:** Netlify (`netlify.toml`), Vercel (`vercel.json`), Render (`render.yaml`).

### Attack Surface
- **14 SPA Routes (`src/App.jsx`):** Public research routes (`/`, `/dashboard`, `/heat-map`, `/explore-data`, `/methodology`, `/system-architecture`, `/team`, `/contact`), Auth routes (`/login`, `/register`, `/forgot-password`, `/reset-password`, `/auth/callback`), and Protected routes (`/submit-reading`, `/profile`, `/settings`).
- **Externally Accessible Supabase Surfaces (via public `VITE_SUPABASE_URL` + `VITE_SUPABASE_PUBLISHABLE_KEY`):**
  - GoTrue endpoints (`/auth/v1/signup`, `/token`, `/recover`, `/resend`, `/user`, `/logout`)
  - PostgREST tables (`heatshield_master` [anon/auth SELECT], `contact_messages` [anon/auth INSERT], `profiles`, `user_settings`, `heat_readings`, `saved_analyses` [auth RLS])
- **Third-Party External Origins:** Google Fonts (`fonts.googleapis.com`, `fonts.gstatic.com`), OpenStreetMap (`*.tile.openstreetmap.org`), CARTO (`*.basemaps.cartocdn.com`), and `unpkg.com` (Leaflet marker icons).

---

## 3. Security Scorecard

See [SECURITY_SCORECARD.md](SECURITY_SCORECARD.md) for full methodology and evidence notes.

| Category | Score (/100) | Rating |
|---|---:|---|
| Secrets Management | 92 | Strong |
| Frontend Security | 82 | Good |
| Data Protection | 78 | Good |
| Authorization | 74 | Moderate–Good |
| Database Security | 68 | Moderate |
| Authentication | 66 | Moderate |
| API Security | 65 | Moderate |
| Dependencies | 64 | Moderate |
| Configuration | 62 | Moderate |
| Logging & Monitoring | 55 | Needs Work |
| **Overall Weighted Average** | **70.6** | **Moderate** |

---

## 4. Vulnerability Findings & Summary Table

Full technical evidence, impact, and verification steps are documented in [VULNERABILITY_FINDINGS.md](VULNERABILITY_FINDINGS.md).

| ID | Vulnerability | Severity | Affected Area | Status |
|---|---|---|---|---|
| **HS-SEC-001** | Unthrottled `anon` & `authenticated` `contact_messages` inserts (Spam / Storage DoS) | 🟠 High | `20261020000001_heatshield_backend.sql`, `Contact.jsx` | Open (Audit Phase) |
| **HS-SEC-002** | Unbounded `user_settings.preferences` JSONB, missing `heat_index_c` bounds, unthrottled `heat_readings` | 🟠 High | `20261020000001_heatshield_backend.sql`, `SubmitReading.jsx` | Open (Audit Phase) |
| **HS-SEC-003** | Manual setup docs omit `20261028000001` (`profiles.role` escalation fix) | 🟠 High | `README.md`, `docs/SUPABASE_SETUP.md` | Open (Audit Phase) |
| **HS-SEC-004** | `vite` (`<=6.4.3`) & `esbuild` (`<=0.24.2`) dev-server / Windows vulnerabilities | 🟠 High | `package.json`, `package-lock.json` | Open (Audit Phase) |
| **HS-SEC-005** | `react-router-dom` / `react-router` open-redirect bypass & SSR hydration CVEs | 🟡 Medium | `package.json`, `package-lock.json` | Open (Audit Phase) |
| **HS-SEC-006** | `/reset-password` allows password change for any session + weak `config.toml` auth defaults | 🟡 Medium | `ResetPassword.jsx`, `supabase/config.toml` | Open (Audit Phase) |
| **HS-SEC-007** | Mass assignment in `AuthContext.updateSettings()` & table-wide `user_settings` UPDATE grant | 🟡 Medium | `AuthContext.jsx`, `20261020000001_heatshield_backend.sql` | Open (Audit Phase) |
| **HS-SEC-008** | Email verification not enforced (`requireVerifiedEmail = false` + missing RLS check) | 🟡 Medium | `ProtectedRoute.jsx`, `App.jsx`, `20261020000001` | Open (Audit Phase) |
| **HS-SEC-009** | Incomplete CSP (`frame-ancestors` only on Netlify) & missing security headers on Vercel/Render | 🟡 Medium | `netlify.toml`, `vercel.json`, `render.yaml` | Open (Audit Phase) |
| **HS-SEC-010** | Account enumeration on registration & login error messages | 🟡 Medium | `Register.jsx`, `Login.jsx`, `authErrors.js` | Open (Audit Phase) |
| **HS-SEC-011** | `localStorage` JWT storage & commented-out session timeouts | 🟡 Medium | `supabaseClient.js`, `supabase/config.toml` | Open (Audit Phase) |
| **HS-SEC-012** | `SECURITY DEFINER` PostgreSQL functions lack explicit `SET search_path` | 🟡 Medium | `20261020000001_heatshield_backend.sql` | Open (Audit Phase) |
| **HS-SEC-013** | Missing `profiles` length/`https://` URL checks & exception swallowing in `handle_new_user()` | 🔵 Low | `20261020000001_heatshield_backend.sql` | Open (Audit Phase) |
| **HS-SEC-014** | Client validation gaps, raw DB error leakage, `ErrorBoundary` error output & `redirectPath` check | 🔵 Low | `SubmitReading.jsx`, `Contact.jsx`, `Profile.jsx`, `ErrorBoundary.jsx`, `Login.jsx` | Open (Audit Phase) |
| **HS-SEC-015** | External CDN assets without SRI, `postcss-selector-parser` CVE, unused `@supabase/ssr`, Node drift | 🔵 Low / ⚪ Info | `index.html`, `LocationFields.jsx`, `package.json` | Open (Audit Phase) |

---

## 5. Immediate Actions, Medium-Term & Long-Term Roadmap

- **Immediate Actions:** Secure `contact_messages` via CAPTCHA + Edge Function; add `user_settings.preferences` & `heat_readings.heat_index_c` DB bounds + column-level grants; verify & document migration `20261028000001`; enforce verified email & recovery-session checks.
- **Medium-Term Improvements:** Deploy full CSP + HSTS across Netlify/Vercel/Render; upgrade `vite` & `react-router-dom`; pin `SET search_path = ''` on `SECURITY DEFINER` functions; eliminate account enumeration.
- **Long-Term Recommendations:** Add CI security gates (`npm audit`, Gitleaks, Dependabot), centralize Supabase audit monitoring, bundle external map/font assets locally, and consider BFF/`HttpOnly` cookies for higher-sensitivity workloads.

See [REMEDIATION_PLAN.md](REMEDIATION_PLAN.md) and [SECURITY_CHECKLIST.md](SECURITY_CHECKLIST.md) for detailed implementation steps.

---

## 6. Sub-Reports Index

- [EXECUTIVE_SUMMARY.md](EXECUTIVE_SUMMARY.md)
- [SECURITY_SCORECARD.md](SECURITY_SCORECARD.md)
- [VULNERABILITY_FINDINGS.md](VULNERABILITY_FINDINGS.md)
- [AUTHENTICATION_AUDIT.md](AUTHENTICATION_AUDIT.md)
- [API_SECURITY_AUDIT.md](API_SECURITY_AUDIT.md)
- [DEPENDENCY_AUDIT.md](DEPENDENCY_AUDIT.md)
- [REMEDIATION_PLAN.md](REMEDIATION_PLAN.md)
- [SECURITY_CHECKLIST.md](SECURITY_CHECKLIST.md)

---

## 7. Final Verdict

- **Is the website safe to deploy as an academic demonstration?**  
  **Yes, for controlled academic demonstration** (with simulation disclaimers intact and `heatshield_master` read-only), provided `20261028000001` is applied on the live Supabase instance.
- **Is it safe to handle real user data in open public production right now?**  
  **Not without Phase 1 fixes.** Leaving `anon` `contact_messages` open without CAPTCHA/rate limiting, `user_settings.preferences` unbounded, email verification un-enforced on `heat_readings`, and `/reset-password` lacking recovery/re-auth validation creates realistic abuse and account-takeover risks.
- **Biggest risks:** (1) Unauthenticated `contact_messages` & unthrottled `heat_readings` database flooding (`HS-SEC-001`, `HS-SEC-002`); (2) potential `profiles.role` escalation if `20261028000001` was skipped during manual SQL setup (`HS-SEC-003`); (3) weak password-change & unverified-email boundaries (`HS-SEC-006`, `HS-SEC-008`); (4) `react-router` / `vite` advisories and missing full CSP/HSTS (`HS-SEC-004`, `HS-SEC-005`, `HS-SEC-009`).
- **What must be fixed before production:** All **Immediate Actions** in [REMEDIATION_PLAN.md](REMEDIATION_PLAN.md) plus upgrading `react-router-dom` / `vite` and deploying a full CSP + HSTS header policy.
- **What security measures are currently working well:** Zero leaked secrets (`SERVICE_ROLE_KEY` strictly server/CLI-only), RLS enabled across all tables, strict owner isolation (`auth.uid() = user_id`), write-only `contact_messages` privacy, zero DOM XSS sinks, disabled production source maps, and CSV formula sanitization.
- **Next security priority:** Verify `20261028000001` on live Supabase, lock down `contact_messages` & `user_settings`/`heat_readings` bounds/throttling, and enforce verified-email + `/reset-password` session checks.
