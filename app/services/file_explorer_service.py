import json
import uuid
import logging
from pathlib import Path
from typing import Optional

from app.enums import Format
from app.models import (
    AudioFile, 
    AudioFilesList, 
    DirectoriesList, 
    ArtistDirectory, 
    DirectoryStats, 
    AlbumFolder, 
    ArtistAlbumFolder
    )

class FileService:
    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)

    def _find_cover_image(self, album_path: Path) -> Optional[Path]:
        """
        Find cover image in album directory.
        
        Args:
            album_path (Path): Path to album directory.
            
        Returns:
            Optional[Path]: Path to cover image if found.
        """
        cover_patterns = ['cover.jpg', 'cover.png', 'folder.jpg', 'front.jpg', 'album.jpg']
        for pattern in cover_patterns:
            cover = album_path / pattern
            if cover.exists():
                return cover
        
        # Buscar cualquier imagen que pueda ser carátula
        for file in album_path.glob("*.[jJ][pP][gG]"):
            if 'cover' in file.stem.lower() or 'front' in file.stem.lower() or 'folder' in file.stem.lower():
                return file
        
        return None

    def parse_format(self, file_suffix: str) -> Format:
        """
        Parse format string to Format enum.

        Args:
            file_suffix (str): Format string.

        Returns:
            Format: Format enum.
        """
        format_map = {
            ".mp3": Format.MP3,
            ".wav": Format.WAV,
            ".ogg": Format.OGG,
            ".flac": Format.FLAC,
            ".opus": Format.OPUS,
            ".aac": Format.AAC,
            ".aiff": Format.AIFF,
            ".m4a": Format.M4A,
            ".m4b": Format.M4B
        }
        
        if file_suffix in format_map:
            return format_map[file_suffix]
        
        raise ValueError(f"Unsupported file format: {file_suffix}")
    
    def load_file(self, file_path: Path) -> AudioFile:
        """
        Load a file.

        Args:
            file_path (Path): Path to the file.

        Returns:
            AudioFile: Audio file.
        """
        try:
            audio_file = AudioFile(
                id=uuid.uuid4(),
                file_path=file_path,
                file_name=file_path.name,
                file_format=self.parse_format(file_path.suffix),
                file_size=file_path.stat().st_size
            )
            return audio_file
        except Exception as e:
            self.logger.error(f"Error loading file: {e}")
            raise ValueError(f"Error loading file: {e}")

    def get_audio_files(self, path: Path) -> AudioFilesList:
        """
        Get all audio files in a directory.

        Args:
            path (Path): Path to the directory.

        Returns:
           AudioFilesList: List of audio files.
        """
        try:
            audio_files = []
            for file_path in path.rglob("*"):
                if file_path.is_file():
                    if file_path.suffix not in Format.to_list():
                        continue
                    audio_file = self.load_file(file_path)
                    audio_files.append(audio_file)
            return AudioFilesList(
                count=len(audio_files),
                total_size=sum(f.file_size for f in audio_files),
                audio_files=audio_files
            )
        except Exception as e:
            self.logger.error(f"Error getting audio files: {e}")
            raise ValueError(f"Error getting audio files: {e}") 

    def map_directories_to_model(self, root_path: Path) -> DirectoriesList:
        """
        Map directory structure to Pydantic models.
        
        Args:
            root_path (Path): Path to the main directory containing artist folders.
            
        Returns:
            DirectoriesList: Structured list of artist directories with their albums.
            
        Example:
            >>> result = map_directories_to_model(Path('/music'))
            >>> print(result.model_dump_json(indent=2))
        """
        if not root_path.is_dir():
            self.logger.error(f"Path does not exist: {root_path}")
            return DirectoriesList(count=0, directories=[])
        
        directories_list = DirectoriesList(count=0, directories=[])
        
        for artist_path in root_path.iterdir():
            if artist_path.is_dir():
                # Get all subdirectories (albums)
                albums = [album for album in artist_path.iterdir() if album.is_dir()]
                
                # Create artist directory model
                artist_dir = ArtistDirectory(
                    name=artist_path.name,
                    path=artist_path,
                    albums_count=len(albums),
                    albums_dir=albums
                )
                
                directories_list.add_directory(artist_dir)
        
        return directories_list

    def filter_artists_by_albums(self, directories: DirectoriesList, min_albums: int = 1) -> DirectoriesList:
        """
        Filter artists that have at least `min_albums` albums.
        
        Args:
            directories (DirectoriesList): Directories to filter.
            min_albums (int): Minimum number of albums.
            
        Returns:
            DirectoriesList: Filtered directories.
        """
        filtered = [d for d in directories.directories if d.albums_count >= min_albums]
        return DirectoriesList(count=len(filtered), directories=filtered)

    def find_artist_by_name(self, directories: DirectoriesList, name: str) -> Optional[ArtistDirectory]:
        """
        Find an artist by name (case-insensitive, partial match).

        Args:
            directories (DirectoriesList): Directories to search in.
            name (str): Name of the artist to search for.

        Returns:
            Optional[ArtistDirectory]: Artist directory if found, None otherwise.
        """
        name_lower = name.lower()
        for artist in directories.directories:
            if name_lower in artist.name.lower():
                return artist
        return None

    def get_artist_albums(self, artist_path: Path) -> Optional[ArtistAlbumFolder]:
        """
        Get detailed information about an artist's albums.
        
        Args:
            artist_path (Path): Path to the artist directory.
            
        Returns:
            Optional[ArtistAlbumFolder]: Artist album folder if exists, None otherwise.
        """
        if not artist_path.is_dir():
            self.logger.warning(f"Artist path does not exist: {artist_path}")
            return None
        
        try:
            albums = []
            for album_path in artist_path.iterdir():
                if album_path.is_dir():
                    album = self.get_album_details(album_path)
                    if album:
                        albums.append(album)
            
            if not albums:
                self.logger.warning(f"No albums found for artist: {artist_path.name}")
                return None
            
            artist_album_folder = ArtistAlbumFolder(
                name=artist_path.name,
                path=artist_path,
                total_albums=len(albums),
                albums=albums,
                total_size=sum(album.total_size for album in albums),
                total_tracks=sum(album.track_count for album in albums)
            )
            
            return artist_album_folder
            
        except Exception as e:
            self.logger.error(f"Error getting artist albums for {artist_path}: {e}")
            return None

    def get_album_details(self, album_path: Path) -> Optional[AlbumFolder]:
        """
        Get detailed information about an album.

        Args:
            album_path (Path): Path to the album directory.

        Returns:
            Optional[AlbumFolder]: Album folder if exists, None otherwise.
        """
        if not album_path.is_dir():
            self.logger.warning(f"Album path does not exist: {album_path}")
            return None

        try:
            # Get all audio files in the album
            audio_files = self.get_audio_files(album_path)
            
            # Detectar posibles carátulas
            cover_path = self._find_cover_image(album_path)
            
            album = AlbumFolder(
                id=uuid.uuid4(),
                name=album_path.name,
                path=album_path,
                track_count=audio_files.count,
                total_size=audio_files.total_size,
                formats=list(set(f.file_format.value for f in audio_files.audio_files)),
                cover_path=cover_path
            )
            
            return album

        except Exception as e:
            self.logger.error(f"Error processing album {album_path}: {e}")
            return None

    def get_directory_stats(self, path: Path) -> DirectoryStats:
        """
        Get statistics about a directory.
        
        Args:
            path (Path): Path to analyze.
            
        Returns:
            DirectoryStats: Directory statistics.
        """
        if not path.is_dir():
            # Devolver un objeto DirectoryStats vacío en lugar de {}
            return DirectoryStats(
                path=path,
                total_audio_files=0,
                total_size_bytes=0,
                total_size_mb=0,
                formats={},
                artists_count=0
            )
            
        total_files = 0
        total_size = 0
        formats_count = {}
        
        for file_path in path.rglob("*"):
            if file_path.is_file() and file_path.suffix in Format.to_list():
                total_files += 1
                size = file_path.stat().st_size
                total_size += size
                
                fmt = file_path.suffix
                formats_count[fmt] = formats_count.get(fmt, 0) + 1
        
        directory_stats = DirectoryStats(
            path=path,
            total_audio_files=total_files,
            total_size_bytes=total_size,
            total_size_mb=total_size / (1024 * 1024),
            formats=formats_count,
            artists_count=len([p for p in path.iterdir() if p.is_dir()]) if path == path else 0
        )
        
        return directory_stats

    def export_to_json(self, directories: DirectoriesList, file_path: Path) -> None:
        """
        Export directories to JSON file.

        Args:
            directories (DirectoriesList): Directories to export.
            file_path (Path): Path to the JSON file.
        
        Returns:
            None
        """
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(directories.model_dump_json(indent=2))
