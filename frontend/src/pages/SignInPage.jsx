import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { signInWithGoogle, signInWithEmail } from '../api/auth';

const SignInPage = () => {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const navigate = useNavigate();

  const handleEmailSignIn = async (e) => {
    e.preventDefault();
    setIsLoading(true);
    try {
      // Backend API call (FastAPI)
      const data = await signInWithEmail(email, password);
      console.log("Login Success:", data);
      
      // Token-a localStorage-la save pannikalam (for future API calls)
      if(data.access_token) {
          localStorage.setItem('token', data.access_token);
      }
      
      navigate('/dashboard'); 
    } catch (error) {
      console.error("Login Error:", error.message);
      alert(error.message);
    } finally {
      setIsLoading(false);
    }
  };

  const handleGoogleSignIn = (e) => {
    e.preventDefault();
    // Direct redirect to backend Google endpoint
    signInWithGoogle(); 
  };

  return (
    <div className="min-h-screen bg-black text-white flex flex-col justify-center items-center p-4">
      
      <div className="mb-8 text-center z-10">
        <h1 className="text-4xl font-extrabold tracking-tight text-transparent bg-clip-text bg-gradient-to-r from-purple-400 to-blue-500">
          Harmoniq
        </h1>
        <p className="text-gray-400 mt-2 text-sm">Let your mood choose your music</p>
      </div>

      <div className="relative z-10 w-full max-w-md bg-gray-900/50 backdrop-blur-md rounded-2xl shadow-2xl border border-gray-800 p-8">
        <h2 className="text-2xl font-bold mb-6 text-center">Welcome Back</h2>

        {/* Google OAuth Button */}
        <button 
          type="button" 
          onClick={handleGoogleSignIn}
          className="relative z-20 w-full flex items-center justify-center gap-3 bg-white text-black font-semibold py-3 px-4 rounded-full hover:bg-gray-200 transition duration-300 mb-6 cursor-pointer"
        >
          <svg className="w-5 h-5" viewBox="0 0 24 24">
            <path fill="currentColor" d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z" />
            <path fill="#34A853" d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z" />
            <path fill="#FBBC05" d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l2.85-2.22.81-.62z" />
            <path fill="#EA4335" d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z" />
          </svg>
          Continue with Google
        </button>

        <div className="flex items-center mb-6">
          <div className="flex-grow h-px bg-gray-700"></div>
          <span className="px-3 text-gray-500 text-sm">or sign in with email</span>
          <div className="flex-grow h-px bg-gray-700"></div>
        </div>

        <form onSubmit={handleEmailSignIn} className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-400 mb-1">Email</label>
            <input 
              type="email" 
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="w-full bg-gray-800 border border-gray-700 text-white rounded-lg px-4 py-3 focus:outline-none focus:border-blue-500 focus:ring-1 focus:ring-blue-500 transition relative z-20"
              placeholder="you@example.com"
              required
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-400 mb-1">Password</label>
            <input 
              type="password" 
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="w-full bg-gray-800 border border-gray-700 text-white rounded-lg px-4 py-3 focus:outline-none focus:border-blue-500 focus:ring-1 focus:ring-blue-500 transition relative z-20"
              placeholder="••••••••"
              required
            />
          </div>

          <div className="flex justify-end relative z-20">
            <Link to="/forgot-password" className="text-sm text-blue-400 hover:text-blue-300 transition">
              Forgot Password?
            </Link>
          </div>

          <button 
            type="submit" 
            disabled={isLoading}
            className={`relative z-20 w-full font-bold py-3 px-4 rounded-full transition duration-300 shadow-lg cursor-pointer ${
              isLoading ? 'bg-blue-800 text-gray-400 cursor-not-allowed' : 'bg-blue-600 hover:bg-blue-700 text-white shadow-blue-900/50'
            }`}
          >
            {isLoading ? 'Signing In...' : 'Sign In'}
          </button>
        </form>

        <p className="mt-6 text-center text-gray-400 text-sm relative z-20">
          Don't have an account?{' '}
          <Link to="/signup" className="text-white hover:text-blue-400 font-semibold transition">
            Sign up for free
          </Link>
        </p>

      </div>
    </div>
  );
};

export default SignInPage;