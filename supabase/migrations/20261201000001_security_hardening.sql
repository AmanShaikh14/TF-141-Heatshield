-- ============================================================================
-- HEATSHIELD (TF-141) — PRODUCTION SECURITY HARDENING MIGRATION
-- Migration: 20261201000001_security_hardening.sql
-- Purpose:
--   1. Pin search_path on SECURITY DEFINER functions and validate avatar_url
--   2. Enforce column-level privileges on user_settings, heat_readings, saved_analyses, contact_messages
--   3. Add missing bounds/size CHECK constraints (preferences JSONB, heat_index_c, profiles)
--   4. Add server-side rate-limiting & verified-email guards via PostgreSQL triggers
--   5. Add privacy-safe security_audit_logs + export/purge RPCs
-- ============================================================================

BEGIN;

-- ----------------------------------------------------------------------------
-- 1. PIN SEARCH_PATH ON SECURITY DEFINER FUNCTIONS
-- ----------------------------------------------------------------------------
CREATE OR REPLACE FUNCTION public.set_updated_at_timestamp()
RETURNS TRIGGER
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = ''
AS $$
BEGIN
  NEW.updated_at = pg_catalog.now();
  RETURN NEW;
END;
$$;

CREATE OR REPLACE FUNCTION public.handle_new_user()
RETURNS TRIGGER
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = ''
AS $$
DECLARE
  v_full_name TEXT;
  v_avatar_url TEXT;
  v_raw_avatar TEXT;
BEGIN
  v_full_name := pg_catalog.left(
    pg_catalog.btrim(
      pg_catalog.coalesce(
        NEW.raw_user_meta_data->>'full_name',
        NEW.raw_user_meta_data->>'name',
        pg_catalog.split_part(NEW.email, '@', 1)
      )
    ),
    120
  );

  v_raw_avatar := pg_catalog.btrim(NEW.raw_user_meta_data->>'avatar_url');
  IF v_raw_avatar IS NOT NULL AND length(v_raw_avatar) <= 512 AND v_raw_avatar ~* '^https://' THEN
    v_avatar_url := v_raw_avatar;
  ELSE
    v_avatar_url := NULL;
  END IF;

  INSERT INTO public.profiles (id, full_name, avatar_url)
  VALUES (NEW.id, NULLIF(v_full_name, ''), v_avatar_url)
  ON CONFLICT (id) DO UPDATE SET
    full_name = pg_catalog.coalesce(EXCLUDED.full_name, public.profiles.full_name),
    avatar_url = pg_catalog.coalesce(EXCLUDED.avatar_url, public.profiles.avatar_url),
    updated_at = pg_catalog.now();

  INSERT INTO public.user_settings (user_id, theme, units, preferences)
  VALUES (NEW.id, 'system', 'celsius', '{}'::jsonb)
  ON CONFLICT (user_id) DO NOTHING;

  RETURN NEW;
END;
$$;

-- ----------------------------------------------------------------------------
-- 2. STRENGTHEN TABLE CONSTRAINTS (NON-DESTRUCTIVE / SAFE)
-- ----------------------------------------------------------------------------
ALTER TABLE public.profiles
  DROP CONSTRAINT IF EXISTS check_profiles_full_name_length,
  ADD CONSTRAINT check_profiles_full_name_length
    CHECK (full_name IS NULL OR pg_catalog.length(full_name) <= 120) NOT VALID;

ALTER TABLE public.profiles
  DROP CONSTRAINT IF EXISTS check_profiles_affiliation_length,
  ADD CONSTRAINT check_profiles_affiliation_length
    CHECK (affiliation IS NULL OR pg_catalog.length(affiliation) <= 160) NOT VALID;

ALTER TABLE public.profiles
  DROP CONSTRAINT IF EXISTS check_profiles_avatar_url_https,
  ADD CONSTRAINT check_profiles_avatar_url_https
    CHECK (
      avatar_url IS NULL OR (
        pg_catalog.length(avatar_url) <= 512
        AND avatar_url ~* '^https://'
      )
    ) NOT VALID;

ALTER TABLE public.user_settings
  DROP CONSTRAINT IF EXISTS check_user_settings_preferences_size,
  ADD CONSTRAINT check_user_settings_preferences_size
    CHECK (pg_catalog.octet_length(preferences::text) <= 32768) NOT VALID;

