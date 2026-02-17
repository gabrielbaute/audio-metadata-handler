import uvicorn

from app.api import create_app
from app.settings import AppSettings, MHLogger

AppSettings.ensure_dirs()
MHLogger.setup_logging()

app = create_app()

def run_server():
    """
    Run the server
    """
    uvicorn.run(
        "app.main:app", 
        host=AppSettings.API_HOST, 
        port=AppSettings.API_PORT,
        log_level=AppSettings.API_LOG_LEVEL,
        reload=AppSettings.API_RELOAD,
        )


if __name__ == "__main__":
    run_server()