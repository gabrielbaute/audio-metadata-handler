import logging
from mutagen.mp3 import MP3
from mutagen.easyid3 import EasyID3

from app.models import FileTags, FileTagsList, AudioFile, AudioFilesList
from app.enums import Format, Bitrate

class TagService:
    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)
    
    def _get_tags(self, audio_file: AudioFile) -> dict:
        """
        Get tags from audio file.
        
        Args:
            audio_file (AudioFile): Audio file.
        
        Returns:
            dict: Tags.
        """
        try:
            if audio_file.file_format == Format.MP3:
                tags = MP3(audio_file.file_path, ID3=EasyID3)
            else:
                tags = EasyID3(audio_file.file_path)
            return tags
        except Exception as e:
            self.logger.error(f"Error getting tags: {e}")
            raise ValueError(f"Error getting tags: {e}")
    
    def parse_audio_tags(self, audio_file: AudioFile) -> FileTags:
        """
        Parse tags to FileTags.

        Args:
            tags (dict): Tags.
        
        Returns:
            FileTags: Parsed tags.
        """
        tags = self._get_tags(audio_file)
        try:
            file_tags = FileTags(
                id=audio_file.id,
                title=tags.get("title", None),
                artist=tags.get("artist", None),
                album_artist=tags.get("album_artist", None),
                album=tags.get("album", None),
                genres=tags.get("genre", None),
                year=tags.get("year", None),
                number_track=tags.get("tracknumber", None),
                duration=tags.get("duration", None),
                comment=tags.get("comment", None),
                bitrate=tags.get("bitrate", None),
                sample_rate=tags.get("samplerate", None),
                lyrics=tags.get("lyrics", None),
                composer=tags.get("composer", None),
                publisher=tags.get("publisher", None),
                copyright=tags.get("copyright", None),
                encoded_by=tags.get("encodedby", None),
                encoded_with=tags.get("encodedwith", None),
                part_of_a_set=tags.get("part_of_a_set", None),
                disc_number=tags.get("discnumber", None),
                compilation=tags.get("compilation", None),
                mood=tags.get("mood", None),
                language=tags.get("language", None)
            )
            return file_tags
        except Exception as e:
            self.logger.error(f"Error parsing tags: {e}")
            raise ValueError(f"Error parsing tags: {e}")
    
    def process_audio_files(self, audio_files: AudioFilesList) -> FileTagsList:
        """
        Process audio files.

        Args:
            audio_files (AudioFilesList): Audio files.
        
        Returns:
            FileTagsList: Processed audio files.
        """
        try:
            file_tags_list = []
            for audio_file in audio_files.audio_files:
                file_tags = self.parse_audio_tags(audio_file)
                file_tags_list.append(file_tags)
            return FileTagsList(
                count=len(file_tags_list),
                metadata=file_tags_list
            )
        except Exception as e:
            self.logger.error(f"Error processing audio files: {e}")
            raise ValueError(f"Error processing audio files: {e}")
    
    def set_genre(self, audio_file: AudioFile, genre: str) -> AudioFile:
        """
        Set genre to audio file using mutagen's File abstraction for broad support.
        """
        from mutagen import File as MutagenFile
        try:
            # MutagenFile detecta automáticamente el formato (FLAC, MP3, etc.)
            audio = MutagenFile(audio_file.file_path)
            if audio is None:
                raise ValueError(f"Could not open file: {audio_file.file_path}")
                
            # El mapeo de etiquetas varía ligeramente entre formatos
            if audio_file.file_format == Format.MP3:
                # Si usas ID3 estándar
                audio["genre"] = genre 
            else:
                # Para FLAC/Vorbis suelen ser listas
                audio["genre"] = [genre]
                
            audio.save()
            return audio_file
        except Exception as e:
            self.logger.error(f"Error setting genre: {e}")
            raise ValueError(f"Error setting genre: {e}")