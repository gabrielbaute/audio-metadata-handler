from pydantic import BaseModel, Field

class GenreUpdateRequest(BaseModel):
    """Schema for updating the genre of a file or directory."""
    genre: str = Field(..., example="Progressive Rock", description="New genre to apply")