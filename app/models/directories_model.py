import uuid
from typing import List, Optional
from pathlib import Path
from pydantic import BaseModel, Field, field_validator

class ArtistDirectory(BaseModel):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, description="ID of the directory for control purpose")
    name: str = Field(..., description="Name of the artist")
    path: Path = Field(..., description="Path to the artist directory")
    albums_count: int = Field(..., ge=0, description="Count of albums found")
    albums_dir: List[Path] = Field(default_factory=list, description="List of album directories")
    
    @field_validator('path')
    @classmethod
    def validate_path(cls, v: Path) -> Path:
        """Validate that the path exists and is a directory."""
        if not v.exists():
            raise ValueError(f"Path does not exist: {v}")
        if not v.is_dir():
            raise ValueError(f"Path is not a directory: {v}")
        return v
    
    @field_validator('albums_dir', mode='before')
    @classmethod
    def validate_albums(cls, v: List[Path]) -> List[Path]:
        """Validate that all album paths are directories."""
        for album_path in v:
            if not album_path.is_dir():
                raise ValueError(f"Album path is not a directory: {album_path}")
        return v
    
    class Config:
        json_encoders = {
            Path: str,
            uuid.UUID: str
        }
        arbitrary_types_allowed = True

class DirectoriesList(BaseModel):
    count: int = Field(..., ge=0, description="Count of directories found")
    directories: List[ArtistDirectory] = Field(default_factory=list, description="List of directories found")
    
    @field_validator('count')
    @classmethod
    def validate_count(cls, v: int, info):
        """Ensure count matches the actual number of directories."""
        if 'directories' in info.data and v != len(info.data['directories']):
            raise ValueError(f"Count {v} does not match actual directories count {len(info.data['directories'])}")
        return v
    
    def add_directory(self, directory: ArtistDirectory) -> None:
        """Add a directory and update count."""
        self.directories.append(directory)
        self.count = len(self.directories)

class DirectoryStats(BaseModel):
    path: Path = Field(..., description="Path to the directory")
    total_audio_files: int = Field(..., ge=0, description="Count of audio files found")
    total_size_bytes: int = Field(..., ge=0, description="Total size of audio files in bytes")
    total_size_mb: float = Field(..., ge=0.0, description="Total size of audio files in MB")
    formats: dict = Field(..., description="Count of audio files by format")
    artists_count: int = Field(..., ge=0, description="Count of artists found")