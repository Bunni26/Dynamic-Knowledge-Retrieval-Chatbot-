import os
import shutil
from pathlib import Path
from fastapi import UploadFile
from app.config import settings


async def save_upload_file(upload_file: UploadFile) -> Path:
    os.makedirs(settings.upload_dir, exist_ok=True)
    
    file_path = Path(settings.upload_dir) / upload_file.filename
    
    with open(file_path, "wb") as buffer:
        content = await upload_file.read()
        buffer.write(content)
    
    return file_path


def cleanup_file(file_path: Path):
    try:
        if file_path.exists():
            os.remove(file_path)
    except Exception as e:
        print(f"Error cleaning up file {file_path}: {e}")


def cleanup_upload_dir():
    try:
        if os.path.exists(settings.upload_dir):
            shutil.rmtree(settings.upload_dir)
            os.makedirs(settings.upload_dir, exist_ok=True)
    except Exception as e:
        print(f"Error cleaning upload directory: {e}")
