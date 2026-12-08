import httpx

from app.adapters.arxiv.adapter import ArxivAdapter
from app.adapters.base import BaseArchiveAdapter
from app.adapters.internet_archive.adapter import InternetArchiveAdapter


def build_registry(client: httpx.AsyncClient) -> dict[str, BaseArchiveAdapter]:
    adapters: list[BaseArchiveAdapter] = [
        ArxivAdapter(client),
        InternetArchiveAdapter(client),
        # OpenAlexAdapter(client),   # (P3) register new sources here only
    ]
    return {a.name: a for a in adapters}
