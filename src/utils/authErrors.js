/**
 * HeatShield (TF-141) — Supabase Auth & Database Error Mapper
 * Maps raw backend/GoTrue/Postgres error objects into safe, non-enumerating user guidance.
 */

const COMMON_WEAK_PASSWORDS = new Set([
  'password',
  'password123',
  '12345678',
  '123456789',
  'qwerty123',
  'admin123',
  'letmein123',
  'welcome123',
  'heatshield',
  'heatshield123',
]);

/**
 * Enforces baseline password strength (length >= 8, mixed case, digit, not trivial).
 * Returns null if valid, or a user-friendly error message if invalid.
 */
export function validateStrongPassword(password) {
  if (typeof password !== 'string' || password.length < 8) {
    return 'Password must be at least 8 characters long.';
  }
  if (password.length > 128) {
    return 'Password must not exceed 128 characters.';
  }
  if (!/[a-z]/.test(password) || !/[A-Z]/.test(password) || !/\d/.test(password)) {
    return 'Password must include uppercase, lowercase, and at least one number.';
  }
  if (COMMON_WEAK_PASSWORDS.has(password.toLowerCase())) {
    return 'Please choose a less predictable password.';
  }
  return null;
}

/**
 * Sanitizes database/PostgREST errors so internal table, constraint, or SQL details
 * are never exposed to the end user.
 */
export function sanitizeDatabaseError(err, fallback = 'Unable to complete the request. Please try again.') {
  if (!err) return fallback;
  const code = String(err.code || '').toUpperCase();
  const message = String(typeof err === 'string' ? err : err.message || '');
  const lower = message.toLowerCase();

  if (code === '42501' || lower.includes('email verification is required')) {
    return 'Please verify your email address before performing this action.';
  }
  if (code === 'P0001' && (lower.includes('rate limit') || lower.includes('too many') || lower.includes('busy') || lower.includes('duplicate'))) {
    return message;
  }
  if (code === 'P0001' && lower.includes('saved analyses limit')) {
    return message;
  }
  if (code === '23514' || lower.includes('check constraint')) {
    return 'One or more submitted values are outside the permitted range or length.';
  }
  if (lower.includes('failed to fetch') || lower.includes('network') || lower.includes('timeout')) {
    return 'Unable to reach the server. Please check your connection and try again.';
  }
  return fallback;
}

export function mapAuthError(err) {
  if (!err) return '';

  const message = typeof err === 'string' ? err : (err.message || '');
  const status = err.status || err.code;
  const lowerMsg = message.toLowerCase();

  // 1. Rate Limit Exceeded
  if (
    status === 429 ||
    status === 'over_email_send_rate_limit' ||
    lowerMsg.includes('rate limit') ||
    lowerMsg.includes('over_email_send_rate_limit') ||
    lowerMsg.includes('too many requests')
  ) {
    return 'Too many requests. Please wait a few minutes before trying again.';
  }

  // 2. Existing Account — prevent account enumeration
  if (
    lowerMsg.includes('user already registered') ||
    lowerMsg.includes('already registered') ||
    lowerMsg.includes('already exists') ||
    lowerMsg.includes('identity already exists')
  ) {
    return 'Unable to complete registration with these details. If you already have an account, please sign in or reset your password.';
  }

  // 3. Invalid Email Format
  if (
    lowerMsg.includes('invalid email') ||
    lowerMsg.includes('email address is invalid') ||
    lowerMsg.includes('unable to validate email') ||
    lowerMsg.includes('invalid format')
  ) {
    return 'Please enter a valid institutional or research email address (e.g. researcher@mitvpu.ac.in).';
  }

  // 4. Weak Password
  if (
    lowerMsg.includes('password should be at least') ||
    lowerMsg.includes('weak password') ||
    lowerMsg.includes('password is too weak') ||
    lowerMsg.includes('pwned')
  ) {
    return 'Password does not meet security requirements. Use at least 8 characters with uppercase, lowercase, and numbers.';
  }

  // 5. Login Credentials / Unconfirmed Email — non-enumerating response
  if (
    lowerMsg.includes('invalid login credentials') ||
    lowerMsg.includes('invalid credentials') ||
    lowerMsg.includes('email not confirmed')
  ) {
    return 'Invalid credentials or unverified email. Please verify your email and password, or check your inbox for a confirmation link.';
  }

  // 6. Network / Connection Errors
  if (
    lowerMsg.includes('failed to fetch') ||
    lowerMsg.includes('network') ||
    lowerMsg.includes('offline') ||
    lowerMsg.includes('fetch failed') ||
    lowerMsg.includes('timeout')
  ) {
    return 'Unable to connect to the authentication server. Please check your network connection and try again.';
  }

  // 7. Expired OTP / Link
  if (
    lowerMsg.includes('otp_expired') ||
    lowerMsg.includes('token has expired') ||
    lowerMsg.includes('link is invalid or has expired')
  ) {
    return 'This verification link has expired or has already been used. Please request a new email link.';
  }

  // 8. Signups Disabled
  if (lowerMsg.includes('signup is disabled') || lowerMsg.includes('signups not allowed')) {
    return 'New researcher registration is temporarily restricted by project administration.';
  }

  // Safe generic fallback — avoid echoing raw backend internals
  return 'Authentication could not be completed. Please try again.';
}
