# HeatShield — Prioritized Remediation Plan

This remediation plan outlines exact, minimal, non-destructive fixes ordered by priority. Per audit rules, **no application files were modified during the initial audit**; implement each phase only after review and approval.

---

## Phase 1 — Immediate Actions (Before Production / Public Exposure)

1. **Protect `contact_messages` Against Unauthenticated Spam & Storage DoS (`HS-SEC-001`)**
   - Deploy a Supabase Edge Function (`submit-contact`) that verifies a Cloudflare Turnstile / hCaptcha token and enforces per-IP rate limiting before inserting via `service_role`.
   - Revoke `INSERT ON public.contact_messages FROM anon, authenticated;` and drop `contact_messages_insert_anon` / `contact_messages_insert_authenticated` RLS insert policies so clients cannot bypass the Edge Function via direct PostgREST calls.

2. **Harden `user_settings`, `heat_readings`, and `saved_analyses` Database Constraints & Grants (`HS-SEC-002`, `HS-SEC-007`)**
   - Add a new migration:
     - `ALTER TABLE public.user_settings ADD CONSTRAINT check_preferences_size CHECK (octet_length(preferences::text) <= 32768);`
     - `ALTER TABLE public.heat_readings ADD CONSTRAINT check_heat_index_bounds CHECK (heat_index_c IS NULL OR (heat_index_c >= -20.0 AND heat_index_c <= 120.0));`
     - Replace table-wide `GRANT INSERT, UPDATE` on `user_settings`, `heat_readings`, and `saved_analyses` with **column-level grants** excluding `created_at`, `updated_at`, and `status` (where server-controlled).
     - Add a PostgreSQL trigger or rate-limit guard limiting `heat_readings` submissions per user per hour (or route through an Edge Function).
   - Update `AuthContext.updateSettings()` (`src/context/AuthContext.jsx:221`) to allowlist `['theme', 'units', 'preferences']`.

3. **Apply & Document `20261028000001_profiles_limit_self_writable_columns.sql` (`HS-SEC-003`)**
   - Verify on the live Supabase project that migration `20261028000001` has been executed.
   - Update `README.md` (`lines 584–585`) and `docs/SUPABASE_SETUP.md` (`lines 65–67`) so manual SQL Editor setups explicitly execute all three migrations in sequence (`20261020000001`, `20261020000002`, `20261028000001`).

4. **Enforce Verified Email & Harden Password Reset / Policy (`HS-SEC-006`, `HS-SEC-008`)**
   - In `src/App.jsx`, pass `requireVerifiedEmail` to `<ProtectedRoute requireVerifiedEmail>` for `/submit-reading` (and `/profile` if desired).
   - In RLS for `public.heat_readings` (`INSERT`), require `(auth.jwt()->>'email_confirmed_at') IS NOT NULL` (or `coalesce((auth.jwt()->>'email_confirmed_at'), '') <> ''`).
   - Enable Confirm Email (`ON`), `secure_password_change = true`, `minimum_password_length >= 8` with complexity requirements, and session timeouts (`timebox`, `inactivity_timeout`) in both Supabase Dashboard and `supabase/config.toml`.
   - Update `AuthContext.jsx` to track `PASSWORD_RECOVERY` event state so `/reset-password` requires a recovery session (or current password re-authentication).

---

## Phase 2 — Short-Term Security Hardening (Medium Priority)

5. **Deploy Consistent Security Headers & Complete CSP (`HS-SEC-009`)**
   - Expand `netlify.toml`, `vercel.json`, and `render.yaml` to uniformly enforce:
     - `Content-Security-Policy` with explicit `default-src 'self'`, `script-src 'self'`, `style-src 'self' 'unsafe-inline' https://fonts.googleapis.com` (or nonce/self-hosted fonts), `font-src 'self' https://fonts.gstatic.com`, `img-src 'self' data: https://*.tile.openstreetmap.org https://*.basemaps.cartocdn.com`, `connect-src 'self' https://*.supabase.co`, `object-src 'none'`, `base-uri 'self'`, `frame-ancestors 'none'`.
     - `Strict-Transport-Security: max-age=31536000; includeSubDomains`
     - `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: strict-origin-when-cross-origin`, `Permissions-Policy: camera=(), microphone=(), geolocation=(self)`.

6. **Upgrade Vulnerable Dependencies (`HS-SEC-004`, `HS-SEC-005`, `HS-SEC-015`)**
   - Run `npm audit fix` for `postcss-selector-parser`.
   - Upgrade `vite` (and `@vitejs/plugin-react`) to patched `vite` release to eliminate `launch-editor` / `esbuild` Windows & dev-server advisories.
   - Upgrade `react-router-dom` to `>=7.18.7` (with route regression testing) and remove unused `@supabase/ssr`.

7. **Pin `search_path` on `SECURITY DEFINER` Functions (`HS-SEC-012`)**
   - Create a migration altering `public.set_updated_at_timestamp()` and `public.handle_new_user()` to include `SET search_path = ''` and schema-qualified calls (`pg_catalog.now()`, `public.profiles`, `public.user_settings`).

8. **Eliminate Account Enumeration (`HS-SEC-010`)**
   - Update `Register.jsx` and `authErrors.js` to return neutral registration guidance when `identities.length === 0`, avoiding confirmation of existing email addresses.

---

## Phase 3 — Medium/Long-Term Maturity & Defense-in-Depth

9. **Input Constraints, Error Sanitization & Open-Redirect Hardening (`HS-SEC-013`, `HS-SEC-014`)**
   - Add `CHECK` constraints on `profiles` (`full_name`, `affiliation`, `avatar_url ~* '^https://'`).
   - Replace raw Postgres `err.message` strings in `SubmitReading.jsx`, `Contact.jsx`, and `Profile.jsx` with generic mapped messages.
   - Hide `this.state.error.toString()` in `ErrorBoundary.jsx` when `import.meta.env.PROD` is true.
   - Sanitize `redirectPath` in `Login.jsx` (`/^(?!\/\/|\/\\)\/[^\r\n]*$/`) and move auto-redirect out of render into `useEffect` / `<Navigate />`.
   - Bundle Leaflet marker assets locally (removing `unpkg.com` runtime dependency) and self-host Inter/JetBrains Mono/Material Symbols fonts.
   - Expand `csvCell` in `ExploreData.jsx` to also neutralize standalone leading `\t`, `\r`, and `|`, and escape `\` before `%`/`_` in `masterDataService.js`.

10. **Security Observability & CI/CD Gates**
    - Add Dependabot, `npm audit --audit-level=high`, and Gitleaks secret scanning to `.github/workflows/frontend-ci.yml`.
    - Enable Supabase audit logging / alerting for failed authentication bursts and anomalous table write rates.
    - Align Node.js runtime versions across `package.json`, `netlify.toml`, `render.yaml`, and `.github/workflows/frontend-ci.yml`.
