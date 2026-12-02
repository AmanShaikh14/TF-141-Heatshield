# HeatShield — Privacy Policy Draft

> **Notice:** This draft reflects the actual data collection and processing implemented in the HeatShield codebase as of `2026-12-01`. Before publishing for general public use, **project owners / institutional legal counsel must review and confirm** contact details, institutional data-controller identity, retention durations, and jurisdiction-specific terms (e.g., India's DPDP Act).

---

## 1. Who Operates HeatShield
HeatShield is an academic Urban Heat Exposure Analysis & Cooling Intelligence Platform developed by **Team TF-141** (led by Bhavin Shankur) at **MIT Vishwaprayag University (MIT-VPU), Solapur, Maharashtra, India**.  
*[Owner Confirmation Required: Designated Data Protection / Maintainer contact email]*

## 2. Information We Actually Collect
HeatShield collects **only** the data explicitly submitted or generated through platform features:
1. **Account & Profile Data (Optional / Registered Users Only):**
   - Email address and password (managed and hashed by Supabase Auth; plaintext passwords are never stored by HeatShield).
   - Display name (`full_name`), institutional affiliation (`affiliation`), and optional HTTPS avatar URL (`profiles` table).
   - UI preferences: theme mode (`system` / `light` / `dark`) and temperature unit (`celsius` / `fahrenheit`) (`user_settings` table).
2. **User-Submitted Telemetry (`heat_readings` table — Registered & Verified Users Only):**
   - Air temperature, relative humidity, optional surface temperature, calculated heat index, coordinates (`latitude`, `longitude`), selected station ID, substrate, instrument specification, timestamp, and field notes.
3. **Saved Analytical Queries (`saved_analyses` table — Registered Users Only):**
   - Query title, optional description, filter parameters, and summary metadata bookmarked in Data Explorer.
4. **Contact Inquiries (`contact_messages` table):**
   - Name, email address, subject, and message submitted through `/contact`.
5. **Security Audit Events (`security_audit_logs` table):**
   - Account-linked timestamps and event types (e.g., `reading_submitted`, `analysis_saved`, `data_exported`) without storing passwords or tokens.
6. **Browser Local Storage (`localStorage`):**
   - `heatshield-theme`: stores light/dark/system theme preference.
   - `heatshield-auth-token`: stores Supabase Auth session tokens for signed-in users.

**What HeatShield Does NOT Collect:** No advertising trackers, no third-party ad cookies, no payment/financial data, and no background device GPS tracking without explicit user action.

## 3. Third-Party Infrastructure & Subprocessors
- **Supabase Cloud (PostgreSQL & GoTrue Auth):** Stores user accounts, profiles, preferences, telemetry readings, saved analyses, and contact inquiries. Data leaves the user's device and is stored in the configured Supabase project region.
- **Static Hosting Provider (Netlify / Vercel / Render):** Serves static web assets and processes standard HTTP request logs.
- **External Map & Font Providers:** OpenStreetMap / CARTO tile servers (receive user IP & tile coordinates when maps are viewed) and Google Fonts (receives font stylesheet requests).

## 4. Your Data Rights & Controls
Authenticated users can directly:
- **View & Update** display name and preferences on `/profile`.
- **Withdraw / Delete** pending field readings and saved analyses on `/profile`.
- **Export Account Data** as JSON via the **Export Data** control on `/profile` (`export_my_account_data`).
- **Delete Account Data** via **Delete Account** on `/profile` (`delete-account` Edge Function or `purge_my_account_data` RPC).
  - *Constraint Disclosure:* Database backups managed by Supabase follow provider backup retention schedules, and anonymized/unlinked contact inquiries (`contact_messages.user_id = NULL`) may remain in administrative review logs unless separately purged by an administrator.

## 5. Academic & Simulation Data Notice
The 150,000-record Solapur baseline dataset (`heatshield_master`) is synthetic academic simulation data and contains no personal user information.
