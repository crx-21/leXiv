from fastapi import APIRouter

from app.api.v1 import health, search

api_router = APIRouter()
api_router.include_router(search.router, tags=["search"])
api_router.include_router(health.router, tags=["health"])
