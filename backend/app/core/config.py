import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Harmoniq"
    API_V1_STR: str = "/api/v1"
    
    # Supabase Secrets
    SUPABASE_URL: str
    SUPABASE_KEY: str
    
    # Frontend CORS Origins
    FRONTEND_URL: str = "http://localhost:5500"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        extra = "ignore"

settings = Settings()