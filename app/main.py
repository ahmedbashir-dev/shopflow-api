from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from starlette.concurrency import run_in_threadpool

from app.api.routes.health import router as health_router
from app.core.config import Settings, get_settings
from app.db.session import Database


@asynccontextmanager
async def lifespan(application: FastAPI) -> AsyncIterator[None]:
    settings: Settings = application.state.settings
    database = Database(settings) if settings.database_url is not None else None
    application.state.database = database

    try:
        yield
    finally:
        try:
            if database is not None:
                await run_in_threadpool(database.dispose)
        finally:
            application.state.database = None


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings if settings is not None else get_settings()

    application = FastAPI(
        title=settings.app_name,
        description="Production-oriented e-commerce REST API.",
        version="0.1.0",
        debug=settings.debug,
        docs_url="/docs" if settings.docs_enabled else None,
        redoc_url="/redoc" if settings.docs_enabled else None,
        openapi_url="/openapi.json" if settings.docs_enabled else None,
        lifespan=lifespan,
    )

    application.state.settings = settings
    application.state.database = None
    application.include_router(health_router)

    return application


app = create_app()
