import { useState } from "react";

function TrackCard({ track, isLiked, onToggleLike, onPlayStateChange }) {
  const [liking, setLiking] = useState(false);

  async function handleLikeClick() {
    setLiking(true);
    try {
      await onToggleLike(track);
    } finally {
      setLiking(false);
    }
  }

  return (
    <div className="glass-card p-4 flex flex-col gap-3">
      <div className="relative">
        <img
          src={track.thumbnail || "https://via.placeholder.com/300x300?text=No+Artwork"}
          alt={`${track.track_name} artwork`}
          className="w-full aspect-square object-cover rounded-xl"
        />
        <button
          onClick={handleLikeClick}
          disabled={liking}
          aria-label={isLiked ? "Unlike this track" : "Like this track"}
          className={`absolute top-2 right-2 w-8 h-8 rounded-full flex items-center justify-center text-lg
            backdrop-blur-md border transition-colors
            ${isLiked
              ? "bg-neon-purple/30 border-neon-purple text-neon-purple-bright"
              : "bg-black/40 border-white/20 text-white/70 hover:text-neon-purple-bright"}`}
        >
          {isLiked ? "♥" : "♡"}
        </button>
      </div>

      <div>
        <p className="font-display font-semibold text-white truncate">{track.track_name}</p>
        <p className="text-sm text-white/50 truncate">{track.artist_name}</p>
      </div>

      {track.preview_audio_url ? (
        <audio
          controls
          className="w-full"
          src={track.preview_audio_url}
          onPlay={() => onPlayStateChange?.(track.track_id, true)}
          onPause={() => onPlayStateChange?.(track.track_id, false)}
          onEnded={() => onPlayStateChange?.(track.track_id, false)}
        >
          Your browser does not support audio playback.
        </audio>
      ) : (
        <p className="text-xs text-white/40">No preview available</p>
      )}
    </div>
  );
}

export default TrackCard;