# HeatShield — Executive Security Summary

**Project:** HeatShield — Urban Heat Exposure Analysis & Cooling Intelligence Platform  
**Team:** TF-141 (`MIT Vishwaprayag University, Solapur, Maharashtra, India`)  
**Audit Type:** Full Codebase, Configuration, Database, Authentication & Dependency Security Assessment (Non-Destructive Static & Configuration Audit)  
**Audit Date:** 2026-12-01  

---

## 1. Overall Security Assessment

HeatShield exhibits **above-average foundational security engineering** for an academic web platform—most notably through its strict separation between browser-public Supabase keys (`VITE_SUPABASE_PUBLISHABLE_KEY`) and local-only `SUPABASE_SERVICE_ROLE_KEY` ingestion scripts, Row Level Security (RLS) across all PostgreSQL tables, zero `dangerouslySetInnerHTML` / DOM XSS sinks, disabled production source maps (`sourcemap: false`), and an explicit column-level grant migration (`20261028000001`) protecting `profiles.role`.

However, **the application is not yet hardened for an unrestricted production launch handling real user data at scale** without addressing several high- and medium-severity gaps:

1. **Unprotected Public & Authenticated Database Write Surfaces (DoS / Spam / Quota Exhaustion):**  
   - `public.contact_messages` permits unauthenticated (`anon`) and authenticated `INSERT` operations directly via PostgREST with **no rate limiting, CAPTCHA, or server-side Edge Function throttle**.  
   - `public.user_settings.preferences` (`JSONB`) has **no size constraint**, and `public.heat_readings` lacks `heat_index_c` bounds and submission rate limits.
2. **Manual Setup Documentation Drift (Potential Privilege Escalation):**  
   - Both `README.md` and `docs/SUPABASE_SETUP.md` omit the critical `20261028000001_profiles_limit_self_writable_columns.sql` migration from manual SQL Editor instructions. Any environment provisioned manually from those instructions leaves `profiles.role` self-escalation and timestamp tampering active.
3. **Production & Dev Dependency Vulnerabilities:**  
   - `npm audit --json` identified **5 advisories (1 High, 4 Moderate)**, including two moderate advisories in production dependency `react-router-dom` (`6.30.6` / `react-router`: backslash open-redirect bypass `GHSA-wrjc-x8rr-h8h6` and `deserializeErrors()` constructor injection `GHSA-337j-9hxr-rhxg`) and a high-severity `launch-editor` command/path issue in dev dependency `vite` (`5.4.21`).
4. **Authentication & Security Header Gaps:**  
   - `/reset-password` (`src/pages/ResetPassword.jsx`) allows any active session to change the password without re-authentication or strictly requiring a `PASSWORD_RECOVERY` flow, `ProtectedRoute` defaults `requireVerifiedEmail = false`, `Register.jsx` leaks account existence, and `vercel.json` / `render.yaml` / `netlify.toml` lack a full `Content-Security-Policy` (beyond `frame-ancestors 'none'` on Netlify) and `Strict-Transport-Security`.

---

## 2. Risk Distribution Summary

| Severity | Count | Key Areas Affected |
|---|---:|---|
| 🔴 **CRITICAL** | 0 | No hardcoded secrets, unauthenticated admin RCE, or open SQL injection found. |
| 🟠 **HIGH** | 4 | Unthrottled `anon` `contact_messages` spam/DoS; unbounded `user_settings.preferences` JSONB & `heat_readings` validation/rate gaps; manual SQL doc omission of `profiles.role` patch; `vite` dev toolchain advisories (`GHSA-587h-7wmj-h5pm` etc.). |
| 🟡 **MEDIUM** | 7 | `react-router` production CVEs; `updateSettings` mass assignment; weak password-change session checks & `config.toml` auth defaults; `requireVerifiedEmail = false`; incomplete CSP/HSTS across Netlify/Vercel/Render; account enumeration; `localStorage` JWT exposure surface & unpinned `SECURITY DEFINER` `search_path`. |
| 🔵 **LOW** | 3 | Missing `profiles` string length/URL-scheme checks & silent trigger exception catch; client validation & raw Postgres error exposure in UI; `Login.jsx` `redirectPath` validation & render-time navigation. |
| ⚪ **INFORMATIONAL** | 2 | External CDN assets without SRI + unused `@supabase/ssr` package; inconsistent Node runtime versions + CSV export hardening. |

---

## 3. Most Urgent Risks & Recommended Next Steps

1. **Immediate (Before Public Production):**
   - Route `contact_messages` and `heat_readings` writes through rate-limited Supabase Edge Functions (with Turnstile/hCaptcha for `anon` contact submissions) or PostgreSQL rate-limiting triggers, and add `octet_length(preferences::text) <= 32768` and `heat_index_c` bounds.
   - Update `README.md` and `docs/SUPABASE_SETUP.md` (and verify the live Supabase database) to ensure `20261028000001_profiles_limit_self_writable_columns.sql` is applied, and restrict `user_settings` / `heat_readings` to column-level `INSERT`/`UPDATE` grants.
   - Enforce email verification (`requireVerifiedEmail={true}` + RLS check on `email_confirmed_at`) and harden `/reset-password` + `auth.sessions` timeouts.
2. **Short-Term:**
   - Upgrade `react-router-dom` (`>=7.18.7` or patched release) and `vite` (`>=8.4.0` / latest patched branch) and deploy consistent security headers (CSP, HSTS, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`) across `netlify.toml`, `vercel.json`, and `render.yaml`.

---

## 4. Scope & Limitations Note

This audit was performed via **complete static codebase analysis, database migration/RLS inspection, configuration review, secret scanning, and `npm audit` dependency analysis**. No live production penetration tests or destructive attacks against the hosted Supabase instance were executed, and runtime Supabase Dashboard settings (such as live `enable_confirmations`, SMTP, or custom Auth URL allow-lists) cannot be verified solely from repository files.
