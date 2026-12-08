from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health() -> dict:
    # (P2) include per-source circuit breaker state
    return {"status": "ok"}
