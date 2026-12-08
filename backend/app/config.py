from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    redis_url: str = "redis://localhost:6379/0"
    contact_email: str = "unknown@example.com"
    arxiv_timeout_s: float = 8
    ia_timeout_s: float = 10
    arxiv_cache_ttl_s: int = 43200
    ia_cache_ttl_s: int = 7200
    arxiv_min_interval_s: float = 3.1
    cors_origins: str = "http://localhost:5173"


@lru_cache
def get_settings() -> Settings:
    return Settings()
