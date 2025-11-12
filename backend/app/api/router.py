from fastapi import APIRouter
from app.api.endpoints.video_processing import video_upload_router

api_router = APIRouter()
api_router.include_router(video_upload_router, tags=["Video Processing"])
