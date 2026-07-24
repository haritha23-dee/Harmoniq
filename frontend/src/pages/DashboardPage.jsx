import { useState, useEffect, useRef } from "react";
import { useNavigate, Link } from "react-router-dom";
import { analyzeEmotion } from "../api/emotion.js";
import { getRecommendedPlaylist } from "../api/music.js";
import { likeSong, unlikeSong, getLikedSongs } from "../api/profile.js";
import { getMoodStyle } from "../utils/moodColors.js";
import TrackCard from "../components/TrackCard.jsx";

const EMOTION_POLL_MS = 3000;
const STABILITY_READS_REQUIRED = 3;

function DashboardPage() {
  const videoRef = useRef(null);
  const canvasRef = useRef(null);
  const streamRef = useRef(null);

  const [cameraError, setCameraError] = useState("");

  const [liveEmotion, setLiveEmotion] = useState(null); // { emotion, confidence }
  const [emotionError, setEmotionError] = useState("");

  const [playlist, setPlaylist] = useState(null);
  const [playlistLoading, setPlaylistLoading] = useState(false);
  const [playlistError, setPlaylistError] = useState("");
  const [playlistEmotion, setPlaylistEmotion] = useState(null); // which mood the CURRENT playlist matches

  const [likedIds, setLikedIds] = useState(new Set());

  const navigate = useNavigate();

  const languages = JSON.parse(localStorage.getItem("harmoniq_languages") || "[]");
  const artists = JSON.parse(localStorage.getItem("harmoniq_artists") || "[]");
  const user = JSON.parse(localStorage.getItem("harmoniq_user") || "null");

  const recentEmotionsRef = useRef([]); // last few raw readings, for stability check
  const playlistEmotionRef = useRef(null); // mirrors playlistEmotion
  const playingTrackIdsRef = useRef(new Set()); // tracks currently mid-playback -- "hold" signal
  const playlistLoadingRef = useRef(false);

  useEffect(() => {
    playlistEmotionRef.current = playlistEmotion;
  }, [playlistEmotion]);

  // --- Auth/flow guard ---
  useEffect(() => {
    if (!user) {
      navigate("/signin");
      return;
    }
    if (languages.length !== 2) {
      navigate("/languages");
      return;
    }
    if (artists.length !== 2) {
      navigate("/artists");
      return;
    }
  }, []); // eslint-disable-line react-hooks/exhaustive-deps

  useEffect(() => {
    if (!user) return;
    getLikedSongs(user.user_id)
      .then((res) => {
        const ids = new Set((res.liked_songs || []).map((t) => t.track_id));
        setLikedIds(ids);
      })
      .catch(() => {
        // Non-fatal -- hearts just default to unliked if this fails
      });
  }, []); 

  useEffect(() => {
    async function startCamera() {
      try {
        const stream = await navigator.mediaDevices.getUserMedia({ video: true });
        streamRef.current = stream;
        if (videoRef.current) videoRef.current.srcObject = stream;
      } catch (err) {
        setCameraError(
          "Could not access your camera. Check browser permissions and that no other app is using it."
        );
      }
    }
    startCamera();
    return () => {
      if (streamRef.current) streamRef.current.getTracks().forEach((t) => t.stop());
    };
  }, []);

  function captureFrameAsBlob() {
    return new Promise((resolve) => {
      if (!videoRef.current || !canvasRef.current || !streamRef.current) {
        resolve(null);
        return;
      }
      const video = videoRef.current;
      const canvas = canvasRef.current;
      canvas.width = video.videoWidth;
      canvas.height = video.videoHeight;
      canvas.getContext("2d").drawImage(video, 0, 0, canvas.width, canvas.height);
      canvas.toBlob((blob) => resolve(blob), "image/jpeg", 0.9);
    });
  }

  async function fetchPlaylistFor(emotion, confidence) {
    playlistLoadingRef.current = true;
    setPlaylistLoading(true);
    setPlaylistError("");
    try {
      const response = await getRecommendedPlaylist({
        userId: user?.user_id || "unknown-user",
        emotion,
        confidence,
        languages,
        artists,
      });
      setPlaylist(response.playlist || []);
      setPlaylistEmotion(emotion);
    } catch (err) {
      setPlaylistError(err.message || "Could not load recommendations.");
    } finally {
      playlistLoadingRef.current = false;
      setPlaylistLoading(false);
    }
  }

  useEffect(() => {
    if (cameraError) return;
    let cancelled = false;

    async function pollEmotion() {
      const blob = await captureFrameAsBlob();
      if (!blob || cancelled) return;

      try {
        const response = await analyzeEmotion(blob);
        if (cancelled) return;

        setLiveEmotion({ emotion: response.emotion, confidence: response.confidence });
        setEmotionError("");

        recentEmotionsRef.current = [...recentEmotionsRef.current, response.emotion].slice(
          -STABILITY_READS_REQUIRED
        );

        const isStableReading =
          recentEmotionsRef.current.length === STABILITY_READS_REQUIRED &&
          recentEmotionsRef.current.every((e) => e === response.emotion);

        const isDifferentFromCurrentPlaylist = playlistEmotionRef.current !== response.emotion;
        const nothingIsPlaying = playingTrackIdsRef.current.size === 0;
        const noPlaylistYet = playlistEmotionRef.current === null;

        const shouldRefresh =
          !playlistLoadingRef.current &&
          nothingIsPlaying &&
          (noPlaylistYet || (isStableReading && isDifferentFromCurrentPlaylist));

        if (shouldRefresh) {
          fetchPlaylistFor(response.emotion, response.confidence);
        }
      } catch (err) {
        if (!cancelled) setEmotionError(err.message || "Live emotion detection failed.");
      }
    }

    const intervalId = setInterval(pollEmotion, EMOTION_POLL_MS);
    pollEmotion();

    return () => {
      cancelled = true;
      clearInterval(intervalId);
    };
  }, [cameraError]); // eslint-disable-line react-hooks/exhaustive-deps

  function handleTrackPlayStateChange(trackId, isPlaying) {
    if (isPlaying) {
      playingTrackIdsRef.current.add(trackId);
    } else {
      playingTrackIdsRef.current.delete(trackId);
    }
  }

  async function handleToggleLike(track) {
    if (!user) return;
    const isCurrentlyLiked = likedIds.has(track.track_id);
    try {
      if (isCurrentlyLiked) {
        await unlikeSong(user.user_id, track.track_id);
        setLikedIds((prev) => {
          const next = new Set(prev);
          next.delete(track.track_id);
          return next;
        });
      } else {
        await likeSong(user.user_id, track);
        setLikedIds((prev) => new Set(prev).add(track.track_id));
      }
    } catch (err) {
      // Non-fatal -- like/unlike failing shouldn't interrupt listening
      console.error("Like/unlike failed:", err.message);
    }
  }

  function handleManualRefresh() {
    if (!liveEmotion) return;
    fetchPlaylistFor(liveEmotion.emotion, liveEmotion.confidence);
  }

  function handleLogout() {
    if (streamRef.current) streamRef.current.getTracks().forEach((t) => t.stop());
    localStorage.removeItem("harmoniq_user");
    localStorage.removeItem("harmoniq_languages");
    localStorage.removeItem("harmoniq_artists");
    navigate("/signin");
  }

  return (
    <div className="min-h-screen bg-slate-950 px-4 py-8">
      <div className="max-w-5xl mx-auto">
        <div className="flex items-center justify-between mb-6">
          <h1 className="text-2xl font-display font-bold bg-gradient-to-r from-neon-teal to-neon-purple bg-clip-text text-transparent">
            Harmoniq Dashboard
          </h1>
          <div className="flex gap-3">
            <Link
              to="/profile"
              className="px-4 py-2 rounded-lg bg-neon-teal/10 border border-neon-teal/30 text-neon-teal-bright text-sm"
            >
              Profile
            </Link>
            <button
              onClick={handleLogout}
              className="px-4 py-2 rounded-lg bg-red-400/10 border border-red-400/30 text-red-300 text-sm"
            >
              Log out
            </button>
          </div>
        </div>

        <div className="grid md:grid-cols-2 gap-6">
          {/* Webcam panel */}
          <div className="glass-card p-4">
            <h2 className="text-sm uppercase tracking-wide text-white/40 mb-3">Live camera</h2>

            {cameraError ? (
              <p className="text-red-300 text-sm bg-red-400/10 border border-red-400/30 rounded-lg p-3">
                {cameraError}
              </p>
            ) : (
              <video
                ref={videoRef}
                autoPlay
                playsInline
                muted
                className="w-full rounded-xl bg-black aspect-video object-cover"
              />
            )}
            <canvas ref={canvasRef} className="hidden" />

            <p className="text-xs text-white/40 mt-3">
              Mood is read every {EMOTION_POLL_MS / 1000}s. Your playlist only changes once your
              mood shifts consistently -- and never while a song is playing.
            </p>
          </div>

          {/* Live mood panel */}
          <div className="glass-card p-4">
            <div className="flex items-center justify-between mb-3">
              <h2 className="text-sm uppercase tracking-wide text-white/40">Live mood</h2>
              {liveEmotion && !emotionError && (
                <span className="flex items-center gap-1 text-xs text-neon-teal-bright">
                  <span className="w-2 h-2 rounded-full bg-neon-teal-bright animate-pulse" />
                  Live
                </span>
              )}
            </div>

            {emotionError && (
              <p className="text-red-300 text-sm bg-red-400/10 border border-red-400/30 rounded-lg p-3 mb-3">
                {emotionError}
              </p>
            )}

            {!liveEmotion && !emotionError && (
              <p className="text-white/40 text-sm">Reading your expression...</p>
            )}

            {liveEmotion && (
              <div>
                <span
                  className={`inline-block px-4 py-2 rounded-xl border font-display font-semibold mb-3 ${getMoodStyle(
                    liveEmotion.emotion
                  )}`}
                >
                  {liveEmotion.emotion}
                </span>

                <div className="mb-1 flex justify-between text-xs text-white/50">
                  <span>Confidence</span>
                  <span>{Math.round(liveEmotion.confidence)}%</span>
                </div>
                <div className="w-full h-2 bg-white/10 rounded-full overflow-hidden">
                  <div
                    className="h-full bg-gradient-to-r from-neon-teal to-neon-purple transition-all duration-500"
                    style={{ width: `${Math.min(liveEmotion.confidence, 100)}%` }}
                  />
                </div>

                {playlistEmotion && playlistEmotion !== liveEmotion.emotion && (
                  <p className="text-xs text-white/40 mt-3">
                    Playlist is still matched to <span className="text-white/60">{playlistEmotion}</span> --
                    it'll update once your new mood is confirmed and nothing's playing.
                  </p>
                )}
              </div>
            )}

            <button
              onClick={handleManualRefresh}
              disabled={!liveEmotion || playlistLoading}
              className="w-full mt-4 py-3 rounded-xl bg-neon-purple/10 border border-neon-purple/40 text-neon-purple-bright
                         hover:shadow-glow-purple transition-shadow disabled:opacity-30 disabled:cursor-not-allowed"
            >
              {playlistLoading ? "Refreshing playlist..." : "Refresh playlist now"}
            </button>
          </div>
        </div>

        {/* Playlist */}
        <div className="mt-8">
          <div className="flex items-center justify-between mb-4">
            <h2 className="text-lg font-display font-semibold">Recommended for you</h2>
            {playlistEmotion && (
              <span className="text-xs text-white/40">Matched to: {playlistEmotion}</span>
            )}
          </div>

          {playlistError && (
            <p className="text-red-300 text-sm bg-red-400/10 border border-red-400/30 rounded-lg p-3 mb-4">
              {playlistError}
            </p>
          )}

          {!playlist && !playlistError && (
            <p className="text-white/40 text-sm">
              Playlist will appear once your first mood scan completes.
            </p>
          )}

          {playlist && playlist.length === 0 && (
            <p className="text-white/40 text-sm">
              No tracks found for this mood + artist combination. Try again shortly.
            </p>
          )}

          {playlist && playlist.length > 0 && (
            <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-5 gap-4">
              {playlist.map((track) => (
                <TrackCard
                  key={track.track_id}
                  track={track}
                  isLiked={likedIds.has(track.track_id)}
                  onToggleLike={handleToggleLike}
                  onPlayStateChange={handleTrackPlayStateChange}
                />
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default DashboardPage;