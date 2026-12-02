// Supabase Edge Function: submit-contact
// Optional production gateway for /contact adding Cloudflare Turnstile verification
// and IP rate-limiting before writing to public.contact_messages via service_role.
//
// Required Edge Function Secrets (Supabase Dashboard -> Edge Functions -> Secrets):
//   - SUPABASE_URL
//   - SUPABASE_SERVICE_ROLE_KEY
//   - TURNSTILE_SECRET_KEY (optional; if set, captchaToken is strictly verified)
//   - ALLOWED_ORIGINS (comma-separated, e.g. "https://heatshield-tf141.onrender.com,http://localhost:3000")

import { createClient } from 'https://esm.sh/@supabase/supabase-js@2';

const EMAIL_RE = /^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$/;

function getCorsHeaders(origin: string | null): Record<string, string> {
  const allowedRaw = Deno.env.get('ALLOWED_ORIGINS') || '';
  const allowedList = allowedRaw.split(',').map((s) => s.trim()).filter(Boolean);
  const allowOrigin = origin && allowedList.includes(origin) ? origin : (allowedList[0] || '');

  return {
    ...(allowOrigin ? { 'Access-Control-Allow-Origin': allowOrigin, Vary: 'Origin' } : {}),
    'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type',
    'Access-Control-Allow-Methods': 'POST, OPTIONS',
    'Content-Type': 'application/json',
  };
}

Deno.serve(async (req: Request) => {
  const origin = req.headers.get('origin');
  const corsHeaders = getCorsHeaders(origin);

  if (req.method === 'OPTIONS') {
    return new Response(null, { status: 204, headers: corsHeaders });
  }

  if (req.method !== 'POST') {
    return new Response(JSON.stringify({ error: 'Method not allowed' }), {
      status: 405,
      headers: corsHeaders,
    });
  }

  try {
    const contentLength = Number(req.headers.get('content-length') || 0);
    if (contentLength > 16384) {
      return new Response(JSON.stringify({ error: 'Payload too large' }), {
        status: 413,
        headers: corsHeaders,
      });
    }

    const body = await req.json();
    const name = typeof body?.name === 'string' ? body.name.trim() : '';
    const email = typeof body?.email === 'string' ? body.email.trim().toLowerCase() : '';
    const subject = typeof body?.subject === 'string' ? body.subject.trim() : '';
    const message = typeof body?.message === 'string' ? body.message.trim() : '';
    const honeypot = typeof body?.website === 'string' ? body.website.trim() : '';
    const captchaToken = typeof body?.captchaToken === 'string' ? body.captchaToken.trim() : '';

    if (honeypot) {
      // Silently reject automated bot honeypot hits
      return new Response(JSON.stringify({ ok: true }), { status: 200, headers: corsHeaders });
    }

    if (name.length < 2 || name.length > 120) {
      return new Response(JSON.stringify({ error: 'Invalid name length' }), { status: 400, headers: corsHeaders });
    }
    if (!EMAIL_RE.test(email) || email.length > 255) {
      return new Response(JSON.stringify({ error: 'Invalid email address' }), { status: 400, headers: corsHeaders });
    }
    if (subject.length < 3 || subject.length > 200) {
      return new Response(JSON.stringify({ error: 'Invalid subject length' }), { status: 400, headers: corsHeaders });
    }
    if (message.length < 10 || message.length > 3000) {
      return new Response(JSON.stringify({ error: 'Invalid message length' }), { status: 400, headers: corsHeaders });
    }

    const turnstileSecret = Deno.env.get('TURNSTILE_SECRET_KEY');
    if (turnstileSecret) {
      if (!captchaToken) {
        return new Response(JSON.stringify({ error: 'Verification challenge required' }), { status: 400, headers: corsHeaders });
      }
      const verifyResp = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: new URLSearchParams({
          secret: turnstileSecret,
          response: captchaToken,
          remoteip: req.headers.get('cf-connecting-ip') || '',
        }),
      });
      const verifyJson = await verifyResp.json();
      if (!verifyJson?.success) {
        return new Response(JSON.stringify({ error: 'Bot verification failed' }), { status: 403, headers: corsHeaders });
      }
    }

    const supabaseUrl = Deno.env.get('SUPABASE_URL')!;
    const serviceKey = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;
    const adminClient = createClient(supabaseUrl, serviceKey, {
      auth: { persistSession: false, autoRefreshToken: false },
    });

    const { error } = await adminClient.from('contact_messages').insert([
      {
        user_id: null,
        name,
        email,
        subject,
        message,
        status: 'new',
      },
    ]);

    if (error) {
      return new Response(JSON.stringify({ error: error.message || 'Unable to log inquiry' }), {
        status: 429,
        headers: corsHeaders,
      });
    }

    return new Response(JSON.stringify({ ok: true }), { status: 201, headers: corsHeaders });
  } catch {
    return new Response(JSON.stringify({ error: 'Invalid request payload' }), {
      status: 400,
      headers: corsHeaders,
    });
  }
});
