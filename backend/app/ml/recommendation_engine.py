#this code files call the api via self.emotion_map

import random
import logging
from typing import List, Dict, Any
from app.services.music_api import iTunesMusicService

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MusicRecommender:
    def __init__(self):
        #using the api service via import it
        self.music_service = iTunesMusicService()
        
        #emotion mapping
        self.emotion_map = {
            "Happy": "pop upbeat",
            "Sad": "acoustic sad",
            "Angry": "rock heavy",
            "Fear": "ambient dark",
            "Surprise": "electronic dance",
            "Neutral": "indie chill",
            "Disgust": "alternative grunge"
        }

    def generate_playlist(self, emotion: str, language: str, artists: List[str], limit: int = 5) -> List[Dict[str, Any]]:
        vibe = self.emotion_map.get(emotion.capitalize(), self.emotion_map["Neutral"])
        safe_artists = artists[:2] if len(artists) >= 2 else artists
        num_artists = len(safe_artists)
        
        if num_artists == 0:
            safe_artists = [""]
            num_artists = 1

        base_limit = limit // num_artists
        remainder = limit % num_artists

        final_playlist = []
        seen_track_ids = set()

        for i, artist in enumerate(safe_artists):
            current_limit = base_limit + (1 if i < remainder else 0)
            primary_genre = vibe.split()[0] 
            
            # Smart Search Queries
            query_variants = [
                f"{artist} {language} {vibe}".strip(),
                f"{artist} {language} {primary_genre}".strip(),
                f"{artist} {primary_genre}".strip(),
                f"{language} {primary_genre}".strip()
            ]
            
            raw_tracks = []
            for query in query_variants:
                if not query: continue
                
                # Inga dhaan File 1 la irukka function-a call pandrom
                raw_tracks = self.music_service.search_tracks(q=query, fetch_limit=current_limit * 3)
                if raw_tracks:
                    break 
            
            added_count = 0
            for track in raw_tracks:
                track_id = track.get('track_id')
                if track_id not in seen_track_ids:
                    seen_track_ids.add(track_id)
                    track["matched_emotion"] = emotion
                    track["source_language"] = language
                    final_playlist.append(track)
                    added_count += 1
                if added_count >= current_limit:
                    break
                    
        random.shuffle(final_playlist)
        return final_playlist[:limit]