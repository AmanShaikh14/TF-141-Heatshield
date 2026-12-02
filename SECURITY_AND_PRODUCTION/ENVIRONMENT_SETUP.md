# HeatShield — Environment Variables Reference

> **Security Rule:** Never commit `.env` files or paste actual keys, passwords, or tokens into documentation or frontend code. Any variable prefixed with `VITE_` is statically compiled into public browser JavaScript.

| Variable Name | Purpose | Required | Environment Used | Where to Obtain | Sensitive? |
|---|---|---|---|---|---|
| `VITE_SUPABASE_URL` | Supabase project base HTTPS URL | **Required** (for auth/live DB) | Browser SPA (Netlify/Vercel/Render) & local `.env` | Supabase Dashboard → Project Settings → API | **No** (Public URL) |
| `VITE_SUPABASE_PUBLISHABLE_KEY` | Supabase public publishable / anon key (RLS enforced) | **Required** (for auth/live DB) | Browser SPA & local `.env` | Supabase Dashboard → Project Settings → API | **No** (Public client key; relies on RLS) |
| `VITE_SUPABASE_ANON_KEY` | Legacy fallback name for public anon key | Optional | Browser SPA | Supabase Dashboard → API | **No** |
| `VITE_AUTH_REDIRECT_URL` | Canonical origin override for auth callback/reset URLs | Optional | Browser SPA / Hosting build | Your production site URL (`https://...`) | **No** |
| `VITE_SITE_URL` | Alternate canonical site origin override | Optional | Browser SPA / Hosting build | Your production site URL (`https://...`) | **No** |
| `VITE_API_BASE_URL` | Optional external analytics REST API origin | Optional (leave unset if unused) | Browser SPA | Self-hosted analytics API (HTTPS only) | **No** |
| `SUPABASE_SERVICE_ROLE_KEY` | Admin key bypassing RLS for batch CSV ingestion & Edge Functions | **Required for ETL / Edge Functions ONLY** | Local admin shell & Supabase Edge Function Secrets (**NEVER** in `VITE_*` or hosting frontend build!) | Supabase Dashboard → Project Settings → API (`service_role`) | **CRITICAL SECRET** |
| `TURNSTILE_SECRET_KEY` | Cloudflare Turnstile secret for `submit-contact` Edge Function | Optional | Supabase Edge Function Secrets | Cloudflare Turnstile Dashboard | **HIGH SECRET** |
| `ALLOWED_ORIGINS` | Comma-separated CORS allow-list for Edge Functions | Recommended if Edge Functions deployed | Supabase Edge Function Secrets | Your exact frontend origin(s) | **No** |
| `NODE_VERSION` | Node.js build runtime (`22.x` / `24.x`, min `>=20.19.0`) | Hosting build | `netlify.toml` (`24`), `render.yaml` (`22.14.0`), CI (`22`) | Hosting build config | **No** |
