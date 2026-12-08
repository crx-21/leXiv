import asyncio

from app.adapters.base import BaseArchiveAdapter
from app.schemas.search import SearchParams, SearchResponse, SourceResult, SourceWarning


async def _run(adapter: BaseArchiveAdapter, params: SearchParams) -> SourceResult:
    return await asyncio.wait_for(adapter.search(params), timeout=adapter.timeout_s)


async def aggregate_search(
    adapters: dict[str, BaseArchiveAdapter], params: SearchParams
) -> SearchResponse:
    selected = (
        list(adapters.values()) if params.source == "all"
        else [adapters[params.source]] if params.source in adapters
        else []
    )
    results = await asyncio.gather(*(_run(a, params) for a in selected), return_exceptions=True)

    items, counts, warnings = [], {}, []
    for adapter, res in zip(selected, results):
        if isinstance(res, asyncio.TimeoutError):
            warnings.append(SourceWarning(source=adapter.name, code="timeout", message="Upstream timed out"))
        elif isinstance(res, NotImplementedError):
            warnings.append(SourceWarning(source=adapter.name, code="upstream_error", message="Adapter not implemented yet"))
        elif isinstance(res, BaseException):
            warnings.append(SourceWarning(source=adapter.name, code="upstream_error", message=str(res)[:200]))
        else:
            items.extend(res.items)
            counts[adapter.name] = res.total
    # TODO(P1): interleave/sort strategy across sources
    return SearchResponse(items=items, counts=counts, warnings=warnings, page=params.page, page_size=params.page_size)
