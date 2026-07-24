import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { getArtistsForLanguages } from "../api/music.js";

function ArtistSelectPage() {
  const [languages, setLanguages] = useState([]);
  const [groupedArtists, setGroupedArtists] = useState([]); // [{ language, artists }, ...]
  const [selected, setSelected] = useState([]); // up to 2 artist names, across both languages
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const navigate = useNavigate();

  // On mount: read the 2 chosen languages from localStorage, then fetch artists for each.
  useEffect(() => {
    const saved = localStorage.getItem("harmoniq_languages");
    if (!saved) {
      // User skipped the language step -- send them back
      navigate("/languages");
      return;
    }

    const savedLanguages = JSON.parse(saved);
    setLanguages(savedLanguages);

    async function loadArtists() {
      try {
        setLoading(true);
        setError("");
        const result = await getArtistsForLanguages(savedLanguages);
        setGroupedArtists(result);
      } catch (err) {
        setError(err.message || "Could not load artists. Check that the backend is running.");
      } finally {
        setLoading(false);
      }
    }

    loadArtists();
  }, [navigate]);

  function toggleArtist(name) {
    if (selected.includes(name)) {
      setSelected(selected.filter((item) => item !== name));
      return;
    }
    if (selected.length >= 2) return; // already have 2, ignore further taps
    setSelected([...selected, name]);
  }

  function handleContinue() {
    if (selected.length !== 2) return;
    localStorage.setItem("harmoniq_artists", JSON.stringify(selected));
    navigate("/dashboard");
  }

  const isComplete = selected.length === 2;

  if (loading) {
    return (
      <div className="min-h-screen bg-slate-950 flex items-center justify-center">
        <p className="text-white/60 font-body">Loading artists for {languages.join(" & ")}...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen bg-slate-950 flex items-center justify-center px-4">
        <div className="glass-card p-6 max-w-md text-center">
          <p className="text-red-300 mb-4">{error}</p>
          <button
            onClick={() => window.location.reload()}
            className="px-4 py-2 rounded-lg bg-neon-teal/10 border border-neon-teal/40 text-neon-teal-bright"
          >
            Retry
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-slate-950 flex items-center justify-center px-4 py-10">
      <div className="glass-card p-8 w-full max-w-3xl">
        <h2 className="text-2xl font-semibold mb-1">Pick your artists</h2>
        <p className="text-white/50 mb-6 font-body">
          Choose exactly 2, from either language.
        </p>

        <p className="text-sm mb-6 font-body">
          <span className={isComplete ? "text-neon-teal-bright" : "text-white/60"}>
            {selected.length} / 2 selected
          </span>
        </p>

        {groupedArtists.map((group) => (
          <div key={group.language} className="mb-6">
            <h3 className="text-sm uppercase tracking-wide text-white/40 mb-3 font-display">
              {group.language}
            </h3>

            {group.artists.length === 0 ? (
              <p className="text-white/40 text-sm">No artists found for {group.language}.</p>
            ) : (
              <div className="grid grid-cols-2 sm:grid-cols-3 gap-3">
                {group.artists.map((artist) => {
                  const isSelected = selected.includes(artist);
                  const isDisabled = !isSelected && selected.length >= 2;

                  return (
                    <button
                      key={artist}
                      type="button"
                      onClick={() => toggleArtist(artist)}
                      disabled={isDisabled}
                      className={`px-4 py-3 rounded-xl border text-sm font-medium transition-colors text-left
                        ${isSelected
                          ? "bg-neon-purple/15 border-neon-purple text-neon-purple-bright shadow-glow-purple"
                          : "bg-slate-900 border-white/10 text-white/70 hover:border-white/30"}
                        ${isDisabled ? "opacity-40 cursor-not-allowed" : "cursor-pointer"}`}
                    >
                      {artist}
                    </button>
                  );
                })}
              </div>
            )}
          </div>
        ))}

        <button
          type="button"
          onClick={handleContinue}
          disabled={!isComplete}
          className="w-full py-3 rounded-xl bg-neon-teal/10 border border-neon-teal/40 text-neon-teal-bright
                     hover:shadow-glow-teal transition-shadow disabled:opacity-30 disabled:cursor-not-allowed mt-2"
        >
          Continue to dashboard
        </button>
      </div>
    </div>
  );
}

export default ArtistSelectPage;
