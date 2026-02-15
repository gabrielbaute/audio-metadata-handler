from pathlib import Path

__version__ = "0.0.0"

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

    @staticmethod
    def ensure_dirs():
        """
        Crea los directorios necesarios si no existen.
        """
        AppSettings.APP_DIR.mkdir(parents=True, exist_ok=True)
        AppSettings.TEMP_DIR.mkdir(parents=True, exist_ok=True)
        AppSettings.LOGS_DIR.mkdir(parents=True, exist_ok=True)
