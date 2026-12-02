# HeatShield — Ongoing Security & Production Checklist

## Pre-Release Verification
- [ ] All 4 SQL migrations (`20261020000001`, `20261020000002`, `20261028000001`, `20261201000001`) applied to live Supabase project
- [ ] Supabase Auth: **Confirm email = ON**
- [ ] Supabase Auth: **Minimum password length >= 8** with complexity rules enabled
- [ ] Supabase Auth: **Secure password change = ON** and session timebox/inactivity timeouts configured
- [ ] Supabase Auth: **Redirect URLs** restricted to exact production/local callback & reset-password origins (no wildcards)
- [ ] Hosting environment variables contain **only** `VITE_SUPABASE_URL` and `VITE_SUPABASE_PUBLISHABLE_KEY` (zero `SERVICE_ROLE_KEY`)
- [ ] `npm audit --audit-level=high` exits `0`
- [ ] `npm run build` exits `0` with `sourcemap: false`
- [ ] Security headers (`CSP`, `HSTS`, `X-Content-Type-Options`, `X-Frame-Options: DENY`, `Referrer-Policy`, `Permissions-Policy`) verified via `curl -I` on deployed URL

## Operational & Ongoing Maintenance
- [ ] Review Dependabot / `npm audit` monthly and patch dependencies promptly
- [ ] Test database backup restoration on a non-production staging instance before major releases
- [ ] Review Supabase Auth logs & `contact_messages` queue regularly for spam or anomalous login bursts
- [ ] Rotate `SUPABASE_SERVICE_ROLE_KEY` and administrator credentials if any team member access changes or exposure is suspected
- [ ] Confirm privacy policy contact details and retention terms before public promotion
