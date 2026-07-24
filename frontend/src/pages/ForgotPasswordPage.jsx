import React, { useState } from 'react';
import { Link } from 'react-router-dom';
import { resetPassword } from '../api/auth';

const ForgotPasswordPage = () => {
  const [email, setEmail] = useState('');
  const [isSubmitted, setIsSubmitted] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [errorMsg, setErrorMsg] = useState('');

  const handleResetPassword = async (e) => {
    e.preventDefault();
    setIsLoading(true);
    setErrorMsg('');
    
    try {
      await resetPassword(email); // Calls backend API
      setIsSubmitted(true);
    } catch (error) {
      setErrorMsg(error.message);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-[#050505] text-white flex flex-col justify-center items-center p-6 relative overflow-hidden font-sans">
      
      {/* Background Glow Elements */}
      <div className="absolute bottom-0 right-1/4 w-[600px] h-[300px] bg-blue-600/10 blur-[120px] rounded-full pointer-events-none"></div>

      {/* Branding Header */}
      <Link to="/" className="mb-8 z-10 flex flex-col items-center group">
        <div className="w-10 h-10 mb-3 rounded-full bg-gradient-to-br from-indigo-500 to-purple-600 flex items-center justify-center group-hover:scale-110 transition-transform duration-300">
          <svg className="w-5 h-5 text-white" fill="currentColor" viewBox="0 0 24 24">
            <path d="M12 3v10.55c-.59-.34-1.27-.55-2-.55-2.21 0-4 1.79-4 4s1.79 4 4 4 4-1.79 4-4V7h4V3h-6z"/>
          </svg>
        </div>
        <h1 className="text-3xl font-extrabold tracking-tight">Reset Password</h1>
        <p className="text-gray-400 mt-2 text-sm text-center max-w-xs">
          Enter your email and we'll send you instructions.
        </p>
      </Link>

      {/* Main Glassmorphism Card */}
      <div className="w-full max-w-md bg-[#0a0a0a]/80 backdrop-blur-xl rounded-3xl shadow-2xl border border-white/10 p-8 z-10">
        
        {!isSubmitted ? (
          <form onSubmit={handleResetPassword} className="space-y-6">
            
            {errorMsg && (
              <div className="bg-red-500/10 border border-red-500/50 text-red-400 p-3 rounded-lg text-sm text-center">
                {errorMsg}
              </div>
            )}

            <div>
              <label className="block text-sm font-medium text-gray-400 mb-1.5 ml-1">Email Address</label>
              <input 
                type="email" 
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                className="w-full bg-[#111] border border-white/10 text-white rounded-xl px-4 py-3 focus:outline-none focus:border-indigo-500 focus:ring-1 focus:ring-indigo-500 transition-all placeholder-gray-600"
                placeholder="you@example.com"
                required
              />
            </div>

            <button 
              type="submit" 
              disabled={isLoading}
              className={`w-full font-bold py-3.5 px-4 rounded-xl transition-all duration-300 shadow-sm ${
                isLoading ? 'bg-gray-400 text-gray-700 cursor-not-allowed' : 'bg-white text-black hover:bg-gray-200 hover:shadow-md'
              }`}
            >
              {isLoading ? 'Sending...' : 'Send Reset Link'}
            </button>
          </form>
        ) : (
          <div className="text-center py-4 space-y-4">
            <div className="w-16 h-16 bg-green-500/10 rounded-full flex items-center justify-center mx-auto border border-green-500/20">
              <svg className="w-8 h-8 text-green-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M5 13l4 4L19 7"></path>
              </svg>
            </div>
            <h3 className="text-xl font-bold">Check your email</h3>
            <p className="text-gray-400 text-sm">
              We've sent a password reset link to <br/> <span className="text-white font-medium">{email}</span>
            </p>
          </div>
        )}

        <div className="mt-8 text-center">
          <Link to="/signin" className="text-sm text-gray-400 hover:text-indigo-400 font-semibold transition-colors flex items-center justify-center gap-2">
            <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M10 19l-7-7m0 0l7-7m-7 7h18"></path>
            </svg>
            Back to log in
          </Link>
        </div>

      </div>
    </div>
  );
};

export default ForgotPasswordPage;