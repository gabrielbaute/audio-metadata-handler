from pathlib import Path
from fastapi import Depends

from app.services import FileService, TagService
from app.settings import AppSettings

def get_file_service():
    """
    Get FileService instance
    """
    return FileService()

def get_tag_service():
    """
    Get TagService instance
    """
    return TagService()

def get_music_path():
    """
    Get music path
    """
    base_path = Path(AppSettings.MUSIC_DIR)
    return base_path
