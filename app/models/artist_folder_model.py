import uuid
from typing import List, Optional
from pathlib import Path
from pydantic import BaseModel, Field, field_validator

class AlbumFolder(BaseModel):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, description="ID of the album folder")
    name: str = Field(..., description="Name of the album")
    path: Path = Field(..., description="Path to the album directory")
    track_count: int = Field(0, ge=0, description="Number of tracks in the album")
    total_size: int = Field(0, ge=0, description="Total size of the album in bytes")
    formats: List[str] = Field(default_factory=list, description="List of audio formats found in the album")
    cover_path: Optional[Path] = Field(None, description="Path to the album cover")

    @field_validator('path')
    @classmethod
    def validate_path(cls, v: Path) -> Path:
        """Validate that the path exists and is a directory."""
        if not v.exists():
            raise ValueError(f"Path does not exist: {v}")
        if not v.is_dir():
            raise ValueError(f"Path is not a directory: {v}")
        return v

class ArtistAlbumFolder(BaseModel):
    name: str = Field(..., description="Name of the artist")
    path: Path = Field(..., description="Path to the artist directory")
    total_albums: int = Field(0, ge=0, description="Total number of albums found")
    albums: List[AlbumFolder] = Field(default_factory=list, description="List of album folders")
    total_size: int = Field(0, ge=0, description="Total size of the artist in bytes")
    total_tracks: int = Field(0, ge=0, description="Total number of tracks in the artist")