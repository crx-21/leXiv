from typing import Annotated

from fastapi import APIRouter, Query, Request

from app.schemas.search import SearchParams, SearchResponse, SourceName
from app.services.aggregator import aggregate_search

router = APIRouter()


@router.get("/search", response_model=SearchResponse)
async def search(
    request: Request,
    q: Annotated[str, Query(min_length=1, max_length=300)],
    source: SourceName = "all",
    page: Annotated[int, Query(ge=1)] = 1,
    page_size: Annotated[int, Query(ge=1, le=100)] = 25,
    year_from: int | None = None,
    year_to: int | None = None,
    media_types: Annotated[list[str] | None, Query()] = None,
    subjects: Annotated[list[str] | None, Query()] = None,
) -> SearchResponse:
    params = SearchParams(
        q=q, source=source, page=page, page_size=page_size,
        year_from=year_from, year_to=year_to,
        media_types=media_types or [], subjects=subjects or [],
    )
    return await aggregate_search(request.app.state.adapters, params)
