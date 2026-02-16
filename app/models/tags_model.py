import uuid
from typing import Optional, List
from pydantic import BaseModel, Field

from app.enums import Bitrate

class FileTags(BaseModel):
    id: Optional[uuid.UUID] = Field(None, description="ID of the file for processing purpose")
    title: Optional[List[str]] = Field(None, description="Title of the file")
    artist: Optional[List[str]] = Field(None, description="Artist of the file")
    album_artist: Optional[List[str]] = Field(None, description="Album artist of the file")
    album: Optional[List[str]] = Field(None, description="Album of the file")
    genres: Optional[List[str]] = Field(None, description="Genre of the file")
    year: Optional[int] = Field(None, description="Year of the file")
    number_track: Optional[List[str]] = Field(None, description="Track number of the file")
    duration: Optional[int] = Field(None, description="Duration of the file in seconds")
    comment: Optional[str] = Field(None, description="Comment of the file")
    bitrate: Optional[Bitrate] = Field(None, description="Bitrate of the file")
    sample_rate: Optional[int] = Field(None, description="Sample rate of the file")
    lyrics: Optional[str] = Field(None, description="Lyrics of the file")
    composer: Optional[str] = Field(None, description="Composer of the file")
    publisher: Optional[str] = Field(None, description="Publisher of the file")
    copyright: Optional[str] = Field(None, description="Copyright of the file")
    encoded_by: Optional[str] = Field(None, description="Encoded by of the file")
    encoded_with: Optional[str] = Field(None, description="Encoded with of the file")
    part_of_a_set: Optional[str] = Field(None, description="Part of a set of the file")
    disc_number: Optional[List[str]] = Field(None, description="Disc number of the file")
    compilation: Optional[bool] = Field(None, description="Compilation of the file")
    mood: Optional[str] = Field(None, description="Mood of the file")
    language: Optional[str] = Field(None, description="Language of the file")

class FileTagsList(BaseModel):
    count: int = Field(..., description="Count of files found")
    metadata: List[FileTags] = Field(..., description="List of metadata found")