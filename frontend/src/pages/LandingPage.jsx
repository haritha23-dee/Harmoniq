import React from 'react';
import { Link } from 'react-router-dom';

const LandingPage = () => {
  return (
    <div className="min-h-screen bg-black text-white font-sans selection:bg-gray-300 selection:text-black">
      
      {/* Navbar Section */}
      <nav className="fixed top-0 w-full z-50 bg-black/50 backdrop-blur-md border-b border-white/10">
        <div className="max-w-7xl mx-auto px-6 h-20 flex justify-between items-center">
          {/* Logo */}
          <div className="flex items-center gap-2">
            <div className="w-8 h-8 rounded-full bg-gradient-to-br from-indigo-500 to-purple-600 flex items-center justify-center">
              <svg className="w-4 h-4 text-white" fill="currentColor" viewBox="0 0 24 24">
                <path d="M12 3v10.55c-.59-.34-1.27-.55-2-.55-2.21 0-4 1.79-4 4s1.79 4 4 4 4-1.79 4-4V7h4V3h-6z"/>
              </svg>
            </div>
            <span className="text-xl font-bold tracking-wide">Harmoniq</span>
          </div>

          {/* Auth Buttons */}
          <div className="flex items-center space-x-6">
            <Link to="/signin" className="text-sm font-medium text-gray-300 hover:text-white transition-colors">
              Sign in
            </Link>
            <Link to="/signup" className="text-sm font-medium bg-white text-black px-5 py-2.5 rounded-full hover:bg-gray-200 transition-all duration-300">
              Create account
            </Link>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <main className="relative pt-40 pb-20 px-6 flex flex-col items-center text-center overflow-hidden">
        
        {/* Background Glow Effect (Inspired by image_863edd.jpg) */}
        <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[600px] bg-white/5 blur-[120px] rounded-full pointer-events-none"></div>

        {/* AI Badge */}
        <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full border border-white/10 bg-white/5 backdrop-blur-sm mb-8">
          <span className="w-2 h-2 rounded-full bg-indigo-500 animate-pulse"></span>
          <span className="text-xs font-semibold tracking-widest text-gray-300 uppercase">AI-Powered Mood Detection</span>
        </div>

        {/* Headlines */}
        <h1 className="text-5xl md:text-7xl font-extrabold tracking-tighter max-w-4xl leading-tight mb-6 z-10">
          Music that reads the room. <br />
          <span className="text-transparent bg-clip-text bg-gradient-to-r from-gray-400 to-gray-600">
            -- your room.
          </span>
        </h1>

        <p className="text-lg md:text-xl text-gray-400 max-w-2xl mb-12 z-10 font-light">
          Harmoniq analyzes your real-time emotions and curates the perfect playlist. 
          Your music shifts seamlessly as your mood changes.
        </p>

        {/* Primary CTA */}
        <Link to="/signup" className="group relative px-8 py-4 bg-white text-black font-bold rounded-full text-lg hover:scale-105 transition-all duration-300 z-10 shadow-[0_0_40px_rgba(255,255,255,0.2)] hover:shadow-[0_0_60px_rgba(255,255,255,0.4)]">
          Start Listening Now
        </Link>
      </main>

      {/* How It Works Section */}
      <section className="max-w-7xl mx-auto px-6 py-32 z-10 relative">
        <div className="text-center mb-16">
          <h2 className="text-3xl md:text-4xl font-bold tracking-tight mb-4">How Harmoniq Works</h2>
          <p className="text-gray-400">Three simple steps to a personalized audio experience.</p>
        </div>

        {/* Grid Container */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          
          {/* Step 1 */}
          <div className="bg-[#0a0a0a] border border-white/10 p-8 rounded-3xl hover:border-white/20 hover:bg-[#111] transition-all duration-300">
            <div className="w-12 h-12 bg-white/5 rounded-2xl flex items-center justify-center mb-6 border border-white/10">
              <svg className="w-6 h-6 text-gray-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M3 9a2 2 0 012-2h.93a2 2 0 001.664-.89l.812-1.22A2 2 0 0110.07 4h3.86a2 2 0 011.664.89l.812 1.22A2 2 0 0018.07 7H19a2 2 0 012 2v9a2 2 0 01-2 2H5a2 2 0 01-2-2V9z"></path>
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M15 13a3 3 0 11-6 0 3 3 0 016 0z"></path>
              </svg>
            </div>
            <h3 className="text-xl font-semibold mb-3">1. Scan Your Vibe</h3>
            <p className="text-gray-400 leading-relaxed text-sm">
              Using your camera securely, our AI reads your facial expressions for just 3 seconds to accurately detect your current mood.
            </p>
          </div>

          {/* Step 2 */}
          <div className="bg-[#0a0a0a] border border-white/10 p-8 rounded-3xl hover:border-white/20 hover:bg-[#111] transition-all duration-300">
            <div className="w-12 h-12 bg-white/5 rounded-2xl flex items-center justify-center mb-6 border border-white/10">
              <svg className="w-6 h-6 text-gray-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M19.428 15.428a2 2 0 00-1.022-.547l-2.387-.477a6 6 0 00-3.86.517l-.318.158a6 6 0 01-3.86.517L6.05 15.21a2 2 0 00-1.806.547M8 4h8l-1 1v5.172a2 2 0 00.586 1.414l5 5c1.26 1.26.367 3.414-1.415 3.414H4.828c-1.782 0-2.674-2.154-1.414-3.414l5-5A2 2 0 009 10.172V5L8 4z"></path>
              </svg>
            </div>
            <h3 className="text-xl font-semibold mb-3">2. AI Synchronization</h3>
            <p className="text-gray-400 leading-relaxed text-sm">
              Our backend instantly maps your emotion (Happy, Relaxed, Neutral, etc.) to the perfect artists and genres via our music logic.
            </p>
          </div>

          {/* Step 3 */}
          <div className="bg-[#0a0a0a] border border-white/10 p-8 rounded-3xl hover:border-white/20 hover:bg-[#111] transition-all duration-300">
            <div className="w-12 h-12 bg-white/5 rounded-2xl flex items-center justify-center mb-6 border border-white/10">
              <svg className="w-6 h-6 text-gray-300" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M14.752 11.168l-3.197-2.132A1 1 0 0010 9.87v4.263a1 1 0 001.555.832l3.197-2.132a1 1 0 000-1.664z"></path>
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path>
              </svg>
            </div>
            <h3 className="text-xl font-semibold mb-3">3. Fluid Listening</h3>
            <p className="text-gray-400 leading-relaxed text-sm">
              Your playlist refreshes only when your mood consistently shifts. We never interrupt a song while it's playing, ensuring a seamless experience.
            </p>
          </div>

        </div>
      </section>
      
      {/* Footer */}
      <footer className="border-t border-white/10 py-8 text-center text-sm text-gray-600">
        <p>&copy; 2026 Harmoniq. All rights reserved.</p>
      </footer>

    </div>
  );
};

export default LandingPage;