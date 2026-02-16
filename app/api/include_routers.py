from fastapi import FastAPI

from app.api.routes.explorer_route import router as explorer_router

def include_routers(app: FastAPI, prefix: str) -> None:
    """
    Include routers for API routes

    Args:
        app (FastAPI): FastAPI instance
    """
    app.include_router(explorer_router, prefix=prefix)