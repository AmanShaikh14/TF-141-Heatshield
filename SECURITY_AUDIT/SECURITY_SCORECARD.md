# HeatShield — Security Scorecard

> **Disclaimer:** Scores below (0–100) represent an evidence-based engineering assessment of the HeatShield codebase and configuration as inspected on `2026-12-01`. They are **not** a formal compliance certification (such as SOC 2, ISO 27001, or PCI-DSS).

---

## Scoring Methodology

Each category starts at **100** and is adjusted based on observed controls, confirmed vulnerabilities, weaknesses, and architectural gaps found in source code, SQL migrations, deployment manifests, and `npm audit`:
- **Critical Finding:** -30 to -40 points
- **High Finding:** -15 to -25 points
- **Medium Finding:** -7 to -14 points
- **Low Finding:** -2 to -6 points
- **Verified Strong Controls:** Retain baseline / mitigate severity where defense-in-depth exists.

---

## Category Scores

| # | Category | Score | Rating | Primary Drivers (Evidence-Based) |
|---:|---|---:|---|---|
| 1 | **Secrets Management** | **92 / 100** | Strong | Zero secrets in `src/`, `public/`, `dist/`, or Git history; `.gitignore` protects `.env*`; `.env` contains only public `VITE_SUPABASE_URL` & `VITE_SUPABASE_PUBLISHABLE_KEY` (`sb_publi...`). Minor deduction for manual setup docs relying on operator discipline for `SUPABASE_SERVICE_ROLE_KEY`. |
| 2 | **Frontend Security** | **82 / 100** | Good | React JSX auto-escaping; zero `dangerouslySetInnerHTML`/`eval`; `sourcemap: false`; `noopener,noreferrer` + protocol check on `window.open`; CSV formula-injection neutralization. Deductions for raw Postgres `err.message` display in forms, `ErrorBoundary` rendering `error.toString()`, `redirectPath` sanitization gap, and CDN assets without SRI. |
| 3 | **Database Security** | **68 / 100** | Moderate | RLS enabled on all 6 tables; `REVOKE ALL` baseline; `20261028000001` column-level `profiles` protection. Deductions for unthrottled `anon` `contact_messages` inserts, unbounded `user_settings.preferences` JSONB, missing `heat_index_c` CHECK, missing `SET search_path` on `SECURITY DEFINER` functions, and docs omitting `20261028000001`. |
| 4 | **Authentication** | **66 / 100** | Moderate | Uses Supabase GoTrue with PKCE/token-hash verification and URL token stripping (`AuthCallback.jsx`). Deductions for `/reset-password` accepting any session without re-auth, `requireVerifiedEmail = false` default, account enumeration in `Register.jsx`/`Login.jsx`, weak `config.toml` defaults (`minimum_password_length = 6`, `secure_password_change = false`, `enable_confirmations = false`), and `localStorage` token storage. |
| 5 | **Authorization** | **74 / 100** | Moderate–Good | Strong owner-scoped RLS (`auth.uid() = user_id`) prevents cross-user IDOR on `profiles`, `user_settings`, `heat_readings`, and `saved_analyses`; `heat_readings` prevents browser status escalation (`status = 'pending'`). Deductions for docs omitting `20261028000001`, table-level UPDATE grants on `user_settings`/`heat_readings`, and lack of verified-email enforcement in RLS. |
| 6 | **API Security** | **65 / 100** | Moderate | Parameterized PostgREST queries; strict sort-column allowlist (`MASTER_EXPLORE_SORT_FIELDS`); `ilike` wildcard escaping. Deductions for zero rate-limiting / anti-spam on `contact_messages` and `heat_readings`, mass assignment in `updateSettings()`, and unvalidated optional `VITE_API_BASE_URL` JSON responses. |
| 7 | **Dependencies** | **64 / 100** | Moderate | Lean runtime stack (22 direct packages) with lockfile present. Deductions for 5 `npm audit` advisories (1 High in `vite` dev toolchain; 4 Moderate across `react-router-dom`/`react-router`, `esbuild`, `postcss-selector-parser`) and unused `@supabase/ssr` dependency. |
| 8 | **Configuration** | **62 / 100** | Moderate | `netlify.toml` includes basic headers (`X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options`, `Permissions-Policy`, `frame-ancestors`). Deductions for missing full CSP (`default-src`, `script-src`, `connect-src`) and HSTS, zero headers in `vercel.json`, incomplete headers in `render.yaml`, and Node version inconsistency across configs. |
| 9 | **Data Protection** | **78 / 100** | Good | Clear separation of synthetic simulation corpus (`heatshield_master`) vs. user submissions (`heat_readings`); `contact_messages` strictly write-only from client (`SELECT` revoked). Deductions for `localStorage` session token exposure risk, missing length/scheme checks on `profiles`, and lack of idle/absolute session timeouts in `config.toml`. |
| 10 | **Logging & Monitoring** | **55 / 100** | Needs Work | `handle_new_user()` emits `RAISE WARNING`; client logs `console.error`/`console.warn` locally. Deductions for lack of centralized security event logging, audit trails for failed logins/submissions, rate-limit alerting, and exception swallowing in `handle_new_user()`. |

---

## Aggregate Weighted Score

**Overall Readiness Score:** **70.6 / 100** *(Academic Prototype: Strong; Public Production Readiness: Requires Remediation of High/Medium Gaps)*
