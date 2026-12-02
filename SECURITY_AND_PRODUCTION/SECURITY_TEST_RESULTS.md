# HeatShield — Security & Reliability Test Results

**Date:** 2026-12-01  
**Environment:** Windows local workspace (`Node.js v24.18.0`, `Vite 7.3.8`)

---

## Executed Checks & Observed Results

| Test / Check | Method | Result | Status | Evidence & Notes |
|---|---|---|---|---|
| **Dependency Vulnerability Scan** | `npm audit --json` (after removing unused `@supabase/ssr`, running `npm audit fix`, upgrading `react-router-dom` to `^7.18.7` and `vite` to `^7.3.8`) | `0` vulnerabilities (`0` critical, `0` high, `0` moderate, `0` low) across 265 total deps (`83` prod, `183` dev) | **PASS** | Resolved all 5 initial advisories (`vite`, `esbuild`, `react-router`, `postcss-selector-parser`). |
| **Production Build** | `npm run build` | Exit code `0`, built in `8.56s`, `2727 modules transformed`, `sourcemap: false` | **PASS** | Verified `dist/theme-init.js` emitted (`True`) and zero `unpkg.com` URLs in `dist/`. |
| **Open Redirect Sanitization** | Node assertion script on `sanitizeInternalRedirect()` (`src/utils/authRedirect.js`) | `//evil.com`, `/\evil.com`, `https://evil.com`, `javascript:alert(1)` all safely rejected to `/profile`; valid internal paths preserved | **PASS** | Executed via `node --input-type=module`. |
| **Strong Password Validation** | Node assertion script on `validateStrongPassword()` (`src/utils/authErrors.js`) | Rejected short (`1234567`), missing-digit (`Abcdefgh`), and common weak passwords (`password123`, `Password123`); accepted `SolapurThermal2026` | **PASS** | Executed via `node --input-type=module`. |
| **Error Sanitization & Enumeration** | Node assertion script on `sanitizeDatabaseError()` and `mapAuthError()` | Raw Postgres constraint/table names suppressed; `User already registered` returns neutral message; `Email not confirmed` & `Invalid login credentials` return identical message | **PASS** | Executed via `node --input-type=module`. |
| **DOM XSS & Unsafe Sinks Scan** | `rg` across `src/` and `index.html` | Zero occurrences of `dangerouslySetInnerHTML`, `innerHTML`, `outerHTML`, `eval(`, `new Function`, `document.write` | **PASS** | `window.open` only in `NewsletterBookshelf.jsx:871` with protocol check + `noopener,noreferrer`. |
| **Secrets & Git History Scan** | `rg` across source/configs/docs + `git log --all --stat -- .env*` + `.env` key-length check | Zero leaked secrets, private keys, or `SERVICE_ROLE_KEY` in repo or Git history; `.env` holds only `VITE_SUPABASE_URL`, `VITE_SUPABASE_PUBLISHABLE_KEY`, `VITE_AUTH_REDIRECT_URL`, `VITE_SITE_URL` | **PASS** | Secrets values never printed. |
| **Live Supabase DB & Edge Function Execution** | Not executed against live hosted Supabase cloud project | Not tested at runtime (requires live Supabase DB migration push & Turnstile/SMTP credentials) | **NOT TESTED** | SQL syntax & RLS logic verified statically; run `supabase db push` or SQL Editor on target project to verify live execution. |
| **Live Browser Visual & Header Inspection** | Chrome DevTools remote debugging unavailable on host (`DevToolsActivePort` missing) | Not tested in live browser | **NOT TESTED** | Visual layout preserved via zero UI/CSS redesign; verify CSP/headers via `curl -I` and interactive flows in browser after deploy. |
