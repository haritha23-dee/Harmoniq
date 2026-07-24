import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { SUPPORTED_LANGUAGES } from "../api/languages.js";

function LanguageSelectPage() {
  // Holds the languages the user has tapped so far (max 2 allowed)
  const [selected, setSelected] = useState([]);
  const navigate = useNavigate();

  function toggleLanguage(lang) {
    if (selected.includes(lang)) {
      // Already selected -- tapping again removes it
      setSelected(selected.filter((item) => item !== lang));
      return;
    }

    if (selected.length >= 2) {
      // Already have 2 picked -- ignore further taps until user deselects one
      return;
    }

    setSelected([...selected, lang]);
  }

  function handleContinue() {
    if (selected.length !== 2) return; // safety check, button is disabled anyway
    localStorage.setItem("harmoniq_languages", JSON.stringify(selected));
    navigate("/artists");
  }

  const isComplete = selected.length === 2;

  return (
    <div className="min-h-screen bg-slate-950 flex items-center justify-center px-4">
      <div className="glass-card p-8 w-full max-w-2xl">
        <h2 className="text-2xl font-semibold mb-1">Choose two languages</h2>
        <p className="text-white/50 mb-6 font-body">
          Pick exactly 2 -- your recommendations will draw from both.
        </p>

        {/* Progress indicator */}
        <p className="text-sm mb-4 font-body">
          <span className={isComplete ? "text-neon-teal-bright" : "text-white/60"}>
            {selected.length} / 2 selected
          </span>
        </p>

        <div className="grid grid-cols-2 sm:grid-cols-3 gap-3 mb-8">
          {SUPPORTED_LANGUAGES.map((lang) => {
            const isSelected = selected.includes(lang);
            const isDisabled = !isSelected && selected.length >= 2;

            return (
              <button
                key={lang}
                type="button"
                onClick={() => toggleLanguage(lang)}
                disabled={isDisabled}
                className={`px-4 py-3 rounded-xl border text-sm font-medium transition-colors
                  ${isSelected
                    ? "bg-neon-teal/15 border-neon-teal text-neon-teal-bright shadow-glow-teal"
                    : "bg-slate-900 border-white/10 text-white/70 hover:border-white/30"}
                  ${isDisabled ? "opacity-40 cursor-not-allowed" : "cursor-pointer"}`}
              >
                {lang}
              </button>
            );
          })}
        </div>

        <button
          type="button"
          onClick={handleContinue}
          disabled={!isComplete}
          className="w-full py-3 rounded-xl bg-neon-purple/10 border border-neon-purple/40 text-neon-purple-bright
                     hover:shadow-glow-purple transition-shadow disabled:opacity-30 disabled:cursor-not-allowed"
        >
          Continue to artist selection
        </button>
      </div>
    </div>
  );
}

export default LanguageSelectPage;
