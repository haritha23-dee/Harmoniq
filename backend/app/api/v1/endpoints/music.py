from fastapi import APIRouter, Query, HTTPException
from typing import List
from app.services.spotify_api import SpotifyService

router = APIRouter()
spotify_service = SpotifyService()

@router.get("/onboarding/artists")
async def get_onboarding_artists(
    languages: List[str] = Query(..., description="List of 1 to 3 languages")
):
    try:
        artists = spotify_service.get_top_artists_by_languages(
            languages=languages, 
            total_limit=15
        )
        return {"status": "success", "artists": artists}
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))