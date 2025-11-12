from pydantic_settings import BaseSettings
from dotenv import load_dotenv
from pathlib import Path
import os

load_dotenv()

class Settings(BaseSettings):
    OPENAI_API_KEY: str = os.environ.get("OPENAI_API_KEY")
    OPENAI_TEXT_MODEL_NAME: str = "gpt-4o-mini"
    OPENAI_SPEECH_MODEL_NAME: str = "tts-1"
    ELEVEN_LABS_API_KEY: str = os.environ.get("ELEVEN_LABS_API_KEY")

    BASE_DIR: Path = Path(__file__).resolve().parent.parent.parent  # app/core/config.py -> app -> api -> backend

    LIP_SYNCHRONIZATION_MODEL_DIR: Path = BASE_DIR / "SadTalker"
    
    UPLOAD_PROCESSING_DIR: Path = Path("uploads")
    OUTPUT_PROCESSING_DIR: Path = Path(r"dub-master-frontend\frontend\uploads")

    UPLOAD_DIR: Path = BASE_DIR / "uploads"
    OUTPUT_DIR: Path = BASE_DIR / "uploads"

    TTS_VOICE_ID: str = "onyx"
    WHISPER_MODEL: str = "base"

    class Config:
        env_file = ".env"


settings = Settings()
