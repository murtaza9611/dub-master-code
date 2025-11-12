import shutil
from pathlib import Path

def save_upload(file, upload_dir: Path):
    file_path = upload_dir / file.filename
    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    return str(file_path.resolve())
