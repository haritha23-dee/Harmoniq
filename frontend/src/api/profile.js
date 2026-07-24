import { apiRequest } from "./client";

// here matches app/api/v1/endpoints/profile.py

export async function getMoodHistory(userId, limit = 20) {
  return apiRequest(`/profile/history?user_id=${encodeURIComponent(userId)}&limit=${limit}`);
}

export async function getLikedSongs(userId) {
  return apiRequest(`/profile/likes?user_id=${encodeURIComponent(userId)}`);
}

export async function likeSong(userId, track) {
  return apiRequest("/profile/likes", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      user_id: userId,
      track_id: track.track_id,
      track_name: track.track_name,
      artist_name: track.artist_name,
      thumbnail: track.thumbnail,
      preview_audio_url: track.preview_audio_url,
    }),
  });
}

export async function unlikeSong(userId, trackId) {
  return apiRequest(`/profile/likes/${encodeURIComponent(trackId)}?user_id=${encodeURIComponent(userId)}`, {
    method: "DELETE",
  });
}