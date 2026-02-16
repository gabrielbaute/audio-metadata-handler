from fastapi import FastAPI

from app.settings import AppSettings
from app.api.include_routers import include_routers


def create_app() -> FastAPI:
    """
    Create FastAPI instance

    Returns:
        FastAPI: FastAPI instance
    """
    app = FastAPI(
        title=f"{AppSettings.NAME} API",
        description="FastAPI Template",
        version=AppSettings.VERSION,
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json",
    )

    include_routers(app, prefix="/api")

    return app