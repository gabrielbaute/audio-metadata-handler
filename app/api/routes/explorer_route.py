from fastapi import APIRouter, Depends, HTTPException
from pathlib import Path

from app.services.file_explorer_service import FileService
from app.models import ArtistAlbumFolder, AlbumFolder, DirectoriesList, DirectoryStats, ArtistDirectory
from app.api.dependencies import get_file_service, get_music_path

router = APIRouter(prefix="/explorer", tags=["Explorer"])

@router.get("/artists", response_model=DirectoriesList)
async def get_artists(service: FileService = Depends(get_file_service)):
    music_path = get_music_path()
    result = service.map_directories_to_model(music_path)
    return result

@router.get("/artist/{artist_name}", response_model=ArtistAlbumFolder)
async def get_artist_details(artist_name: str, service: FileService = Depends(get_file_service)):
    music_path = get_music_path()
    artist_path = music_path / artist_name
    
    result = service.get_artist_albums(artist_path)
    if not result:
        raise HTTPException(status_code=404, detail="Artista no encontrado")
    return result

@router.get("/{artist_name}/albums/{album_name}", response_model=AlbumFolder)
async def get_album_details(artist_name: str, album_name: str, service: FileService = Depends(get_file_service)):
    artis_path = get_music_path() / artist_name
    album_path = artis_path / album_name
    
    result = service.get_album_details(album_path)
    if not result:
        raise HTTPException(status_code=404, detail="Álbum no encontrado")
    return result