import uuid
from typing import List
from pathlib import Path
from pydantic import BaseModel, Field

from app.enums import Format

class AudioFile(BaseModel):
    id: uuid.UUID = Field(..., description="ID of the audio file")
    file_path: Path = Field(..., description="Path to the audio file")
    file_name: str = Field(..., description="Name of the audio file")
    file_format: Format = Field(..., description="Format of the audio file")
    file_size: int = Field(..., description="Size of the audio file in bytes")

class AudioFilesList(BaseModel):
    count: int = Field(..., description="Count of files found")
    total_size: int = Field(..., description="Total size of files in bytes")
    audio_files: List[AudioFile] = Field(..., description="List of audio files found")