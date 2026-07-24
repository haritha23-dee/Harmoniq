import { supabase } from '../lib/supabaseClient';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000/api/v1';

export const signInWithEmail = async (email, password) => {
  const response = await fetch(`${API_BASE_URL}/auth/signin`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email, password }),
  });
  if (!response.ok) {
    const errorData = await response.json();
    throw new Error(errorData.detail || 'Login failed');
  }
  return response.json();
};

export const signUpWithEmail = async (email, password) => {
  const response = await fetch(`${API_BASE_URL}/auth/signup`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email, password }),
  });
  if (!response.ok) {
    const errorData = await response.json();
    throw new Error(errorData.detail || 'Sign up failed');
  }
  return response.json();
};

//OAuth is now initiated directly by the browser's Supabase client,
export const signInWithGoogle = async () => {
  try {
    const { error } = await supabase.auth.signInWithOAuth({
      provider: 'google',
      options: {
        // Must be added to Supabase Dashboard -> Authentication -> URL
        // Configuration -> Redirect URLs, exactly as written here.
        redirectTo: `${window.location.origin}/auth/callback`,
      },
    });
    if (error) throw error;
    // No manual window.location.href needed anymore -- signInWithOAuth
    // performs the browser redirect itself.
  } catch (error) {
    console.error('Google Auth Error:', error);
    alert('Google Auth error: ' + error.message);
  }
};

export const resetPassword = async (email) => {
  const response = await fetch(`${API_BASE_URL}/auth/reset-password`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email }),
  });
  if (!response.ok) {
    const errorData = await response.json();
    throw new Error(errorData.detail || 'Failed to send reset link');
  }
  return response.json();
};