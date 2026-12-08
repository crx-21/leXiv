from contextlib import asynccontextmanager

import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import ORJSONResponse

from app.adapters.registry import build_registry
from app.api.router import api_router
from app.config import get_settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    s = get_settings()
    app.state.http = httpx.AsyncClient(
        timeout=httpx.Timeout(15.0),
        headers={"User-Agent": f"Codexiv/0.1 (mailto:{s.contact_email})"},
        limits=httpx.Limits(max_connections=50, max_keepalive_connections=20),
    )
    # (P2) app.state.redis = redis.asyncio.from_url(s.redis_url)
    app.state.adapters = build_registry(app.state.http)
    yield
    await app.state.http.aclose()


def create_app() -> FastAPI:
    s = get_settings()
    app = FastAPI(title="Codexiv", version="0.1.0", default_response_class=ORJSONResponse, lifespan=lifespan)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=s.cors_origins.split(","),
        allow_methods=["GET", "POST"],
        allow_headers=["*"],
    )
    app.include_router(api_router, prefix="/api/v1")
    return app


app = create_app()