ALTER TABLE public.heat_readings
  DROP CONSTRAINT IF EXISTS check_heat_readings_heat_index_bounds,
  ADD CONSTRAINT check_heat_readings_heat_index_bounds
    CHECK (heat_index_c IS NULL OR (heat_index_c >= -20.0 AND heat_index_c <= 120.0)) NOT VALID;

-- ----------------------------------------------------------------------------
-- 3. COLUMN-LEVEL LEAST-PRIVILEGE GRANTS (PREVENT AUDIT TIMESTAMP TAMPERING)
-- ----------------------------------------------------------------------------
REVOKE INSERT, UPDATE ON TABLE public.user_settings FROM authenticated;
GRANT INSERT (user_id, theme, units, preferences) ON TABLE public.user_settings TO authenticated;
GRANT UPDATE (theme, units, preferences) ON TABLE public.user_settings TO authenticated;

REVOKE INSERT, UPDATE ON TABLE public.heat_readings FROM authenticated;
GRANT INSERT (
  user_id, temperature_c, humidity_percent, surface_temp_c, heat_index_c,
  latitude, longitude, station_id, substrate, instrument_spec, notes,
  recorded_at, status
) ON TABLE public.heat_readings TO authenticated;
GRANT UPDATE (
  temperature_c, humidity_percent, surface_temp_c, heat_index_c,
  latitude, longitude, station_id, substrate, instrument_spec, notes,
  recorded_at
) ON TABLE public.heat_readings TO authenticated;

REVOKE INSERT, UPDATE ON TABLE public.saved_analyses FROM authenticated;
GRANT INSERT (user_id, title, description, filters, analysis_data) ON TABLE public.saved_analyses TO authenticated;
GRANT UPDATE (title, description, filters, analysis_data) ON TABLE public.saved_analyses TO authenticated;

REVOKE INSERT ON TABLE public.contact_messages FROM anon, authenticated;
GRANT INSERT (user_id, name, email, subject, message, status) ON TABLE public.contact_messages TO anon, authenticated;

-- ----------------------------------------------------------------------------
-- 4. SECURITY AUDIT LOGS TABLE (PRIVACY-SAFE, APPEND-ONLY VIA TRIGGERS/RPCS)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS public.security_audit_logs (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE,
  event_type TEXT NOT NULL CHECK (
    event_type IN (
      'profile_updated',
      'settings_updated',
      'reading_submitted',
      'analysis_saved',
      'data_exported',
      'account_data_purged',
      'security_notice'
    )
  ),
  metadata JSONB NOT NULL DEFAULT '{}'::jsonb CHECK (pg_catalog.octet_length(metadata::text) <= 4096),
  created_at TIMESTAMPTZ NOT NULL DEFAULT pg_catalog.now()
);

CREATE INDEX IF NOT EXISTS idx_security_audit_logs_user_time
  ON public.security_audit_logs(user_id, created_at DESC);

ALTER TABLE public.security_audit_logs ENABLE ROW LEVEL SECURITY;

DROP POLICY IF EXISTS "security_audit_logs_select_own" ON public.security_audit_logs;
CREATE POLICY "security_audit_logs_select_own"
  ON public.security_audit_logs
  FOR SELECT
  TO authenticated
  USING (auth.uid() = user_id);

REVOKE ALL ON TABLE public.security_audit_logs FROM anon, authenticated;
GRANT SELECT ON TABLE public.security_audit_logs TO authenticated;

-- ----------------------------------------------------------------------------
-- 5. SERVER-SIDE RATE LIMITING & VERIFIED-EMAIL GUARDS
-- ----------------------------------------------------------------------------

-- A. Guard heat_readings: require verified email + max 20 submissions/hour/user
CREATE OR REPLACE FUNCTION public.enforce_heat_readings_guard()
RETURNS TRIGGER
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = ''
AS $$
DECLARE
  v_confirmed_at TIMESTAMPTZ;
  v_recent_count INT;
