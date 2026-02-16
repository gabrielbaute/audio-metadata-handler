"""
Module for defining the API health routes.
"""
from fastapi import APIRouter, status, HTTPException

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
def ready_check():
    """Ready check endpoint to verify API is ready to accept requests."""
    return {
        "status": "OK",
        "message": "API is ready to accept requests",
    }