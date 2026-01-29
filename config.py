from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    BACKEND2_BASE_URL: str
    FIREBASE_PROJECT_ID: Optional[str] = None
    FIREBASE_CLIENT_EMAIL: Optional[str] = None
    FIREBASE_PRIVATE_KEY: Optional[str] = None
    
    DEBUG: bool = False
    APP_NAME: str = "DaySense AI - Backend3"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
