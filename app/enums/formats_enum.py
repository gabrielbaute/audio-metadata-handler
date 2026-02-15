from typing import List
from enum import StrEnum


class Format(StrEnum):
    MP3 = ".mp3"
    WAV = ".wav"
    FLAC = ".flac"
    OGG = ".ogg"
    OPUS = ".opus"
    AAC = ".aac"
    AIFF = ".aiff"
    M4A = ".m4a"
    M4B = ".m4b"

    @staticmethod
    def to_list() -> List[str]:
        return [format.value for format in Format]

    def __str__(self):
        return self.value

    def __repr__(self):
        return self.value