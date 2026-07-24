from fastapi import APIRouter
from app.api.v1.endpoints import auth, music, emotion, profile

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(emotion.router, prefix="/emotion", tags=["Emotion & AI"])
api_router.include_router(music.router, prefix="/music", tags=["Music & Catalog"])
api_router.include_router(profile.router, prefix="/profile", tags=["Profile & History"])