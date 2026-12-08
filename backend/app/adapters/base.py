from abc import ABC, abstractmethod

from app.schemas.search import SearchParams, SourceResult


class BaseArchiveAdapter(ABC):
    name: str                 # registry key, e.g. "arxiv"
    timeout_s: float = 10.0   # per-source hard timeout used by the aggregator

    @abstractmethod
    async def search(self, params: SearchParams) -> SourceResult:
        """Translate params -> upstream query, fetch, normalize to ArchiveItem."""
