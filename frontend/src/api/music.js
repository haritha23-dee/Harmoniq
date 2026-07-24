import { apiRequest, API_BASE_URL } from "./client";
export async function getArtistsForLanguage(language) {
  const data = await apiRequest(`/music/artists?language=${encodeURIComponent(language)}`);
  return data.artists || [];
}

export async function getArtistsForLanguages(languages) {
  const results = await Promise.all(
    languages.map(async (lang) => ({
      language: lang,
      artists: await getArtistsForLanguage(lang),
    }))
  );
  return results; 
}

export async function getRecommendedPlaylist({ userId, emotion, confidence, languages, artists }) {
  return apiRequest("/music/recommend-5", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      user_id: userId,
      emotion,
      confidence,
      language: languages.join(" "),
      selected_artists: artists,
    }),
  });
}