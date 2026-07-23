from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from typing import Dict, Any, List
from app.services.supabase_crud import SupabaseCRUD
from collections import Counter

router = APIRouter()

class LikedSongSchema(BaseModel):
    user_id: str
    track: Dict[str, Any]

@router.get("/history/{user_id}")
async def get_mood_history(user_id: str, limit: int = 20):
    """Fetches historical emotion scans."""
    history = SupabaseCRUD.get_user_history(user_id=user_id, limit=limit)
    return {"status": "success", "history": history}

@router.get("/analytics/{user_id}")
async def get_user_analytics(user_id: str):
    """Calculates mood breakdown percentages for UI charts."""
    history = SupabaseCRUD.get_user_history(user_id=user_id, limit=100)
    
    if not history:
        return {
            "status": "success", 
            "analytics": {
                "total_scans": 0, 
                "most_frequent_mood": "None", 
                "distribution": {}
            }
        }

    emotions = [record.get("detected_emotion") for record in history if record.get("detected_emotion")]
    total = len(emotions)
    counts = Counter(emotions)

    distribution = {mood: round((cnt / total) * 100, 1) for mood, cnt in counts.items()}
    most_frequent = counts.most_common(1)[0][0] if counts else "None"

    return {
        "status": "success",
        "analytics": {
            "total_scans": total,
            "most_frequent_mood": most_frequent,
            "distribution": distribution
        }
    }

@router.get("/liked-songs/{user_id}")
async def get_liked_songs(user_id: str):
    """Retrieves all songs favorited by the user."""
    songs = SupabaseCRUD.get_liked_songs(user_id=user_id)
    return {"status": "success", "liked_songs": songs}

@router.post("/liked-songs")
async def add_liked_song(payload: LikedSongSchema):
    """Saves a track to favorites."""
    success = SupabaseCRUD.add_liked_song(user_id=payload.user_id, track_data=payload.track)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail="Failed to save song to favorites."
        )
    return {"status": "success", "message": "Song saved to favorites."}

@router.delete("/liked-songs/{user_id}/{track_id}")
async def remove_liked_song(user_id: str, track_id: str):
    """Removes a track from favorites."""
    success = SupabaseCRUD.remove_liked_song(user_id=user_id, track_id=track_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail="Failed to remove song."
        )
    return {"status": "success", "message": "Song removed from favorites."}