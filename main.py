import logging
from pathlib import Path
from app.settings import AppSettings, MHLogger
from app.services import FileService, TagService

AppSettings.ensure_dirs()
MHLogger.setup_logging()

logger = logging.getLogger(f"[{__name__}]")

def main(file_path: str, genre: str):
    file_service = FileService()
    tag_service = TagService()

    audio_files = file_service.get_audio_files(Path(file_path))
    for audio_file in audio_files.audio_files:
        audio_file = tag_service.set_genre(audio_file, genre)
        logger.info(f"Set genre: {audio_file.file_name}")

if __name__ == "__main__":
    file_path = input("Indigue la ruta:")
    genre = input("Indique el género:")
    main(file_path, genre)