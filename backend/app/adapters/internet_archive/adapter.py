import httpx

from app.adapters.base import BaseArchiveAdapter
from app.schemas.search import SearchParams, SourceResult

IA_SEARCH = "https://archive.org/advancedsearch.php"
IA_FIELDS = ["identifier", "title", "creator", "year", "mediatype", "description", "subject"]


class InternetArchiveAdapter(BaseArchiveAdapter):
    name = "internet_archive"
    timeout_s = 10.0

    def __init__(self, client: httpx.AsyncClient):
        self.client = client

    async def search(self, params: SearchParams) -> SourceResult:
        # TODO(P1): build Lucene q + fl[] = IA_FIELDS, output=json, normalize docs
        # TODO(P2): Redis cache (2h TTL) + singleflight
        raise NotImplementedError
