from fastapi import APIRouter, UploadFile, File, status
from fastapi.responses import JSONResponse
from pathlib import Path
import shutil
import time
from app.core.config import settings
from app.services.processing_pipeline import run_pipeline

video_upload_router = APIRouter()

@video_upload_router.post("/upload-video/")
async def upload_video(file: UploadFile = File(...)):
    try:
        start_time = time.time()

        if file.content_type != "video/mp4" or not file.filename.lower().endswith(".mp4"):
            return JSONResponse(content={"succeeded": False, "message": "Only .mp4 video files are allowed.", "status_code": status.HTTP_400_BAD_REQUEST}, status_code=status.HTTP_400_BAD_REQUEST)

        video_path = settings.UPLOAD_PROCESSING_DIR / file.filename
        print(video_path)
        with video_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Run the dubbing + SadTalker pipeline
        result  = await run_pipeline(video_path)
        output_video_path = result["video_path"]
        english_text = result["english_text"]
        hindi_text = result["hindi_text"]

        print(output_video_path)

        # Compute relative path to serve via static /uploads
        output_relative_path = Path(output_video_path).relative_to(settings.OUTPUT_DIR)

        video_url = f"http://127.0.0.1:7171/uploads/{output_relative_path}"

        data = {"file_path": video_url, "time_taken": f"{time.time()-start_time} seconds", "english_text": english_text, "hindi_text": hindi_text}
    
        return JSONResponse(content={"succeeded": True, "message": "Response Generated Successfully", "status_code": status.HTTP_200_OK, "data": data}, status_code=status.HTTP_200_OK)

    except Exception as e:
        return JSONResponse(content={"succeeded": False, "message": f"An error occured: {str(e)}", "status_code": status.HTTP_500_INTERNAL_SERVER_ERROR}, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
