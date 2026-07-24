from fastapi import APIRouter, HTTPException, UploadFile, File, status, Request
import asyncio
import logging

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/analyze")
async def analyze_face(
    request: Request,
    image: UploadFile = File(...)
):
    """
    LIGHTWEIGHT endpoint -- image in, emotion+confidence out. No playlist,
    no Supabase logging, no language/artist params. Designed to be called
    every 2-3 seconds for continuous live emotion detection without also
    hitting the iTunes API on every single call (that happens separately
    in /music/recommend-5, called less often).
    """
    try:
        image_bytes = await image.read()
        if not image_bytes:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Empty image payload received."
            )

        detector = request.app.state.emotion_detector
        if not detector:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Emotion detector is not initialized."
            )

        # Run blocking DeepFace inference in a threadpool so it doesn't
        # freeze the event loop -- important since this gets called every
        # few seconds per active user.
        loop = asyncio.get_event_loop()
        detected_emotion, confidence = await loop.run_in_executor(
            None, detector.predict_from_bytes, image_bytes
        )

        return {
            "status": "success",
            "emotion": detected_emotion,
            "confidence": confidence
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Emotion detection failure: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Emotion detection failed: {str(e)}"
        )


@router.get("/status")
def emotion_status():
    return {"status": "Emotion endpoint is alive"}