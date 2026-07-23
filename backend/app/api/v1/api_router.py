from fastapi import APIRouter
from app.api.v1.endpoints import auth, music, emotion

api_router = APIRouter()

#grouping endpoints by tags makes the auto-generated Swagger UI (/docs) super clean
api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
api_router.include_router(music.router, prefix="/music", tags=["Spotify & Music"])
api_router.include_router(emotion.router, prefix="/emotion", tags=["AI Engine"])