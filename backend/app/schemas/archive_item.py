from typing import Annotated, Any, Literal

from pydantic import BaseModel, BeforeValidator, Field


def to_list(v: Any) -> list[str]:
    """Coerce scalar | list | None into list[str] (Internet Archive polymorphism)."""
    if v is None or v == "":
        return []
    if isinstance(v, (list, tuple)):
        return [str(x).strip() for x in v if x not in (None, "")]
    return [str(v).strip()]


StrList = Annotated[list[str], BeforeValidator(to_list)]

MediaType = Literal["paper", "book", "text", "audio", "video", "image", "software", "other"]


class ArchiveItem(BaseModel):
    id: str = Field(examples=["arxiv:2401.12345"])
    source: str
    title: str
    creators: StrList = []
    published_date: str | None = None
    year: int | None = None
    media_type: MediaType = "other"
    summary: str | None = None
    subjects: StrList = []
    thumbnail_url: str | None = None
    embed_url: str | None = None
    download_url: str | None = None
    source_url: str
    license: str | None = None
