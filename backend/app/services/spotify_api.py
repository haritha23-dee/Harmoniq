import os
import random
import spotipy
from dotenv import load_dotenv
from spotipy.oauth2 import SpotifyClientCredentials

load_dotenv()

class SpotifyService:
    def __init__(self):
        auth_manager = SpotifyClientCredentials(
            client_id=os.environ("SPOTIFY_CLIENT_ID"),
            client_secret=os.environ("SPOTIFY_CLIENT_SECRET")
        )
        self.sp = spotipy.Spotify(auth_manager=auth_manager)

    #choose language and artists
    def get_top_artists_by_languages(self, languages:list[str], total_limit: int = 15):
        """
            Fetching top artists across the selected languages from user onboards.
            Returns data formatted for circula image UI Components
        """
        if not languages or len(languages)>3:
            raise ValueError("Users must select the 1-3 languages")

        #DYNAMIC QUERY for language selection upto 3
        num_langs = len(languages)
        base_limit = total_limit // num_langs
        remainder = total_limit % num_langs

        all_artists = []

        for i, lang in enumerate(languages):
            # Distribute the 15 artist slots evenly
            limit = base_limit + (1 if i < remainder else 0)
            
            #querying Spotify for artists associated with the language/genre
            query = f"{lang}"
            print(f"Executing Spotify Artist Search: '{query}' for {limit} artists")
            
            try:
                results = self.sp.search(q=query, type='artist', limit=limit)
                
                for artist in results['artists']['items']:
                    #grab the highest resolution image if available
                    images = artist.get('images', [])
                    image_url = images[0]['url'] if images else None

                    all_artists.append({
                        "id": artist['id'],
                        "name": artist['name'],
                        "image_url": image_url,     #frontend will use this for the circular avatar
                        "genres": artist.get('genres', []),
                        "spotify_url": artist['external_urls']['spotify'],
                        "source_language": lang
                    })
            except Exception as e:
                print(f"Spotify API failed for artist search {query}: {e}")

        #shuffle to blend the languages seamlessly in the UI
        random.shuffle(all_artists)
        
        return all_artists
   

    #get tracks by moods
    def get_tracks_by_mood(self, mood_label:str, languages: list[str], total_limit: int=10):
        """
            Dynamically combines language + Emotion for spotify search
        """

        #language selection upto 3:
        if not languages or len(languages) > 3:
            raise ValueError("Users must select the 1-3 languages")

        #map DeepFace emotions to musical keywords
        mood_vibes = {
            "Happy" : "pop upbeat",
            "Sad" : "sad acoustic melancholic",
            "angry": "rock metal heavy",
            "fear": "dark ambient",
            "Surprise": "dance electronic",
            "Neutral": "chill lofi relaxed",
            "Disgust": "grudge alternative"
        }

        #if the emotion is unknown pop label songs will appear
        vibe = mood_vibes.get(mood_label.captialize(), "pop")

        #DYNAMIC QUERY for language selection upto 3
        num_langs = len(languages)
        base_limit = total_limit // num_langs
        remainder = total_limit % num_langs

        all_tracks = []

        for i, lang in enumerate(languages):
            limit = base_limit + (1 if i < remainder else 0)
            query = f"{languages} {vibe}"
            print(f"Executing Spotify Search: '{query}' for '{limit}' tracks ")

        try:
            #Query Spotify API
            results = self.sp.search(q=query, type='track', limit=limit)

        #formatted_tracks = []
            for track in results['tracks']['items']:
                album_images = track['album']['images']
                image_url = album_images[0]['url'] if album_images else None

                all_tracks.append({
                "id": track['id'],
                "name": track['name'],
                "artist": track['artists'][0]['name'],
                "album_art": image_url,
                "preview_url": track['preview_url'],
                "spotify_url": track['external_urls']['spotify'],
                "source_language": lang 
            })

        except Exception as e:
            print(f"Spotify API failed for {query}: {e} ")

        random.shuffle(all_tracks)   #shuffle the final playlist so the languages are moxed perfectly

        return all_tracks
        