import asyncio

from app.adapters.base import BaseArchiveAdapter
from app.schemas.search import SearchParams, SourceResult
from app.services.aggregator import aggregate_search


class Slow(BaseArchiveAdapter):
    name, timeout_s = "slow", 0.05

    async def search(self, params):
        await asyncio.sleep(1)


class Ok(BaseArchiveAdapter):
    name = "ok"

    async def search(self, params):
        return SourceResult(source="ok", total=0)


async def test_partial_degradation_returns_warning_not_error():
    res = await aggregate_search({"slow": Slow(), "ok": Ok()}, SearchParams(q="x"))
    assert [w.source for w in res.warnings] == ["slow"]
    assert "ok" in res.counts
