"""Application settings, read from the environment.

No credential ever lives in source. Copy .env.example to .env for local work;
.env is gitignored. Production values come from the deployment environment.
"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "HealthcareAI v2"
    database_url: str = "sqlite:///./healthcaredb.sqlite3"
    content_dir: str = "content"
    secret_key: str = "dev-only-change-me"
    debug: bool = False

    # Deployment posture. "internal" means departmental/teaching use only.
    deployment_scope: str = "internal"


@lru_cache
def get_settings() -> Settings:
    return Settings()
