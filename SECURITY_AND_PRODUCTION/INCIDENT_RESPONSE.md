# HeatShield — Security Incident Response Guide

This guide defines immediate containment, investigation, recovery, and notification procedures for HeatShield maintainers.

---

## 1. Severity Triage
- **P1 (Critical):** Exposed `SUPABASE_SERVICE_ROLE_KEY`, database compromise, unauthorized admin/dashboard access, or malicious frontend deployment.
- **P2 (High):** Active spam/DoS flood against `contact_messages` or `heat_readings`, compromised user/maintainer account, or credential stuffing spike.
- **P3 (Medium/Low):** Dependency CVE disclosure, suspicious failed login spikes, or CSP violation alerts.

---

## 2. Playbooks by Scenario

### A. Exposed `SUPABASE_SERVICE_ROLE_KEY` or Database Password
1. **Contain Immediately:** Rotate the `service_role` key and database password in **Supabase Dashboard → Project Settings → API / Database**.
2. **Update Environments:** Update local `.env` (never `VITE_*`) and any Edge Function secrets.
3. **Audit Impact:** Inspect Supabase Database Logs, `auth.users`, `heatshield_master` row counts (`150,000`), and `heat_readings` for unauthorized writes or policy changes.
4. **Purge History (if committed to Git):** Rewrite history with `git filter-repo` / BFG Repo-Cleaner and force-push after coordinating with all contributors; assume any committed secret was compromised permanently.

### B. Suspected Database Breach or Unauthorized Data Access
1. **Contain:** Temporarily pause PostgREST or tighten RLS policies in Supabase SQL Editor; revoke suspect sessions via Supabase Auth Admin (`auth.admin.signOut` / revoke refresh tokens).
2. **Investigate:** Review Supabase Postgres Logs, Auth Logs, and `public.security_audit_logs`.
3. **Recover:** Restore from Point-in-Time Recovery (PITR) or clean snapshot if data was altered (see `BACKUP_AND_RECOVERY.md`).
4. **Notify:** Inform affected users and institutional faculty/administrators with verified scope and remediation actions.

### C. Compromised Maintainer / Admin Account
1. Revoke active sessions and reset password on GitHub, Netlify/Vercel/Render, and Supabase Dashboard; enable/verify hardware/TOTP MFA on all infrastructure accounts.
2. Audit recent Git commits, deployment logs, Supabase SQL queries, and API key lists.

### D. Malicious or Broken Deployment
1. **Contain Immediately:** Use Netlify **Deploys → Publish deploy**, Vercel **Instant Rollback**, or Render **Rollback** to restore the last verified commit/build.
2. **Investigate:** Check GitHub commit history, CI logs (`.github/workflows/frontend-ci.yml`), and hosting environment variables.

### E. Spam / Automated Abuse Flood
1. Verify `20261201000001_security_hardening.sql` triggers (`trg_contact_messages_guard`, `trg_heat_readings_guard`) are active.
2. If anonymous spam persists, deploy `supabase/functions/submit-contact` with `TURNSTILE_SECRET_KEY`, revoke direct `anon` `INSERT` on `contact_messages`, and enable Cloudflare/Netlify edge rate limiting.
3. Delete verified spam rows from `contact_messages` (`status = 'spam'`).

### F. Website Downtime
1. Check hosting provider status (Netlify/Vercel/Render) and Supabase Status (`status.supabase.com`).
2. Confirm `/dashboard` and `/heat-map` static research views remain functional offline; investigate DNS/TLS expiration or failed build logs.
