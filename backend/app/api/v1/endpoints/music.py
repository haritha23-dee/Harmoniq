from fastapi import APIRouter, Query, HTTPException, status, Request
from pydantic import BaseModel, Field, field_validator
from typing import List
import asyncio
import logging

from app.core.constants import LANGUAGE_ARTIST_MAP
from app.services.supabase_crud import SupabaseCRUD

logger = logging.getLogger(__name__)


class RecommendationRequest(BaseModel):
    user_id: str
    emotion: str
    confidence: float = 0.0
    # FIX: may contain multiple space-separated languages, e.g. "Tamil English",
    # since the user picks 2 languages and artists can come from either one.
    language: str
    selected_artists: List[str] = Field(..., min_length=2, max_length=2)

    @field_validator('language')
    def validate_language(cls, v):
        tokens = [t for t in v.split() if t]
        unknown = [t for t in tokens if t not in LANGUAGE_ARTIST_MAP]
        if unknown:
            raise ValueError(f"Unsupported language(s): {unknown}")
        return v


router = APIRouter()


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
async def generate_5_song_playlist(request: Request, payload: RecommendationRequest):
    """Generates exactly 5 songs based on the user's current emotion + their
    selected language(s) + 2 artists (which may come from either selected
    language, hence the union-catalog validation below)."""

    # FIX: validate artists against the UNION of all selected languages'
    # catalogs, not just one -- this is what was causing the 400 errors
    # whenever a picked artist belonged to the second language.
    language_tokens = [t for t in payload.language.split() if t]
    valid_artist_pool = set()
    for tok in language_tokens:
        valid_artist_pool.update(LANGUAGE_ARTIST_MAP.get(tok, []))

    invalid_artists = [a for a in payload.selected_artists if a not in valid_artist_pool]
    if invalid_artists:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=(
                f"These artists are not part of the selected language catalog(s) "
                f"({', '.join(language_tokens)}): {invalid_artists}"
            )
        )

    recommender = request.app.state.recommender
    if not recommender:
        raise HTTPException(status_code=500, detail="Recommendation Engine is offline.")

    try:
        loop = asyncio.get_event_loop()
        playlist = await loop.run_in_executor(
            None,
            lambda: recommender.generate_playlist(
                emotion=payload.emotion,
                language=payload.language,
                artists=payload.selected_artists
            )
        )

        if not playlist:
            raise HTTPException(status_code=404, detail="No matching tracks found.")

        track_ids = [t.get("track_id") for t in playlist if "track_id" in t]
        try:
            SupabaseCRUD.save_mood_history(
                user_id=payload.user_id,
                emotion=payload.emotion,
                confidence=payload.confidence,
                language=payload.language,
                artists=payload.selected_artists,
                recommended_tracks=track_ids
            )
        except Exception as db_err:
            logger.warning(f"Failed to log mood history to Supabase (Non-Fatal): {db_err}")

        return {
            "status": "success",
            "detected_emotion": payload.emotion,
            "total_tracks": len(playlist),
            "playlist": playlist
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))