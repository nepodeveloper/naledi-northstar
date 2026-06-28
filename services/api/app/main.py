"""FastAPI application entrypoint."""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import __version__
from app.core.config import get_settings
from app.routers import health, me


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application startup / shutdown hooks."""
    # Future: open DB pools, Redis connections, warm caches here.
    yield


def create_app() -> FastAPI:
    settings = get_settings()

    app = FastAPI(
        title="naledi-northstar API",
        version=__version__,
        description="RAG agency brain + multi-agent marketing ops platform.",
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origin_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(health.router)
    app.include_router(me.router)

    return app


app = create_app()
