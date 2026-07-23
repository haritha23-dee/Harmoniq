import requests
import random
from typing import List, Dict, Any
from app.core.constants import EMOTION_KEYWORD_MAP

class iTunesMusicService:
    def __init__(self):
        self.base_url = "https://itunes.apple.com/search"
        #Use HTTP Session for TCP Connection Pooling (drastically speeds up multi-request execution)
        self.session = requests.Session()

    def get_5_song_recommendation(
        self, 
        emotion: str, 
        language: str, 
        artists: List[str]
    ) -> List[Dict[str, Any]]:
        """
        Executes exactly 2 targeted queries (3 tracks for Artist 1, 2 tracks for Artist 2).
        Returns strictly 5 unique songs with 600x600 HD artwork and playable preview MP3s.
        """
        acoustic_vibe = EMOTION_KEYWORD_MAP.get(emotion.capitalize(), "chill")
        
        # Quota allocation: Artist 1 gets 3 songs, Artist 2 gets 2 songs = 5 total
        quotas = [3, 2]
        final_playlist = []
        seen_track_ids = set()

        for idx, artist in enumerate(artists[:2]):
            limit_for_artist = quotas[idx]
            query = f"{artist} {language} {acoustic_vibe}".strip()
            
            params = {
                "term": query,
                "entity": "song",
                "media": "music",
                "limit": limit_for_artist * 2 # Fetch double to filter out missing preview URLs or duplicates
            }

            try:
                response = self.session.get(self.base_url, params=params, timeout=4)
                if response.status_code == 200:
                    results = response.json().get('results', [])
                    added_for_this_artist = 0

                    for track in results:
                        track_id = str(track.get('trackId'))
                        preview_url = track.get('previewUrl')

                        # Ensure valid preview audio and prevent duplicate tracks
                        if preview_url and track_id not in seen_track_ids:
                            seen_track_ids.add(track_id)
                            
                            # Upgrade 100x100 artwork to 600x600 HD
                            artwork = track.get('artworkUrl100', '')
                            hd_artwork = artwork.replace("100x100bb.jpg", "600x600bb.jpg")

                            final_playlist.append({
                                "track_id": track_id,
                                "track_name": track.get('trackName'),
                                "artist_name": track.get('artistName'),
                                "album_name": track.get('collectionName'),
                                "thumbnail": hd_artwork,
                                "preview_audio_url": preview_url,
                                "store_url": track.get('trackViewUrl'),
                                "source_artist": artist,
                                "matched_emotion": emotion
                            })

                            added_for_this_artist += 1
                            if added_for_this_artist >= limit_for_artist:
                                break

            except Exception as e:
                print(f"iTunes Query Error for '{query}': {e}")

        # Shuffle the 5 songs so the two artists interleave naturally
        random.shuffle(final_playlist)
        return final_playlist[:5] # Strictly cap at 5 tracks