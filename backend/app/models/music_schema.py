from pydantic import BaseModel, Field, field_validator
from typing import List
from app.core.constants import LANGUAGE_ARTIST_MAP

class LanguageSelectRequest(BaseModel):
    language: str

    @field_validator('language')
    def validate_language(cls, v):
        if v not in LANGUAGE_ARTIST_MAP:
            raise ValueError(f"Language '{v}' is not supported. Pick from: {list(LANGUAGE_ARTIST_MAP.keys())}")
        return v

class RecommendationRequest(BaseModel):
    user_id: str
    emotion: str
    language: str
    selected_artists: List[str] = Field(..., min_items=2, max_items=2, description="Strictly select exactly 2 artists")

    @field_validator('language')
    def validate_lang(cls, v):
        if v not in LANGUAGE_ARTIST_MAP:
            raise ValueError("Invalid language selection.")
        return v

    @field_validator('selected_artists')
    def validate_artists(cls, v, info):
        # Ensure artists belong to the selected language
        lang = info.data.get('language')
        if lang and lang in LANGUAGE_ARTIST_MAP:
            allowed_artists = LANGUAGE_ARTIST_MAP[lang]
            for artist in v:
                if artist not in allowed_artists:
                    raise ValueError(f"Artist '{artist}' is not valid for language '{lang}'.")
        return v