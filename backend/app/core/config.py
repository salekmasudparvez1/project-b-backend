from typing import Annotated, Any, Literal
from fastapi import Depends
from pydantic import PostgresDsn, SecretStr, computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict

from functools import lru_cache


class Settings(BaseSettings):
    ENVIRONMENT: Literal["development","staging", "production"] = "development"
    DEBUG: bool = False
    APP_NAME: str = "e-commerce-server"
    APP_V1_PREFIX: str = "/api/v1"
    CORS_ORIGINS: list[str] = []

    POSTGRESQL_URL : PostgresDsn
    JWT_ACCESS_TOKEN_SECRET : SecretStr
    JWT_REFRESH_TOKEN_SECRET : SecretStr
    JWT_ACCESS_TOKEN_ALGO :SecretStr
    ACCESS_TOKEN_EXPIRE_MINUTES : SecretStr
    REFRESH_TOKEN_EXPIRE_MINUTES : SecretStr
    REFRESH_COOKIE_NAME : SecretStr
    ACCESS_COOKIE_NAME : SecretStr

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

    def __init__(self, **values: Any) -> None:
        super().__init__(**values)

    @computed_field
    @property
    def is_production(self) -> bool:
        return self.ENVIRONMENT == "production"


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
settings_dependency = Annotated[Settings, Depends(get_settings)]