# HeatShield — Dependency & Supply Chain Security Audit

**Package Manager:** npm (`package.json`, `package-lock.json` present)  
**Audit Command Executed:** `npm audit --json` & `npm outdated --json` & `npm ls --depth=0`  
**Total Dependencies Audited:** 262 (`84` prod, `179` dev, `50` optional)  

---

## 1. `npm audit` Vulnerability Summary

| Severity | Count |
|---|---:|
| Critical | 0 |
| High | 1 |
| Moderate | 4 |
| Low | 0 |
| **Total** | **5** |

### Reported Advisories (Directly Observed from `npm audit --json`)

| Package | Installed / Range | Scope | Severity | Advisory IDs & Details | Fix Available |
|---|---|---|---|---|---|
| **`vite`** | `5.4.21` (`<=6.4.3`) | **Dev** (direct) | 🟠 **High** | 8 advisories including `launch-editor` `fs.existsSync()` bypass on Windows (`GHSA-587h-7wmj-h5pm`), `launch-editor` Windows UNC NTLMv2 hash disclosure (`GHSA-v6wh-96g9-6wx3`), `launch-editor` command/flag injection (`GHSA-698v-4r3x-3vcv`, `GHSA-r825-w8mm-5pxw`), `server.fs.deny` bypass on Windows (`GHSA-fx2h-pf6j-xcff`), `.map` path traversal (`GHSA-4w7w-66w2-5vf9`), `server.fs.allow` bypass (`GHSA-rq7h-c2jc-7f22`), and cross-origin script execution (`GHSA-9jrq-w75r-8gcw`). | Yes (`vite@8.4.0`, semver major) |
| **`react-router`** / **`react-router-dom`** | `6.30.6` (`6.0.0 - 7.17.0`) | **Production** (direct) | 🟡 **Moderate** | **GHSA-wrjc-x8rr-h8h6** (Open redirect via backslash in `<Link>` and `useNavigate`, CVE-2025-68470 bypass) & **GHSA-337j-9hxr-rhxg** (Arbitrary Constructor Injection via `deserializeErrors()` in SSR hydration, CVSS 6.1). | Yes (`react-router-dom@7.18.7`, semver major) |
| **`esbuild`** | `<=0.24.2` | **Dev** (via `vite`) | 🟡 **Moderate** | **GHSA-67mh-4wv8-2f99** (CVSS 5.3 — enables any website to send requests to the local dev server and read the response). | Yes (via `vite` upgrade) |
| **`postcss-selector-parser`** | `<6.1.5` | **Build/Dev** | 🟡 **Moderate** | **GHSA-rj75-hqrm-r3gf** (CVSS 5.9 — quadratic complexity in flat selector parsing allows CPU exhaustion). | Yes (`npm audit fix`) |

---

## 2. Outdated & Unused Dependencies (`npm outdated` & Usage Check)

- **Unused Dependency:** `@supabase/ssr` (`0.12.7`) is declared in `package.json:16` (`dependencies`) but has **0 imports** across `src/` and `scripts/`. Removing unused packages reduces bundle/supply-chain footprint.
- **Notable Version Lag (`npm outdated --json`):**
  - `@supabase/supabase-js`: `2.118.0` → `2.120.0` (patch/minor update)
  - `vite`: `5.4.21` → `8.4.0` (`@vitejs/plugin-react`: `4.7.0` → `6.3.0`)
  - `react-router-dom`: `6.30.6` → `7.18.7`
  - `lucide-react`: `0.378.0` → `1.85.0`
  - `recharts`: `2.15.4` → `3.11.3`
  - `tailwindcss`: `3.4.19` → `4.3.5`
  - `react` / `react-dom`: `18.3.1` → `19.3.1`

---

## 3. Supply-Chain & CI/CD Observations

- **Lockfile Integrity:** `package-lock.json` is committed and `.github/workflows/frontend-ci.yml` uses `npm ci`, which enforces deterministic lockfile resolution.
- **CI Security Gap:** `.github/workflows/frontend-ci.yml` runs `npm ci` and `npm run build` only — it does **not** run `npm audit`, ESLint security rules, or secret scanning (e.g., Gitleaks / Dependabot).
- **External Runtime Assets Without SRI:** `index.html` loads Google Fonts (`fonts.googleapis.com`) and `LocationFields.jsx` loads Leaflet marker images from `unpkg.com` without Subresource Integrity (SRI) or local bundling.
- **Node.js Version Drift:** `package.json` (`>=18.0.0`), `.github/workflows/frontend-ci.yml` (`20`), `render.yaml` (`20.18.0`), and `netlify.toml` (`24`) specify four different Node versions.

---

## 4. Recommended Dependency Actions

1. Run `npm audit fix` for non-breaking fixes (`postcss-selector-parser`).
2. Upgrade `vite` and `@vitejs/plugin-react` to resolve the High `vite` / `esbuild` Windows & dev-server advisories, then verify `npm run build`.
3. Plan a tested upgrade of `react-router-dom` to `>=7.18.7` (and validate all 14 routes + `<Link>` / `useNavigate` calls).
4. Uninstall unused `@supabase/ssr`, bundle Leaflet marker assets locally, and add `npm audit --audit-level=high` + Dependabot to `.github/`.