BEGIN
  NEW.created_at := pg_catalog.now();
  NEW.updated_at := pg_catalog.now();
  NEW.status := 'pending';

  SELECT u.email_confirmed_at
    INTO v_confirmed_at
    FROM auth.users u
   WHERE u.id = NEW.user_id;

  IF v_confirmed_at IS NULL THEN
    RAISE EXCEPTION 'Email verification is required before submitting telemetry readings.'
      USING ERRCODE = '42501';
  END IF;

  SELECT pg_catalog.count(*)
    INTO v_recent_count
    FROM public.heat_readings hr
   WHERE hr.user_id = NEW.user_id
     AND hr.created_at > pg_catalog.now() - interval '1 hour';

  IF v_recent_count >= 20 THEN
    RAISE EXCEPTION 'Submission rate limit exceeded. Please wait before submitting additional readings.'
      USING ERRCODE = 'P0001';
  END IF;

  INSERT INTO public.security_audit_logs (user_id, event_type, metadata)
  VALUES (
    NEW.user_id,
    'reading_submitted',
    pg_catalog.jsonb_build_object('station_id', NEW.station_id)
  );

  RETURN NEW;
END;
$$;

DROP TRIGGER IF EXISTS trg_heat_readings_guard ON public.heat_readings;
CREATE TRIGGER trg_heat_readings_guard
  BEFORE INSERT ON public.heat_readings
  FOR EACH ROW
  EXECUTE FUNCTION public.enforce_heat_readings_guard();

-- B. Guard saved_analyses: enforce per-user quota (max 100) + audit timestamp lock
CREATE OR REPLACE FUNCTION public.enforce_saved_analyses_guard()
RETURNS TRIGGER
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = ''
AS $$
DECLARE
  v_count INT;
BEGIN
  NEW.created_at := pg_catalog.now();
  NEW.updated_at := pg_catalog.now();

  SELECT pg_catalog.count(*)
    INTO v_count
    FROM public.saved_analyses sa
   WHERE sa.user_id = NEW.user_id;

  IF v_count >= 100 THEN
    RAISE EXCEPTION 'Saved analyses limit reached (maximum 100 per account). Please remove older items first.'
      USING ERRCODE = 'P0001';
  END IF;

  INSERT INTO public.security_audit_logs (user_id, event_type, metadata)
  VALUES (NEW.user_id, 'analysis_saved', '{}'::jsonb);

  RETURN NEW;
END;
$$;

DROP TRIGGER IF EXISTS trg_saved_analyses_guard ON public.saved_analyses;
CREATE TRIGGER trg_saved_analyses_guard
  BEFORE INSERT ON public.saved_analyses
  FOR EACH ROW
  EXECUTE FUNCTION public.enforce_saved_analyses_guard();

-- C. Guard contact_messages: anti-spam, deduplication, and storage DoS throttling
CREATE OR REPLACE FUNCTION public.enforce_contact_messages_guard()
RETURNS TRIGGER
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = ''
AS $$
DECLARE
  v_email_recent INT;
  v_global_burst INT;
  v_duplicate INT;
BEGIN
  NEW.created_at := pg_catalog.now();
  NEW.status := 'new';
  NEW.name := pg_catalog.btrim(NEW.name);
  NEW.email := pg_catalog.lower(pg_catalog.btrim(NEW.email));
  NEW.subject := pg_catalog.btrim(NEW.subject);
  NEW.message := pg_catalog.btrim(NEW.message);

  -- Deduplicate identical messages within 5 minutes
  SELECT pg_catalog.count(*)
    INTO v_duplicate
    FROM public.contact_messages cm
   WHERE cm.email = NEW.email
     AND cm.subject = NEW.subject
     AND cm.message = NEW.message
     AND cm.created_at > pg_catalog.now() - interval '5 minutes';

  IF v_duplicate > 0 THEN
    RAISE EXCEPTION 'Duplicate inquiry detected. Please wait a few minutes before resubmitting.'
      USING ERRCODE = 'P0001';
  END IF;

  -- Max 3 inquiries per email address per hour
  SELECT pg_catalog.count(*)
    INTO v_email_recent
    FROM public.contact_messages cm
   WHERE cm.email = NEW.email
     AND cm.created_at > pg_catalog.now() - interval '1 hour';

  IF v_email_recent >= 3 THEN
    RAISE EXCEPTION 'Too many inquiries submitted from this address. Please try again later.'
      USING ERRCODE = 'P0001';
  END IF;

  -- Global anonymous burst guard (max 30 messages / 10 minutes) to prevent storage exhaustion
  IF NEW.user_id IS NULL THEN
    SELECT pg_catalog.count(*)
      INTO v_global_burst
      FROM public.contact_messages cm
     WHERE cm.user_id IS NULL
       AND cm.created_at > pg_catalog.now() - interval '10 minutes';

    IF v_global_burst >= 30 THEN
      RAISE EXCEPTION 'Inquiry queue is temporarily busy. Please try again in a few minutes.'
        USING ERRCODE = 'P0001';
    END IF;
  END IF;

  RETURN NEW;
