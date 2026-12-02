# HeatShield — Actionable Security Remediation Checklist

## Immediate (Production Gate)
- [ ] Verify `20261028000001_profiles_limit_self_writable_columns.sql` is applied in the live Supabase database (`HS-SEC-003`)
- [ ] Update `README.md` and `docs/SUPABASE_SETUP.md` manual SQL instructions to include `20261028000001` (`HS-SEC-003`)
- [ ] Move `contact_messages` inserts behind a CAPTCHA + rate-limited Edge Function and revoke direct `anon` `INSERT` (`HS-SEC-001`)
- [ ] Add `octet_length(preferences::text) <= 32768` constraint on `public.user_settings` (`HS-SEC-002`)
- [ ] Add `heat_index_c` bounds `CHECK` and submission rate limiting on `public.heat_readings` (`HS-SEC-002`)
- [ ] Restrict `INSERT`/`UPDATE` on `user_settings`, `heat_readings`, and `saved_analyses` to column-level grants (`HS-SEC-002`, `HS-SEC-007`)
- [ ] Allowlist `['theme', 'units', 'preferences']` inside `AuthContext.updateSettings()` (`HS-SEC-007`)
- [ ] Enable `Confirm email = ON`, `secure_password_change = true`, `minimum_password_length >= 8`, and session timeouts in Supabase Dashboard & `supabase/config.toml` (`HS-SEC-006`, `HS-SEC-008`, `HS-SEC-011`)
- [ ] Enforce `requireVerifiedEmail` on `/submit-reading` and in `heat_readings` RLS (`HS-SEC-008`)
- [ ] Require `PASSWORD_RECOVERY` state or current-password re-auth on `/reset-password` (`HS-SEC-006`)

## Short-Term (Dependencies, Headers & Auth Hardening)
- [ ] Add complete `Content-Security-Policy`, `Strict-Transport-Security`, `X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options: DENY`, and `Permissions-Policy` to `netlify.toml`, `vercel.json`, and `render.yaml` (`HS-SEC-009`)
- [ ] Upgrade `vite` and `@vitejs/plugin-react` to resolve `launch-editor` / `esbuild` advisories (`HS-SEC-004`)
- [ ] Upgrade `react-router-dom` (`>=7.18.7`) and run `npm audit fix` for `postcss-selector-parser` (`HS-SEC-005`, `HS-SEC-015`)
- [ ] Pin `SET search_path = ''` on `set_updated_at_timestamp()` and `handle_new_user()` (`HS-SEC-012`)
- [ ] Replace account-exposing messages in `Register.jsx` and `Login.jsx` with neutral responses (`HS-SEC-010`)

## Long-Term (Defense-in-Depth & Hygiene)
- [ ] Add `CHECK` length limits and `https://` scheme validation on `profiles.avatar_url`, `full_name`, `affiliation` (`HS-SEC-013`)
- [ ] Sanitize raw Postgres/component errors in `SubmitReading.jsx`, `Contact.jsx`, `Profile.jsx`, and `ErrorBoundary.jsx` (`HS-SEC-014`)
- [ ] Validate `redirectPath` in `Login.jsx` and replace render-time `navigate()` with `<Navigate />` (`HS-SEC-014`)
- [ ] Remove unused `@supabase/ssr` dependency (`HS-SEC-015`)
- [ ] Bundle Leaflet marker icons locally (remove `unpkg.com`) and consider self-hosting fonts (`HS-SEC-015`)
- [ ] Escape `\` before `%`/`_` in `masterDataService.js` and add `\t`, `\r`, `|` guards in `ExploreData.jsx` `csvCell()` (`HS-SEC-015`)
- [ ] Add `npm audit` and secret scanning to `.github/workflows/frontend-ci.yml` and unify Node versions across all configs
