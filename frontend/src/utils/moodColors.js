// Maps a detected emotion string to a Tailwind color class for the mood badge.
// Falls back to a neutral style for any emotion not listed here.
export const MOOD_COLORS = {
  Happy: "bg-neon-teal/15 border-neon-teal text-neon-teal-bright",
  Sad: "bg-neon-purple/15 border-neon-purple text-neon-purple-bright",
  Angry: "bg-red-500/15 border-red-400 text-red-300",
  Relaxed: "bg-sky-500/15 border-sky-400 text-sky-300",
  Surprise: "bg-yellow-500/15 border-yellow-400 text-yellow-300",
  Fear: "bg-indigo-500/15 border-indigo-400 text-indigo-300",
  Disgust: "bg-lime-500/15 border-lime-400 text-lime-300",
  Neutral: "bg-white/10 border-white/30 text-white/70",
};

export function getMoodStyle(emotion) {
  return MOOD_COLORS[emotion] || MOOD_COLORS.Neutral;
}
