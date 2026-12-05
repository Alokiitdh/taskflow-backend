from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import PostgresDsn
from typing import Literal


class Settings(BaseSettings):

    app_name: str = "TaskFlow"
    app_env: Literal[
        "development",
        "testing",
        "staging",
        "production"] = "development"

    db_url: PostgresDsn

    model_config = SettingsConfigDict(
        env_file= ".env",
        env_file_encoding="utf-8",
        extra= "ignore"
    )

settings = Settings()