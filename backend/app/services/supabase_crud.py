from app.core.database import supabase
from typing import List, Dict, Any, Optional

class SupabaseCRUD:
    @staticmethod
    def save_mood_history(
        user_id: str, 
        emotion: str, 
        confidence: float, 
        language: str, 
        artists: List[str], 
        recommended_tracks: List[str]
    ) -> bool:
        """Logs a completed facial emotion scan session to Supabase."""
        try:
            supabase.table("mood_history").insert({
                "user_id": user_id,
                "detected_emotion": emotion,
                "confidence_score": confidence,
                "language_selected": language,
                "artists_selected": artists,
                "recommended_track_ids": recommended_tracks
            }).execute()
            return True
        except Exception as e:
            print(f"⚠️ Error logging mood history to Supabase: {e}")
            return False

    @staticmethod
    def get_user_history(user_id: str, limit: int = 20) -> List[Dict[str, Any]]:
        """Fetches historical scans for the timeline view."""
        try:
            response = supabase.table("mood_history")\
                .select("*")\
                .eq("user_id", user_id)\
                .order("created_at", desc=True)\
                .limit(limit)\
                .execute()
            return response.data if response.data else []
        except Exception as e:
            print(f"⚠️ Error fetching mood history: {e}")
            return []

    @staticmethod
    def add_liked_song(user_id: str, track_data: Dict[str, Any]) -> bool:
        """Saves a track to the user's Liked Songs table."""
        try:
            supabase.table("liked_songs").upsert({
                "user_id": user_id,
                "track_id": track_data.get("track_id"),
                "track_name": track_data.get("track_name"),
                "artist_name": track_data.get("artist_name"),
                "thumbnail": track_data.get("thumbnail"),
                "preview_audio_url": track_data.get("preview_audio_url")
            }).execute()
            return True
        except Exception as e:
            print(f"Error adding liked song: {e}")
            return False

    @staticmethod
    def get_liked_songs(user_id: str) -> List[Dict[str, Any]]:
        """Retrieves user's favorited tracks."""
        try:
            response = supabase.table("liked_songs")\
                .select("*")\
                .eq("user_id", user_id)\
                .order("created_at", desc=True)\
                .execute()
            return response.data if response.data else []
        except Exception as e:
            print(f"Error fetching liked songs: {e}")
            return []

    @staticmethod
    def remove_liked_song(user_id: str, track_id: str) -> bool:
        """Deletes a track from user's favorites."""
        try:
            supabase.table("liked_songs")\
                .delete()\
                .eq("user_id", user_id)\
                .eq("track_id", track_id)\
                .execute()
            return True
        except Exception as e:
            print(f"Error deleting liked song: {e}")
            return False