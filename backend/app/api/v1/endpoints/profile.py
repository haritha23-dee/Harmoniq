from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from typing import Optional

from app.services.supabase_crud import SupabaseCRUD

router = APIRouter()


class LikeTrackRequest(BaseModel):
    user_id: str
    track_id: str
    track_name: str
    artist_name: str
    thumbnail: Optional[str] = None
    preview_audio_url: Optional[str] = None


@router.get("/history")
async def get_mood_history(user_id: str = Query(...), limit: int = Query(20, le=100)):
    """Returns the user's past mood-scan sessions, most recent first."""
    history = SupabaseCRUD.get_user_history(user_id=user_id, limit=limit)
    return {"status": "success", "history": history}


@router.get("/likes")
async def get_liked_songs(user_id: str = Query(...)):
    """Returns all tracks the user has liked/saved."""
    liked = SupabaseCRUD.get_liked_songs(user_id=user_id)
    return {"status": "success", "liked_songs": liked}


@router.post("/likes")
async def like_song(payload: LikeTrackRequest):
    """Saves a track to the user's liked songs."""
    success = SupabaseCRUD.add_liked_song(
        user_id=payload.user_id,
        track_data=payload.model_dump(exclude={"user_id"})
    )
    if not success:
        raise HTTPException(status_code=500, detail="Could not save liked song.")
    return {"status": "success", "message": "Track liked."}


@router.delete("/likes/{track_id}")
async def unlike_song(track_id: str, user_id: str = Query(...)):
    """Removes a track from the user's liked songs."""
    success = SupabaseCRUD.remove_liked_song(user_id=user_id, track_id=track_id)
    if not success:
        raise HTTPException(status_code=500, detail="Could not remove liked song.")
    return {"status": "success", "message": "Track unliked."}