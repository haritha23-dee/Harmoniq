from fastapi import APIRouter, HTTPException, UploadFile, File, Form, status, Request
import json
from typing import List
from app.services.supabase_crud import SupabaseCRUD
from fastapi import FastAPI

router = APIRouter()

@router.post("/analyze")
async def analyze_face_and_recommend(
    request: Request,
    user_id: str = Form(...),
    language: str = Form(...),
    artists: str = Form(...),  # Expects JSON string array e.g. '["Artist 1", "Artist 2"]'
    image: UploadFile = File(...)
):
    """
    1. Receives raw image bytes from HTML5 webcam snapshot.
    2. Runs DeepFace model inference to detect facial expression.
    3. Triggers iTunes recommendation engine for 5 tracks matching language + artists.
    4. Logs session to Supabase database.
    """
    try:
        # Parse comma separated values updation part
        artist_list: List[str] = [a.strip() for a in artists.split(",") if a.strip()]
        if len(artist_list) != 2:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, 
                detail="You must select exactly 2 artists."
            )

        # Extract image bytes
        image_bytes = await image.read()
        if not image_bytes:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, 
                detail="Empty image payload received."
            )

        
        from app.main import ml_models
        # Retrieve loaded instances from main.py lifespan
        detector = ml_models.get("emotion_detector")
        recommender = ml_models.get("recommender")

        if not detector or not recommender:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
                detail="AI Engine models are not initialized."
            )

        #Detect Emotion
        detected_emotion, confidence = detector.predict_from_bytes(image_bytes)

        #Generate 5-Song Playlist
        playlist = recommender.generate_playlist(
            emotion=detected_emotion,
            language=language,
            artists=artist_list
        )

        #Log Scan Session to Supabase
        track_ids = [t.get("track_id") for t in playlist if "track_id" in t]
        SupabaseCRUD.save_mood_history(
            user_id=user_id,
            emotion=detected_emotion,
            confidence=confidence,
            language=language,
            artists=artist_list,
            recommended_tracks=track_ids
        )

        return {
            "status": "success",
            "emotion": detected_emotion,
            "confidence": confidence,
            "language": language,
            "selected_artists": artist_list,
            "total_tracks": len(playlist),
            "playlist": playlist
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail=f"Inference pipeline failure: {str(e)}"
        )

@router.get("/status")
def emotion_status():
    return {"status": "Emotion endpoint is lalive"}