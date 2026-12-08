import httpx

from app.adapters.base import BaseArchiveAdapter
from app.schemas.search import SearchParams, SourceResult

ARXIV_API = "https://export.arxiv.org/api/query"


class ArxivAdapter(BaseArchiveAdapter):
    name = "arxiv"
    timeout_s = 8.0

    def __init__(self, client: httpx.AsyncClient):
        self.client = client

    async def search(self, params: SearchParams) -> SourceResult:
        # TODO(P1): build query (query_builder), GET ARXIV_API, parse Atom (parser)
        # TODO(P2): acquire global 3.1s rate-limit slot + Redis cache/singleflight
        raise NotImplementedError
