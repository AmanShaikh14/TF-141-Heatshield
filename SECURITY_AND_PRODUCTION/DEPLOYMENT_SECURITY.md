# HeatShield — Production Deployment Security Configuration

---

## 1. Transport & HTTPS Security
- All three deployment configurations ([`netlify.toml`](file:///f:/MIT%20VishwaPrayag%20University/3%20-%20Semester/FSD%20-%20DBMS%20-%20EDADV%20Combined%20Project%20-%20TF-141/netlify.toml), [`vercel.json`](file:///f:/MIT%20VishwaPrayag%20University/3%20-%20Semester/FSD%20-%20DBMS%20-%20EDADV%20Combined%20Project%20-%20TF-141/vercel.json), [`render.yaml`](file:///f:/MIT%20VishwaPrayag%20University/3%20-%20Semester/FSD%20-%20DBMS%20-%20EDADV%20Combined%20Project%20-%20TF-141/render.yaml)) enforce `Strict-Transport-Security: max-age=31536000; includeSubDomains` and CSP `upgrade-insecure-requests;`.
- All external origins in `src/` and `index.html` use `https://` (`unpkg.com` runtime CDN dependency removed by bundling Leaflet PNGs locally).

## 2. HTTP Security Headers Deployed
Applied consistently across Netlify, Vercel, and Render:
- `Content-Security-Policy`:
  `default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com data:; img-src 'self' data: blob: https://*.tile.openstreetmap.org https://*.basemaps.cartocdn.com; connect-src 'self' https://*.supabase.co wss://*.supabase.co; worker-src 'self' blob:; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'; upgrade-insecure-requests;`
  *(Note: `'unsafe-inline'` in `script-src` was eliminated by moving the theme initializer to `public/theme-init.js`. If `VITE_API_BASE_URL` is ever enabled in production, add its HTTPS origin to `connect-src`.)*
- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: DENY`
- `Referrer-Policy: strict-origin-when-cross-origin`
- `Permissions-Policy: camera=(), microphone=(), geolocation=(self)`

## 3. Supabase Database & Auth Production Checklist
1. Execute all 4 migrations in `supabase/migrations/` chronologically (`20261020000001`, `20261020000002`, `20261028000001`, `20261201000001`).
2. In **Supabase Dashboard → Authentication → Providers → Email**: enable **Confirm email**, **Secure email change**, and **Secure password change**; set minimum password length to `8+` with complexity.
3. In **Authentication → URL Configuration**: set exact **Site URL** and exact **Redirect URLs** (`/auth/callback`, `/reset-password`) — avoid broad wildcards.
4. Configure **Custom SMTP** in Supabase Dashboard for production email volume (default shared SMTP is capped at ~3–4 emails/hour).
5. **Optional Edge Functions:** Deploy `supabase/functions/submit-contact` (with `TURNSTILE_SECRET_KEY` and `ALLOWED_ORIGINS`) and `supabase/functions/delete-account`. Once `submit-contact` is wired in `Contact.jsx`, `GRANT INSERT ON public.contact_messages TO anon` can be fully revoked for Edge-only bot protection.

## 4. Edge / WAF / DNS Recommendations (Infrastructure-Level)
- Placing Cloudflare proxy (or Netlify/Vercel Edge Firewall) in front of the custom domain provides L7 DDoS mitigation, bot management, and rate-limiting rules for `/auth/*` and `/contact` without modifying application DNS without authorization.
- Enable **DNSSEC** and **CAA** records restricting certificate issuance once a custom domain is attached.

## 5. Rollback Procedure
- **Static SPA:** Use Netlify **Deploys → Publish deploy**, Vercel **Promote to Production**, or Render **Rollback** to revert immediately to the previous verified build.
- **Database:** Never drop production tables during rollback; apply forward compensating migrations or restore a snapshot to a staging verification branch first.
