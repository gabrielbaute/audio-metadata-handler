"""
Module for defining the API health routes.
"""
from pathlib import Path
from fastapi import APIRouter, status, HTTPException, Depends
from app.api.dependencies import get_music_path

from app.settings import AppSettings

router = APIRouter(prefix="/health", tags=["Health"])

@router.get("/", status_code=status.HTTP_200_OK)
def health_check():
    """Health check endpoint to verify API is running."""
    return {
        "status": "OK",
        "message": "API is running",
        "service": f"{AppSettings.NAME} API",
        "version": AppSettings.VERSION
        }

@router.get("/ready", status_code=status.HTTP_200_OK)
def ready_check(music_path: Path = Depends(get_music_path)):
    """Verifica que la API esté lista y el almacenamiento sea accesible."""
    if not music_path.exists() or not music_path.is_dir():
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE, 
            detail="Music directory is not accessible"
        )
    return {
        "status": "Ready",
        "storage": "Connected",
        "path": str(music_path)
    }