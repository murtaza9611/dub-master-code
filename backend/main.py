from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.api.router import api_router
from app.core.config import settings
from pathlib import Path
import uvicorn
import os

app = FastAPI()

# CORS Middleware (optional, useful for frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change to frontend origin in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure uploads folder exists
os.makedirs(settings.OUTPUT_DIR, exist_ok=True)

# Mount the uploads folder to serve static files
app.mount("/uploads", StaticFiles(directory=str(settings.OUTPUT_DIR)), name="uploads")

# Include API router
app.include_router(api_router, prefix="/api")

# Uvicorn server entrypoint
if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=7171)
