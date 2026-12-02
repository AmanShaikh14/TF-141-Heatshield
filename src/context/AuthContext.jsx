import React, { createContext, useContext, useState, useEffect, useCallback, useRef } from 'react';
import { supabase, isSupabaseConfigured, getSupabaseConfigStatus } from '../services/supabaseClient';
import { getAuthRedirectUrl } from '../utils/authRedirect';
import { validateStrongPassword } from '../utils/authErrors';

const AuthContext = createContext(null);
const IDLE_TIMEOUT_MS = 60 * 60 * 1000; // 60 minutes inactivity auto-signout

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [session, setSession] = useState(null);
  const [profile, setProfile] = useState(null);
  const [settings, setSettings] = useState(null);
  const [loading, setLoading] = useState(true);
  const [isRecoverySession, setIsRecoverySession] = useState(false);
  const [configStatus, setConfigStatus] = useState(getSupabaseConfigStatus());
  const idleTimerRef = useRef(null);

  // Helper to load user profile and settings from database
  const loadUserData = useCallback(async (userId) => {
    if (!supabase || !userId) return;

    try {
      const [profileResult, settingsResult] = await Promise.all([
        supabase.from('profiles').select('*').eq('id', userId).maybeSingle(),
        supabase.from('user_settings').select('*').eq('user_id', userId).maybeSingle(),
      ]);

      if (!profileResult.error && profileResult.data) {
        setProfile(profileResult.data);
      }

      if (!settingsResult.error && settingsResult.data) {
        setSettings(settingsResult.data);
      }
    } catch {
      console.warn('[HeatShield Auth] Failed to load auxiliary user data.');
    }
  }, []);

  // Initialize Auth state listener
  useEffect(() => {
    if (!isSupabaseConfigured() || !supabase) {
      setLoading(false);
      return;
    }

    let isMounted = true;

    const { data: { subscription } } = supabase.auth.onAuthStateChange((event, currentSession) => {
      if (!isMounted) return;

      setSession(currentSession);
      setUser(currentSession?.user || null);

      if (event === 'PASSWORD_RECOVERY') {
        setIsRecoverySession(true);
      } else if (event === 'SIGNED_OUT') {
        setIsRecoverySession(false);
      }

      if (
        event === 'INITIAL_SESSION' ||
        event === 'SIGNED_IN' ||
        event === 'USER_UPDATED' ||
        event === 'PASSWORD_RECOVERY'
      ) {
        const userId = currentSession?.user?.id;
        if (userId) {
          window.setTimeout(() => {
            if (isMounted) void loadUserData(userId);
          }, 0);
        }
      } else if (event === 'SIGNED_OUT') {
        setProfile(null);
        setSettings(null);
      }

      setLoading(false);
    });

    return () => {
      isMounted = false;
      subscription?.unsubscribe();
    };
  }, [loadUserData]);

  /**
   * User Logout (supports local or global scope)
   */
  const signOut = useCallback(async (scope = 'local') => {
    setIsRecoverySession(false);
    if (!isSupabaseConfigured() || !supabase) {
      setUser(null);
      setSession(null);
      setProfile(null);
      setSettings(null);
      return;
    }

    const { error } = await supabase.auth.signOut({ scope });
    if (error) throw error;

    setUser(null);
    setSession(null);
    setProfile(null);
    setSettings(null);
  }, []);

  // Idle session timeout enforcement for signed-in browser sessions
  useEffect(() => {
    if (!user || typeof window === 'undefined') return undefined;

    const resetIdleTimer = () => {
      if (idleTimerRef.current) window.clearTimeout(idleTimerRef.current);
      idleTimerRef.current = window.setTimeout(() => {
        void signOut('local').catch(() => {});
      }, IDLE_TIMEOUT_MS);
    };

    const events = ['mousedown', 'keydown', 'touchstart', 'scroll'];
    events.forEach((evt) => window.addEventListener(evt, resetIdleTimer, { passive: true }));
    resetIdleTimer();

    return () => {
      if (idleTimerRef.current) window.clearTimeout(idleTimerRef.current);
      events.forEach((evt) => window.removeEventListener(evt, resetIdleTimer));
    };
  }, [user, signOut]);

  /**
   * User Registration with Full Name metadata and Email Confirmation
   */
  const signUp = async ({ email, password, fullName }) => {
    if (!isSupabaseConfigured() || !supabase) {
      throw new Error('Supabase is not configured. Please add VITE_SUPABASE_URL and VITE_SUPABASE_PUBLISHABLE_KEY to your .env file.');
    }

    const pwdErr = validateStrongPassword(password);
    if (pwdErr) throw new Error(pwdErr);

    const cleanName = typeof fullName === 'string' ? fullName.trim().slice(0, 120) : '';
    const emailRedirectTo = getAuthRedirectUrl('/auth/callback');

    const { data, error } = await supabase.auth.signUp({
      email: email.trim().toLowerCase(),
      password,
      options: {
        data: {
          full_name: cleanName,
        },
        emailRedirectTo,
      },
    });

    if (error) throw error;
    return data;
  };

  /**
   * Resend Verification Email with Cooldown Support
   */
  const resendVerificationEmail = async (email) => {
    if (!isSupabaseConfigured() || !supabase) {
      throw new Error('Supabase is not configured. Please check your .env settings.');
    }

    const emailRedirectTo = getAuthRedirectUrl('/auth/callback');

    const { data, error } = await supabase.auth.resend({
      type: 'signup',
      email: email.trim().toLowerCase(),
      options: {
        emailRedirectTo,
      },
    });

    if (error) throw error;
    return data;
  };

  /**
   * User Login with Email & Password
   */
  const signIn = async ({ email, password }) => {
    if (!isSupabaseConfigured() || !supabase) {
      throw new Error('Supabase is not configured. Please check your .env settings.');
    }

    const { data, error } = await supabase.auth.signInWithPassword({
      email: email.trim().toLowerCase(),
      password,
    });

    if (error) throw error;
    return data;
  };

  /**
   * Password Recovery Request
   */
  const resetPasswordForEmail = async (email) => {
    if (!isSupabaseConfigured() || !supabase) {
      throw new Error('Supabase is not configured.');
    }

    const redirectTo = getAuthRedirectUrl('/reset-password');

    const { data, error } = await supabase.auth.resetPasswordForEmail(
      email.trim().toLowerCase(),
      { redirectTo }
    );

    if (error) throw error;
    return data;
  };

  /**
   * Update Password after recovery session or verified re-authentication.
   * Revokes other active sessions upon password change.
   */
  const updatePassword = async (newPassword, currentPassword = null) => {
    if (!isSupabaseConfigured() || !supabase) {
      throw new Error('Supabase is not configured.');
    }

    const pwdErr = validateStrongPassword(newPassword);
    if (pwdErr) throw new Error(pwdErr);

    if (!isRecoverySession) {
      if (!user?.email || !currentPassword) {
        throw new Error('Current password verification or a valid recovery link is required.');
      }
      const { error: reauthError } = await supabase.auth.signInWithPassword({
        email: user.email,
        password: currentPassword,
      });
      if (reauthError) {
        throw new Error('Current password verification failed.');
      }
    }

    const { data, error } = await supabase.auth.updateUser({
      password: newPassword,
    });

    if (error) throw error;

    // Revoke all sessions (including other devices) after credential update
    await supabase.auth.signOut({ scope: 'global' }).catch(() => {});
    setIsRecoverySession(false);
    setUser(null);
    setSession(null);
    setProfile(null);
    setSettings(null);

    return data;
  };

  /**
   * Update Profile data (strictly allowlisted & validated)
   */
  const updateProfile = async (updates) => {
    if (!isSupabaseConfigured() || !supabase || !user) {
      throw new Error('User not authenticated or database not configured.');
    }

    const editableFields = ['full_name', 'avatar_url', 'affiliation'];
    const safeUpdates = {};

    for (const [field, val] of Object.entries(updates || {})) {
      if (!editableFields.includes(field)) continue;
      if (field === 'full_name') {
        const clean = typeof val === 'string' ? val.trim() : '';
        if (clean.length > 120) throw new Error('Display name must be 120 characters or fewer.');
        safeUpdates.full_name = clean || null;
      } else if (field === 'affiliation') {
        const clean = typeof val === 'string' ? val.trim() : '';
        if (clean.length > 160) throw new Error('Affiliation must be 160 characters or fewer.');
        safeUpdates.affiliation = clean || null;
      } else if (field === 'avatar_url') {
        if (val === null || val === '') {
          safeUpdates.avatar_url = null;
        } else if (typeof val === 'string' && val.trim().length <= 512 && /^https:\/\//i.test(val.trim())) {
          safeUpdates.avatar_url = val.trim();
        } else {
          throw new Error('Avatar URL must be a valid HTTPS link (512 characters max).');
        }
      }
    }

    if (Object.keys(safeUpdates).length === 0) {
      throw new Error('No editable profile fields were provided.');
    }

    const { data, error } = await supabase
      .from('profiles')
      .update(safeUpdates)
      .eq('id', user.id)
      .select()
      .single();

    if (error) throw error;
    setProfile(data);
    return data;
  };

  /**
   * Update User Settings (strictly allowlisted & validated against mass assignment)
   */
  const updateSettings = async (updates) => {
    if (!isSupabaseConfigured() || !supabase || !user) {
      throw new Error('User not authenticated or database not configured.');
    }

    const safeUpdates = {};
    if (updates && 'theme' in updates) {
      if (!['system', 'light', 'dark'].includes(updates.theme)) {
        throw new Error('Invalid theme value.');
      }
      safeUpdates.theme = updates.theme;
    }
    if (updates && 'units' in updates) {
      if (!['celsius', 'fahrenheit'].includes(updates.units)) {
        throw new Error('Invalid units value.');
      }
      safeUpdates.units = updates.units;
    }
    if (updates && 'preferences' in updates) {
      if (!updates.preferences || typeof updates.preferences !== 'object' || Array.isArray(updates.preferences)) {
        throw new Error('Invalid preferences format.');
      }
      const serialized = JSON.stringify(updates.preferences);
      if (new Blob([serialized]).size > 32768) {
        throw new Error('Preferences payload exceeds the 32KB limit.');
      }
      safeUpdates.preferences = updates.preferences;
    }

    if (Object.keys(safeUpdates).length === 0) {
      throw new Error('No valid settings fields were provided.');
    }

    const { data, error } = await supabase
      .from('user_settings')
      .update(safeUpdates)
      .eq('user_id', user.id)
      .select()
      .single();

    if (error) throw error;
    setSettings(data);
    return data;
  };

  /**
   * Export authenticated user's own account data via RLS/SECURITY DEFINER RPC.
   */
  const exportAccountData = async () => {
    if (!isSupabaseConfigured() || !supabase || !user) {
      throw new Error('User not authenticated or database not configured.');
    }
    const { data, error } = await supabase.rpc('export_my_account_data');
    if (error) throw error;
    return data;
  };

  /**
   * Delete/purge authenticated user's account data.
   * Uses the delete-account Edge Function when deployed, falling back to
   * purge_my_account_data() RPC + global sign-out.
   */
  const deleteAccount = async () => {
    if (!isSupabaseConfigured() || !supabase || !user) {
      throw new Error('User not authenticated or database not configured.');
    }

    try {
      const { data: fnData, error: fnError } = await supabase.functions.invoke('delete-account', {
        method: 'POST',
      });
      if (!fnError && fnData?.deleted) {
        await signOut('global').catch(() => {});
        return { mode: 'full_account_deleted' };
      }
    } catch {
      // Fallback to database data purge RPC if Edge Function is not deployed
    }

    const { error: rpcError } = await supabase.rpc('purge_my_account_data');
    if (rpcError) throw rpcError;
    await signOut('global').catch(() => {});
    return { mode: 'public_data_purged' };
  };

  const value = {
    user,
    session,
    profile,
    settings,
    loading,
    isRecoverySession,
    isConfigured: isSupabaseConfigured(),
    configStatus,
    signUp,
    signIn,
    signOut,
    signOutAllDevices: () => signOut('global'),
    resendVerificationEmail,
    resetPasswordForEmail,
    updatePassword,
    updateProfile,
    updateSettings,
    exportAccountData,
    deleteAccount,
    refreshUserData: () => (user ? loadUserData(user.id) : Promise.resolve()),
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
}
