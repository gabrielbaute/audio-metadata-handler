import uuid
import logging
from pathlib import Path

from app.models import AudioFile, AudioFilesList
from app.enums import Format

class FileService:
    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)

    def parse_format(self, file_suffix: str) -> Format:
        """
        Parse format string to Format enum.

        Args:
            file_suffix (str): Format string.

        Returns:
            Format: Format enum.
        """
        if file_suffix == ".mp3":
            return Format.MP3
        elif file_suffix == ".wav":
            return Format.WAV
        elif file_suffix == ".ogg":
            return Format.OGG
        elif file_suffix == ".flac":
            return Format.FLAC
        elif file_suffix == ".ogg":
            return Format.OGG
        elif file_suffix == ".opus":
            return Format.OPUS
        elif file_suffix == ".aac":
            return Format.AAC
        elif file_suffix == ".aiff":
            return Format.AIFF
        elif file_suffix == ".m4a":
            return Format.M4A
        elif file_suffix == ".m4b":
            return Format.M4B
        else:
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
                id=str(uuid.uuid4()),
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
                audio_files=audio_files
            )
        except Exception as e:
            self.logger.error(f"Error getting audio files: {e}")
            raise ValueError(f"Error getting audio files: {e}") 
