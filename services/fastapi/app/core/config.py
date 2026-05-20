from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, ValidationError, SecretStr, EmailStr, computed_field
from functools import lru_cache
from typing import List, Optional


class Settings(BaseSettings):

    # api settings
    API_PREFIX: str = Field(
        default="/api",
        description="Global api prefix"
    )

    # CORS settings
    CORS_ALLOW_ORIGINS: List[str] = Field(
        default_factory=list,
        description="Allowed CORS origins"
    )
    CORS_ALLOW_METHODS: List[str] = Field(
        default_factory=lambda: ["*"]
    )
    CORS_ALLOW_HEADERS: List[str] = Field(
        default_factory=lambda: ["*"]
    )
    CORS_ALLOW_CREDENTIALS: bool = True
