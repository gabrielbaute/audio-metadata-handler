from fastapi import FastAPI

from app.api.routes.explorer_route import router as explorer_router
from app.api.routes.health_routes import router as health_router
from app.api.routes.tag_routes import router as tag_router

def include_routers(app: FastAPI, prefix: str) -> None:
    """
    Include routers for API routes

    Args:
        app (FastAPI): FastAPI instance
    """
    app.include_router(explorer_router, prefix=prefix)
    app.include_router(tag_router, prefix=prefix)
    app.include_router(health_router, prefix=prefix)