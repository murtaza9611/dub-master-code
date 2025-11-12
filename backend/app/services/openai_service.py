from openai import OpenAI
from app.core.config import settings

OPENAI_API_KEY = settings.OPENAI_API_KEY
OPENAI_TEXT_MODEL_NAME = settings.OPENAI_TEXT_MODEL_NAME
OPENAI_SPEECH_MODEL_NAME = settings.OPENAI_SPEECH_MODEL_NAME

client = OpenAI(api_key=OPENAI_API_KEY)

def translate_text(text: str) -> str:
    response = client.chat.completions.create(
        model=OPENAI_TEXT_MODEL_NAME,
        messages=[
            {"role": "system", "content": "Translate to formal Hindi suitable for dubbing."},
            {"role": "user", "content": text}
        ]
    )
    return response.choices[0].message.content.strip()

async def generate_hindi_audio(text: str, output_path: str):
    response = client.audio.speech.create(
        model=OPENAI_SPEECH_MODEL_NAME,
        voice=settings.TTS_VOICE_ID,
        input=text
    )
    response.stream_to_file(output_path)
