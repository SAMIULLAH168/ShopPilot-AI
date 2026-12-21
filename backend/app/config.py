import os
from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()

class Settings(BaseSettings):
    DATABASE_URL: str = os.getenv("DATABASE_URL", "")
    MONGODB_URI: str = os.getenv("MONGODB_URI", "")
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    MONGODB_DATABASE: str = os.getenv("MONGODB_DATABASE", "")
    
    class Config:
        env_file = ".env"

settings = Settings()