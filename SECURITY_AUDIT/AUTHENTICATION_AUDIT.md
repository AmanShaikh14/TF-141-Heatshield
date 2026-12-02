# HeatShield — Authentication & Session Security Audit

**Auth Provider:** Supabase Auth (GoTrue) via `@supabase/supabase-js` (`2.118.0`)  
**Audited Files:**  
- `src/services/supabaseClient.js`  
- `src/context/AuthContext.jsx`  
- `src/components/auth/ProtectedRoute.jsx`  
- `src/utils/authRedirect.js`, `src/utils/authErrors.js`  
- `src/pages/Login.jsx`, `Register.jsx`, `ForgotPassword.jsx`, `ResetPassword.jsx`, `AuthCallback.jsx`, `Profile.jsx`  
- `src/App.jsx`, `supabase/config.toml`, `supabase/migrations/20261020000001_heatshield_backend.sql`, `20261028000001_profiles_limit_self_writable_columns.sql`

---

## 1. Authentication Flow Matrix

| Flow | Implementation | Security Controls Present | Identified Gaps / Risks |
|---|---|---|---|
| **Registration (`/register`)** | `supabase.auth.signUp()` with `full_name` metadata and `getAuthRedirectUrl('/auth/callback')` | Client requires `password.length >= 8`; resend cooldown (`60s`); Supabase URL allow-list controls redirect | **Account enumeration**: `Register.jsx:76-79` explicitly exposes existing accounts (`identities.length === 0`); `config.toml:182` sets `minimum_password_length = 6` & `password_requirements = ""`. |
| **Email Verification (`/auth/callback`)** | `verifyOtp({ token_hash, type })`, PKCE `getSession()`, hash fallback; strips URL tokens via `history.replaceState` | Strips query/hash tokens from browser history; `next` only checks strict equality `next === '/reset-password'` | `enable_confirmations = false` in `supabase/config.toml:226` (must verify `ON` in live Supabase Dashboard); hash fragment fallback implies implicit tokens may still be accepted if enabled. |
| **Login (`/login`)** | `supabase.auth.signInWithPassword({ email, password })` | Rate-limited by GoTrue (`sign_in_sign_ups = 30` per 5m per IP in `config.toml:207`) | **Partial enumeration**: distinguishes `"Email not confirmed"` vs `"Invalid login credentials"`; `redirectPath` from `location.state?.from?.pathname` lacks relative-path regex validation; `navigate()` called inside render. |
| **Password Reset Request (`/forgot-password`)** | `supabase.auth.resetPasswordForEmail()` redirecting to `/reset-password` | Neutral UI message (`"If an account exists for ..."`) prevents enumeration on confirmation screen | `mapAuthError` could still leak upstream GoTrue error details if an error occurs before `submitted = true`. |
| **Password Update (`/reset-password`)** | `supabase.auth.updateUser({ password })` | Checks `password.length >= 8` and password confirmation match | **Weak session check**: checks `Boolean(session)` rather than requiring a `PASSWORD_RECOVERY` event or current password re-authentication (`secure_password_change = false` in `config.toml:228`). |
| **Logout (`Profile.jsx` / `AuthContext`)** | `supabase.auth.signOut()` + clears React state (`user`, `session`, `profile`, `settings`) | Clears client state & invokes GoTrue signOut | `localStorage` session token remains vulnerable to XSS prior to sign-out; no idle timeout configured (`[auth.sessions]` commented out). |

---

## 2. Route & Access Control Verification

| Route | Component | Guard | Findings |
|---|---|---|---|
| `/`, `/dashboard`, `/heat-map`, `/explore-data`, `/methodology`, `/system-architecture`, `/team`, `/contact` | Public pages | None (public) | Appropriate for public research views; `/contact` allows `anon` inserts into `contact_messages` without CAPTCHA/throttling. |
| `/login`, `/register`, `/forgot-password`, `/reset-password`, `/auth/callback` | Auth views | Public | `/reset-password` allows any authenticated session to change password without re-auth. |
| `/submit-reading` | `SubmitReading.jsx` | `<ProtectedRoute>` (`requireVerifiedEmail = false`) | Does **not** require verified email; falls back to "sandbox mode" only if unconfigured, but gated by `ProtectedRoute` when configured. |
| `/profile`, `/settings` | `Profile.jsx` | `<ProtectedRoute>` (`requireVerifiedEmail = false`) | Does **not** require verified email; displays `UNCONFIRMED` badge instead of blocking unverified sessions. |

---

## 3. Token, Cookie & Redirect Analysis

1. **Token Storage (`src/services/supabaseClient.js:64-70`):**  
   `persistSession: true`, `autoRefreshToken: true`, `storageKey: 'heatshield-auth-token'` (stores access + refresh JWTs in `localStorage`). Any XSS would allow immediate token theft (`HttpOnly` cookies are not used in this static SPA architecture).
2. **Redirect URL Construction (`src/utils/authRedirect.js`):**  
   Uses `VITE_AUTH_REDIRECT_URL` / `VITE_SITE_URL`, or falls back to `window.location.origin` (or hardcoded `https://heatshield-tf141.onrender.com`). Because Supabase enforces its own **Redirect URLs allow-list** server-side, an attacker cannot force Supabase to redirect to an arbitrary external domain—**provided** the Supabase Dashboard allow-list does not contain wildcard domains (`https://*`).
3. **Role Handling & Privilege Escalation:**  
   - `profiles.role` allows `('researcher', 'student', 'analyst', 'citizen_scientist')`.  
   - Client `AuthContext.updateProfile()` allowlists `['full_name', 'avatar_url', 'affiliation']`.  
   - Server-side `20261028000001_profiles_limit_self_writable_columns.sql` revokes table-wide `INSERT`/`UPDATE` and grants column-level `INSERT`/`UPDATE` excluding `role` and timestamps. **Critical caveat:** manual SQL setup docs (`README.md`, `docs/SUPABASE_SETUP.md`) currently fail to mention this migration.
4. **MFA & Captcha:**  
   MFA (`totp`, `phone`) and Auth CAPTCHA (`hcaptcha`/`turnstile`) are disabled in `supabase/config.toml` (lines 214–217, 297–317).

---

## 4. Priority Authentication Recommendations

1. **Enforce Verified Email** for telemetry submissions (`<ProtectedRoute requireVerifiedEmail>` + RLS `auth.jwt()->>'email_confirmed_at' IS NOT NULL` on `heat_readings` + Confirm Email `ON` in Supabase Dashboard).
2. **Harden `/reset-password` & Password Policy:** Track `PASSWORD_RECOVERY` event in `AuthContext`, enable `secure_password_change = true` in Supabase, enforce `minimum_password_length >= 8` (preferably 10–12) and character complexity in GoTrue.
3. **Eliminate Account Enumeration** in `Register.jsx` and `Login.jsx` by returning uniform neutral responses.
4. **Configure Session Lifetimes** (`timebox = "24h"`, `inactivity_timeout = "8h"`) and enable Bot/CAPTCHA protection (`Turnstile` / `hCaptcha`) on signup/login/password-reset.
