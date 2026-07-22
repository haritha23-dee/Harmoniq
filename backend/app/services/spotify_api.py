import os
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

    def get_tracks_by_mood(self, mood_label:str, language:str, limit: int=10):
        """
            Dynamically combines language + Emotion for spotify search
        """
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

        #DYNAMIC QUERY for language
        query = f"{language} {vibe}"

        #Quert Spotify API
        results = self.sp.search(q=query, type='track', limit=limit)

        