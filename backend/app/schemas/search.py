from typing import Literal

from pydantic import BaseModel, Field

from app.schemas.archive_item import ArchiveItem

SourceName = Literal["all", "arxiv", "internet_archive"]


class SearchParams(BaseModel):
    q: str
    source: SourceName = "all"
    page: int = 1
    page_size: int = 25
    year_from: int | None = None
    year_to: int | None = None
    media_types: list[str] = Field(default_factory=list)
    subjects: list[str] = Field(default_factory=list)


class SourceResult(BaseModel):
    source: str
    items: list[ArchiveItem] = Field(default_factory=list)
    total: int = 0
    next_cursor: str | None = None


class SourceWarning(BaseModel):
    source: str
    code: Literal["timeout", "rate_limited", "upstream_error", "circuit_open", "parse_error"]
    message: str


class SearchResponse(BaseModel):
    items: list[ArchiveItem]
    counts: dict[str, int]
    warnings: list[SourceWarning] = Field(default_factory=list)
    page: int
    page_size: int
