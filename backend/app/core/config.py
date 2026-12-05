from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "MedVision AI API"
    api_v1_prefix: str = "/api/v1"
    app_env: str = "development"
    data_dir: Path = Path("./local-data")
    max_upload_size_mb: int = 20
    cors_origins: list[str] = ["http://localhost:3000"]
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
