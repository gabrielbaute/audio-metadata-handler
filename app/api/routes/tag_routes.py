from fastapi import APIRouter, Depends, HTTPException
from pathlib import Path
from typing import List

from app.api.dependencies import get_tag_service, get_file_service, get_music_path
from app.services import TagService, FileService
from app.models import AudioFile, GenreUpdateRequest, AudioFilesList, FileTags, FileTagsList


router = APIRouter(prefix="/tags", tags=["Tags"])

@router.get("/genres/{file_path:path}", response_model=FileTags)
async def get_file_genres(
    file_path: str, 
    file_service: FileService = Depends(get_file_service),
    tag_service: TagService = Depends(get_tag_service)
):
    """
    Retrieves the genre tags for a specific audio file.
    """
    path_obj = Path(file_path)
    if not path_obj.exists():
        raise HTTPException(status_code=404, detail="Archivo no encontrado")
    
    audio_file = file_service.load_file(path_obj)
    file_tags = tag_service.parse_audio_tags(audio_file)
    return file_tags

@router.get("/genres/{artist}/{album}", response_model=FileTagsList)
async def get_album_genres(
    artist: str, 
    album: str, 
    file_service: FileService = Depends(get_file_service),
    tag_service: TagService = Depends(get_tag_service)
):
    """
    Retrieves the genre tags for all audio files within a specific album directory.
    """
    album_path = get_music_path() / artist / album
    album_files = file_service.get_audio_files(album_path)
    algum_tags = tag_service.process_audio_files(album_files.audio_files)
    return algum_tags

@router.get("/genres/{artist}", response_model=List[FileTagsList])
async def get_artist_genres(
    artist: str,
    file_service: FileService = Depends(get_file_service),
    tag_service: TagService = Depends(get_tag_service)
):
    """
    Retrieves the genre tags for all audio files within a specific artist directory.
    """
    artist_path = get_music_path() / artist
    
    if not artist_path.is_dir():
        raise HTTPException(status_code=404, detail="Artista no encontrado")
    
    try:
        artist_albums = file_service.get_artist_albums(artist_path)
        
        if not artist_albums:
            raise HTTPException(status_code=404, detail="Álbumes no encontrados")
        
        artist_genres = []
        for album in artist_albums.albums:
            album_path = album.path
            album_files = file_service.get_audio_files(album_path)
            album_genres = tag_service.process_audio_files(album_files.audio_files)
            artist_genres.append(album_genres)
        
        return artist_genres
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/set-genre/{file_path:path}", response_model=AudioFile)
async def update_file_genre(
    file_path: str, 
    payload: GenreUpdateRequest,
    file_service: FileService = Depends(get_file_service),
    tag_service: TagService = Depends(get_tag_service)
):
    path_obj = Path(file_path)
    # Convertimos Path a AudioFile para que set_genre sea feliz
    audio_file = file_service.load_file(path_obj)
    
    # Aplicamos el cambio
    updated_audio = tag_service.set_genre(audio_file, payload.genre)
    
    return updated_audio

@router.post("/set-genre/{artist}/{album}", response_model=List[str])
async def update_album_genre(
    artist: str, 
    album: str, 
    payload: GenreUpdateRequest,
    file_service: FileService = Depends(get_file_service),
    tag_service: TagService = Depends(get_tag_service)
):
    """
    Updates the genre tag for all audio files within a specific album directory.
    """
    album_path = get_music_path() / artist / album
    
    if not album_path.is_dir():
        raise HTTPException(status_code=404, detail="Album directory not found")

    try:
        # 1. Obtenemos la lista de archivos de audio usando tu FileService existente
        audio_files_list = file_service.get_audio_files(album_path)
        
        updated_files = []
        # 2. Iteramos y aplicamos el cambio con TagService
        for audio_file in audio_files_list.audio_files:
            tag_service.set_genre(audio_file, payload.genre)
            updated_files.append(audio_file.file_name)
            
        return updated_files
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error writing tags: {str(e)}")