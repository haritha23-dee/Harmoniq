from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.api_router import api_router
from app.ml.emotion_detection import EmotionDetector
from app.ml.recommendation_engine import MusicRecommender

ml_models = {}      #global dictionary to hold ml models

@asynccontextmanager
async def lifespan(app: FastAPI):       #exefcution from start and shutdown the server
    print("Loading Models into memory")
    ml_models["emotion_detector"]=EmotionDetector()
    ml_models["recommendation_system"]=MusicRecommender()
    print("Models loaded successfully. API IS READY!")

    yield  #app is running

    print("Shutting down and clearning models from memory...")
    ml_models.clear()

app = FastAPI(
    title="Harmoniq",
    description="Emotion-Based Music Recommender System's API",
    version = "2.0.0",
    lifespan=lifespan
)

#CORS part
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],           #need to restrict this in FE when in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#include all API Routes via /api/v1
app.include_router(api_router, prefix="/api/v1")
