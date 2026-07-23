from fastapi import APIRouter, Query, HTTPException, status
from pydantic import BaseModel, Field, field_validator
from typing import List
from app.services.music_api import iTunesMusicService
from app.core.constants import LANGUAGE_ARTIST_MAP

# Schema for the POST endpoint
class RecommendationRequest(BaseModel):
    user_id: str
    emotion: str
    language: str
    selected_artists: List[str] = Field(..., min_length=2, max_length=2)

    @field_validator('language')
    def validate_language(cls, v):
        if v not in LANGUAGE_ARTIST_MAP:
            raise ValueError("Unsupported language.")
        return v

router = APIRouter()
itunes_service = iTunesMusicService()

@router.get("/status")
def music_status():
    return {"status": "Music endpoint is alive"}

@router.get("/languages")
async def get_supported_languages():
    """Returns the list of 10 supported languages"""
    return {"status": "success", "languages": list(LANGUAGE_ARTIST_MAP.keys())}

@router.get("/artists")
async def get_artists_by_language(language: str = Query(..., description="E.g., Tamil, English")):
    """Returns 10 artists based on the selected language"""
    if language not in LANGUAGE_ARTIST_MAP:
        raise HTTPException(status_code=400, detail="Unsupported language.")
    return {"status": "success", "artists": LANGUAGE_ARTIST_MAP[language]}

@router.post("/recommend-5")
async def generate_5_song_playlist(payload: RecommendationRequest):
    """Generates exactly 5 songs based on user choices and emotion"""
    try:
        # Calls our new optimized iTunes API
        playlist = itunes_service.get_5_song_recommendation(
            emotion=payload.emotion, 
            language=payload.language,
            artists=payload.selected_artists
        )
        
        if not playlist:
            raise HTTPException(status_code=404, detail="No matching tracks found.")
            
        return {
            "status": "success", 
            "detected_emotion": payload.emotion,
            "total_tracks": len(playlist), 
            "playlist": playlist
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))