from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class SingleTrackSchema(BaseModel):
    track_id: str
    track_name: str
    artist_name: str
    album_name: Optional[str] = None
    thumbnail: Optional[str] = None
    preview_audio_url: Optional[str] = None
    store_url: Optional[str] = None
    matched_emotion: Optional[str] = None

class EmotionAnalysisResponse(BaseModel):
    status: str
    emotion: str
    confidence: float
    language: str
    selected_artists: List[str]
    total_tracks: int
    playlist: List[Dict[str, Any]]