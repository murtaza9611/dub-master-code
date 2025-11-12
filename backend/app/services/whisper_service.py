import whisper
from app.core.config import settings

model = whisper.load_model(settings.WHISPER_MODEL, device="cuda")

def transcribe_audio(audio_path: str) -> str:
    result = model.transcribe(audio_path)
    return result['text']
