import { useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { supabase } from '../lib/supabaseClient';

function AuthCallbackPage() {
  const navigate = useNavigate();

  useEffect(() => {
    async function completeSignIn() {
      const { data, error } = await supabase.auth.getSession();

      if (error || !data.session) {
        navigate('/signin');
        return;
      }

      const { session } = data;
      // Matches the same localStorage shape used elsewhere in the app
      // (e.g. after email/password sign-in), so ProtectedRoute/Dashboard
      // keep working without any changes.
      localStorage.setItem(
        'harmoniq_user',
        JSON.stringify({
          status: 'success',
          access_token: session.access_token,
          user_id: session.user.id,
          email: session.user.email,
        })
      );

      navigate('/dashboard');
    }

    completeSignIn();
  }, [navigate]);

  return (
    <div className="min-h-screen flex items-center justify-center bg-black text-white">
      <p className="text-gray-400">Finishing sign-in...</p>
    </div>
  );
}

export default AuthCallbackPage;