import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()


__version__ = "0.2.0"

class AppSettings:
    """
    Configuración de la aplicación.
    """
    # Datos de la app
    NAME: str = "MetadataHandler"
    VERSION: str = __version__

    # Directorios
    APP_DIR: Path = Path.home() / f".{NAME}"
    TEMP_DIR: Path = APP_DIR / "temp"
    LOGS_DIR: Path = APP_DIR / "logs"

    # API
    API_PORT: int = int(os.getenv("API_PORT", 8000))
    API_HOST: str = os.getenv("API_HOST", "0.0.0.0")
    API_RELOAD: bool = False
    API_DEBUG: bool = False
    API_WORKERS: int = 1
    API_LOG_LEVEL: str = "info"
    API_CORS_ORIGINS: list[str] = ["*"]

    # Directorio de música
    MUSIC_DIR = os.getenv("MUSIC_DIR", "C:/users/user/music")

    @staticmethod
    def ensure_dirs():
        """
        Crea los directorios necesarios si no existen.
        """
        AppSettings.APP_DIR.mkdir(parents=True, exist_ok=True)
        AppSettings.TEMP_DIR.mkdir(parents=True, exist_ok=True)
        AppSettings.LOGS_DIR.mkdir(parents=True, exist_ok=True)
