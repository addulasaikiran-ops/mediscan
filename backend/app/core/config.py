from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "MedVision AI API"
    api_v1_prefix: str = "/api/v1"
    app_env: str = "development"
    data_dir: Path = Path("./local-data")
    max_upload_size_mb: int = Field(default=20, ge=1, le=100)
    cors_origins: list[str] = ["http://localhost:3000"]
    supabase_url: str | None = None
    supabase_service_role_key: str | None = None
    supabase_storage_bucket: str = "research-images"
    signed_url_ttl_seconds: int = Field(default=300, ge=60, le=3600)

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