END;
$$;

DROP TRIGGER IF EXISTS trg_contact_messages_guard ON public.contact_messages;
CREATE TRIGGER trg_contact_messages_guard
  BEFORE INSERT ON public.contact_messages
  FOR EACH ROW
  EXECUTE FUNCTION public.enforce_contact_messages_guard();

-- ----------------------------------------------------------------------------
-- 6. PRIVACY CONTROLS: DATA EXPORT & ACCOUNT DATA PURGE RPCS
-- ----------------------------------------------------------------------------
CREATE OR REPLACE FUNCTION public.export_my_account_data()
RETURNS JSONB
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = ''
AS $$
DECLARE
  v_uid UUID := auth.uid();
  v_result JSONB;
BEGIN
  IF v_uid IS NULL THEN
    RAISE EXCEPTION 'Authentication required.' USING ERRCODE = '42501';
  END IF;

  INSERT INTO public.security_audit_logs (user_id, event_type, metadata)
  VALUES (v_uid, 'data_exported', '{}'::jsonb);

  SELECT pg_catalog.jsonb_build_object(
    'exported_at', pg_catalog.now(),
    'profile', (SELECT pg_catalog.to_jsonb(p) FROM public.profiles p WHERE p.id = v_uid),
    'settings', (SELECT pg_catalog.to_jsonb(s) FROM public.user_settings s WHERE s.user_id = v_uid),
    'heat_readings', COALESCE((SELECT pg_catalog.jsonb_agg(pg_catalog.to_jsonb(hr)) FROM public.heat_readings hr WHERE hr.user_id = v_uid), '[]'::jsonb),
    'saved_analyses', COALESCE((SELECT pg_catalog.jsonb_agg(pg_catalog.to_jsonb(sa)) FROM public.saved_analyses sa WHERE sa.user_id = v_uid), '[]'::jsonb),
    'security_audit_logs', COALESCE((SELECT pg_catalog.jsonb_agg(pg_catalog.to_jsonb(al)) FROM public.security_audit_logs al WHERE al.user_id = v_uid), '[]'::jsonb)
  ) INTO v_result;

  RETURN v_result;
END;
$$;

REVOKE ALL ON FUNCTION public.export_my_account_data() FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.export_my_account_data() TO authenticated;

CREATE OR REPLACE FUNCTION public.purge_my_account_data()
RETURNS JSONB
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = ''
AS $$
DECLARE
  v_uid UUID := auth.uid();
BEGIN
  IF v_uid IS NULL THEN
    RAISE EXCEPTION 'Authentication required.' USING ERRCODE = '42501';
  END IF;

  -- Anonymize contact messages linked to this account
  UPDATE public.contact_messages
     SET user_id = NULL
   WHERE user_id = v_uid;

  DELETE FROM public.heat_readings WHERE user_id = v_uid;
  DELETE FROM public.saved_analyses WHERE user_id = v_uid;
  DELETE FROM public.user_settings WHERE user_id = v_uid;
  DELETE FROM public.security_audit_logs WHERE user_id = v_uid;
  DELETE FROM public.profiles WHERE id = v_uid;

  RETURN pg_catalog.jsonb_build_object(
    'purged', true,
    'purged_at', pg_catalog.now()
  );
END;
$$;

REVOKE ALL ON FUNCTION public.purge_my_account_data() FROM PUBLIC;
GRANT EXECUTE ON FUNCTION public.purge_my_account_data() TO authenticated;

COMMIT;
