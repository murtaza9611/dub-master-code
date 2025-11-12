from app.utils.audio_utils import extract_audio, convert_mp3_to_wav, get_duration, adjust_speed
from app.utils.video_utils import extract_still_image
from app.services.openai_service import translate_text, generate_hindi_audio
from app.services.whisper_service import transcribe_audio
from app.services.sadtalker_service import run_sadtalker
from app.core.config import settings
from pathlib import Path
import asyncio

async def run_pipeline(video_path: str):
    # Paths
    en_audio = f"{settings.UPLOAD_PROCESSING_DIR}/english_audio.wav"
    hi_audio_mp3 = f"{settings.UPLOAD_PROCESSING_DIR}/hindi_audio.mp3"
    hi_audio_wav = f"{settings.UPLOAD_PROCESSING_DIR}/hindi_audio.wav"
    synced_audio = f"{settings.UPLOAD_PROCESSING_DIR}/hindi_audio_synced.wav"
    still_image = f"{settings.UPLOAD_PROCESSING_DIR}/avatar.jpg"

    # 1. Audio Extraction & Transcription
    extract_audio(video_path, en_audio)
    print("Audio Extracted")
    english_text = transcribe_audio(en_audio)
    print("English Text")
    hindi_text = translate_text(english_text)
    print("Hindi Text")

    # 2. TTS
    await generate_hindi_audio(hindi_text, hi_audio_mp3)
    print("Generated Hindi Audio")
    convert_mp3_to_wav(hi_audio_mp3, hi_audio_wav)
    print("Converted Hindi Audio")

    # 3. Duration Match
    video_dur = get_duration(video_path)
    print(f"Video Duration: {video_dur}")
    audio_dur = get_duration(hi_audio_wav)
    print(f"Audio Duration: {audio_dur}")

    final_audio = synced_audio if abs(audio_dur - video_dur) > 0.1 else hi_audio_wav
    if final_audio == synced_audio:
        adjust_speed(hi_audio_wav, synced_audio, video_dur / audio_dur, is_video=False)
    print("Speed Adjusted")

    # 4. Still image & Lip-sync
    extract_still_image(video_path, still_image)
    print("Still Image Extracted")
    
    # run_sadtalker(still_image, final_audio, settings.OUTPUT_DIR)

    try:
        await asyncio.to_thread(run_sadtalker, still_image, final_audio, settings.OUTPUT_DIR)
        print("SadTalker Lip-sync Completed")
    except Exception as e:
        print(f"SadTalker failed: {e}")
        raise RuntimeError("Lip-syncing failed.")

    return {
        "video_path": str(Path(settings.OUTPUT_DIR) / "results.mp4"),
        "english_text": english_text,
        "hindi_text": hindi_text
    }
