# HeatShield — Security & Reliability Implementation Guide

This document details the actual engineering controls implemented across the HeatShield codebase without altering the frontend visual design.

---

## 1. Authentication & Password Security
- **Provider:** Supabase Auth (GoTrue) with `flowType: 'pkce'`, `autoRefreshToken: true`, and `detectSessionInUrl: true` (`src/services/supabaseClient.js`).
- **Password Policy (`src/utils/authErrors.js`, `supabase/config.toml`):**
  - `validateStrongPassword()` enforces `8–128` characters, uppercase, lowercase, and numeric characters, and rejects common weak passwords.
  - `supabase/config.toml` sets `minimum_password_length = 8`, `password_requirements = "lower_upper_letters_digits"`, `enable_confirmations = true`, and `secure_password_change = true`.
- **Login Brute-Force & Enumeration Protection (`src/pages/Login.jsx`, `src/pages/Register.jsx`, `src/utils/authErrors.js`):**
  - Progressive client-side exponential cooldown (`5s * 2^(attempts-5)`, capped at `60s`) after 5 consecutive failed attempts, complementing GoTrue server rate limits (`sign_in_sign_ups = 30` per 5m/IP).
  - Non-enumerating messages on `/register` (`identities.length === 0` no longer reveals account existence) and `/login` (`Invalid credentials or unverified email...`).
- **Password Reset Security (`src/pages/ResetPassword.jsx`, `src/pages/AuthCallback.jsx`, `src/context/AuthContext.jsx`):**
  - Requires `PASSWORD_RECOVERY` auth event state (or recovery callback state) before allowing password reset on `/reset-password`.
  - `AuthContext.updatePassword()` validates strength, verifies current password if not in recovery mode, and revokes all sessions (`supabase.auth.signOut({ scope: 'global' })`) upon password change.
  - `sanitizeInternalRedirect()` (`src/utils/authRedirect.js`) blocks `//`, `/\`, and cross-origin redirect paths.
- **MFA & Passkeys Groundwork:**
  - `[auth.mfa.totp]` is enabled in `supabase/config.toml` (`enroll_enabled = true`, `verify_enabled = true`). WebAuthn/Passkeys are not enabled in this static SPA (`[auth.webauthn]` commented in `config.toml`) and require Supabase Dashboard WebAuthn relying-party configuration before client enrollment UI is added.

---

## 2. Session Management & Privacy Controls
- **Idle Timeout (`src/context/AuthContext.jsx`):** Automatic local sign-out after `60 minutes` of user inactivity (`mousedown`, `keydown`, `touchstart`, `scroll`).
- **Session Revocation & Privacy Actions (`src/context/AuthContext.jsx`, `src/pages/Profile.jsx`, `20261201000001_security_hardening.sql`):**
  - **Sign Out All Devices:** Calls `supabase.auth.signOut({ scope: 'global' })`.
  - **Export Data:** Calls `supabase.rpc('export_my_account_data')` returning the user's own `profiles`, `user_settings`, `heat_readings`, `saved_analyses`, and `security_audit_logs` as JSON.
  - **Delete Account:** Invokes `supabase/functions/delete-account` (if deployed) to remove both `public.*` data and `auth.users`, falling back to `supabase.rpc('purge_my_account_data')` + global sign-out if no Edge Function is deployed.
- **Static SPA `localStorage` Note:** Because HeatShield is a pure static SPA (Netlify/Vercel/Render) without an SSR/BFF HTTP server, browser JS cannot set `HttpOnly` cookies. Risks are mitigated via PKCE, strict CSP (`script-src 'self'`), global sign-out on password change, and idle timeout.

---

## 3. Authorization, API & Database Hardening (`20261201000001_security_hardening.sql`)
- **Email Verification Enforcement:** `/submit-reading` enforces `<ProtectedRoute requireVerifiedEmail>` (`src/App.jsx`), and `enforce_heat_readings_guard()` rejects database inserts unless `auth.users.email_confirmed_at IS NOT NULL`.
- **Mass Assignment & Column-Level Grants:**
  - `AuthContext.updateProfile()` and `AuthContext.updateSettings()` strictly allowlist permitted fields and validate lengths/types/sizes.
  - PostgreSQL `REVOKE INSERT, UPDATE` + column-level `GRANT INSERT/UPDATE` lock `created_at`, `updated_at`, `profiles.role`, and `heat_readings.status`.
- **Schema Constraints & Triggers:**
  - `user_settings.preferences`: `octet_length <= 32768` bytes.
  - `heat_readings.heat_index_c`: `-20.0` to `120.0`; max `20` submissions/user/hour (`enforce_heat_readings_guard()`).
  - `saved_analyses`: max `100` rows/user (`enforce_saved_analyses_guard()`).
  - `contact_messages`: deduplication (5m), max `3` inquiries/email/hour, and global `anon` burst cap (`30` per 10m) via `enforce_contact_messages_guard()`, plus optional Turnstile Edge Function (`supabase/functions/submit-contact/index.ts`) and invisible honeypot (`src/pages/Contact.jsx`).
  - `profiles`: `full_name <= 120`, `affiliation <= 160`, `avatar_url <= 512` (`^https://`).
  - `SECURITY DEFINER` functions (`set_updated_at_timestamp`, `handle_new_user`, guards, RPCs) all pin `SET search_path = ''`.

---

## 4. Security Headers, CSP & Asset Integrity
- Moved inline theme script out of `index.html` into [`public/theme-init.js`](file:///f:/MIT%20VishwaPrayag%20University/3%20-%20Semester/FSD%20-%20DBMS%20-%20EDADV%20Combined%20Project - TF-141/public/theme-init.js) so CSP uses `script-src 'self'` with **zero `'unsafe-inline'`** or `'unsafe-eval'`.
- Unified strict headers across [`netlify.toml`](file:///f:/MIT%20VishwaPrayag%20University/3%20-%20Semester/FSD%20-%20DBMS%20-%20EDADV%20Combined%20Project%20-%20TF-141/netlify.toml), [`vercel.json`](file:///f:/MIT%20VishwaPrayag%20University/3%20-%20Semester/FSD%20-%20DBMS%20-%20EDADV%20Combined%20Project%20-%20TF-141/vercel.json), and [`render.yaml`](file:///f:/MIT%20VishwaPrayag%20University/3%20-%20Semester/FSD%20-%20DBMS%20-%20EDADV%20Combined%20Project%20-%20TF-141/render.yaml): HSTS, CSP, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy`, and `Permissions-Policy`.
- Bundled Leaflet marker icons locally in `src/components/submitReading/LocationFields.jsx` (eliminating `unpkg.com`).

---

## 5. Error Handling, Injection & Accessibility
- `sanitizeDatabaseError()` (`src/utils/authErrors.js`) prevents raw Postgres errors from reaching `Contact.jsx`, `SubmitReading.jsx`, and `Profile.jsx`.
- `ErrorBoundary.jsx` suppresses `this.state.error.toString()` in production (`import.meta.env.DEV` only).
- `ExploreData.jsx` `csvCell()` neutralizes leading `=`, `+`, `-`, `@`, `|`, `\t`, `\r`.
- `masterDataService.js` escapes `\`, `%`, `_` in `ilike` prefix filters.
- `PageLayout.jsx` adds an invisible-until-focused `Skip to main content` link (`#main-content`) for keyboard/screen-reader accessibility.
