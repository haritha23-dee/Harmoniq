from app.services.spotify_api import SpotifyService

class MusicRecommender:
    def __init__(self):
        self.spotify = SpotifyService()
        
        # AI mapping: Mapping facial emotions to musical characteristics
        self.emotion_map = {
            "Happy": "pop upbeat dance happy",
            "Sad": "sad acoustic melancholic lo-fi",
            "Angry": "rock metal heavy aggressive",
            "Fear": "dark ambient suspense",
            "Surprise": "dance electronic synth",
            "Neutral": "chill lofi relaxed indie",
            "Disgust": "grunge alternative punk"
        }
        print("Recommendation engine loaded!!")

    def generate_playlist(self, emotion: str, languages: list[str], artists: list[str], limit: int = 10):
        """
        Generates a highly personalized playlist based on Emotion + Languages + Artists.
        """
        # Default to Neutral if emotion mapping fails
        vibe = self.emotion_map.get(emotion, self.emotion_map["Neutral"])
        
        # Calculate dynamic quotas based on the number of languages selected
        num_langs = len(languages)
        base_limit = limit // num_langs
        remainder = limit % num_langs

        final_playlist = []

        # Iterate through languages to ensure diverse representation
        for i, lang in enumerate(languages):
            current_limit = base_limit + (1 if i < remainder else 0)
            
            # Inject artist names into the query dynamically if available
            artist_seed = ""
            if artists:
                # Pick a random artist from their selection to seed this specific query
                import random
                artist_seed = random.choice(artists)
            
            # Construct the ultimate dynamic query
            query_parts = [lang]
            if artist_seed:
                query_parts.append(artist_seed)
            query_parts.append(vibe)
            
            query = " ".join(query_parts)
            print(f"Querying to the music engine.")
            
            # Fetch from Spotify Service
            try:
                tracks = self.spotify.sp.search(q=query, type='track', limit=current_limit)
                
                for track in tracks['tracks']['items']:
                    album_images = track['album']['images']
                    final_playlist.append({
                        "id": track['id'],
                        "name": track['name'],
                        "artist": track['artists'][0]['name'],
                        "album_art": album_images[0]['url'] if album_images else None,
                        "preview_url": track['preview_url'],
                        "spotify_url": track['external_urls']['spotify'],
                        "vibe_matched": emotion,
                        "source_language": lang
                    })
            except Exception as e:
                print(f"Failed to fetch tracks for query '{query}': {e}")
                
        # Shuffle the final playlist for a natural, mixed listening experience
        import random
        random.shuffle(final_playlist)
        
        return final_playlist