/**
 * HeatShield (TF-141) — Auth Redirect URL Resolver
 * 
 * Determines the correct canonical redirect URL for Supabase Auth flows
 * (email verification callback, password recovery).
 * 
 * Rules:
 * 1. Environment variable override (VITE_AUTH_REDIRECT_URL or VITE_SITE_URL) if specified.
 * 2. Local development: Preserves local developer origin (http://localhost:3000) when running on localhost.
 * 3. Any deployed environment: Uses the current browser origin so Netlify
 *    production and deploy-preview links return to the same site.
 * 
 * Configure the active production and local origins in the Supabase Auth URL
 * allow-list. Do not hard-code one hosting provider's domain here.
 */

export const PRODUCTION_ORIGIN = 'https://heatshield-tf141.onrender.com';
export const LOCAL_DEFAULT_ORIGIN = 'http://localhost:3000';

function isSafeOriginUrl(rawUrl) {
  try {
    const parsed = new URL(rawUrl);
    const isLocal =
      parsed.hostname === 'localhost' ||
      parsed.hostname === '127.0.0.1' ||
      parsed.hostname === '::1';
    if (parsed.protocol === 'https:') return true;
    if (parsed.protocol === 'http:' && isLocal) return true;
    return false;
  } catch {
    return false;
  }
}

/**
 * Validates that an internal redirect path is strictly same-origin relative
 * and cannot be abused for open redirects (e.g. //evil.com, /\evil.com, https://...).
 */
export function sanitizeInternalRedirect(path, fallback = '/profile') {
  if (typeof path !== 'string') return fallback;
  const trimmed = path.trim();
  if (!trimmed.startsWith('/')) return fallback;
  if (trimmed.startsWith('//') || trimmed.startsWith('/\\')) return fallback;
  if (/[\r\n\t\\]/.test(trimmed)) return fallback;
  return trimmed;
}

/**
 * Returns the canonical redirect URL for auth actions.
 * @param {'/auth/callback' | '/reset-password' | string} path
 * @returns {string} Fully qualified redirect URL
 */
export function getAuthRedirectUrl(path = '/auth/callback') {
  const normalizedPath = sanitizeInternalRedirect(
    path.startsWith('/') ? path : `/${path}`,
    '/auth/callback'
  );

  // 1. Explicit override via environment variables (e.g. CI/CD or preview staging)
  const envUrl = import.meta.env.VITE_AUTH_REDIRECT_URL || import.meta.env.VITE_SITE_URL;
  if (envUrl && typeof envUrl === 'string' && envUrl.trim() && isSafeOriginUrl(envUrl.trim())) {
    return `${envUrl.trim().replace(/\/+$/, '')}${normalizedPath}`;
  }

  // 2. Client-side browser checks
  if (typeof window !== 'undefined' && window.location && isSafeOriginUrl(window.location.origin)) {
    return `${window.location.origin}${normalizedPath}`;
  }

  // 3. Default production deployed origin
  return `${PRODUCTION_ORIGIN}${normalizedPath}`;
}
