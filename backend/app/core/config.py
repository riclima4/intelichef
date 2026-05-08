"""
Application configuration loaded from environment variables.
"""

from typing import Union, List, Any
from pydantic import field_validator
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings sourced from .env file."""

    # Application
    app_env: str = "development"
    debug: bool = True
    secret_key: str = "change-me"
    allowed_origins: Any = "http://localhost,http://localhost:4200"

    @field_validator("allowed_origins", mode="before")
    @classmethod
    def assemble_cors_origins(cls, v: Union[str, List[str]]) -> List[str]:
        if isinstance(v, str):
            if v.strip() == "":
                return []
            if v.startswith("["):
                # Handle JSON array strings
                import json
                return json.loads(v)
            return [i.strip() for i in v.split(",")]
        return v

    # Database
    database_url: str = "postgresql+asyncpg://postgres:changeme@localhost:5432/intellichef"

    # Elasticsearch
    elasticsearch_url: str = "http://localhost:9200"

    # OpenAI
    openai_api_key: str = ""
    openai_model: str = "gpt-4"

    # Mistral
    mistral_api_key: str = ""
    mistral_model: str = "mistral-large-latest"

    # Qdrant
    qdrant_url: str = "http://localhost:6333"
    qdrant_collection_name: str = "recipes"
    embedding_model_name: str = "all-MiniLM-L6-v2"

    # Server
    host: str = "0.0.0.0"
    port: int = 8000

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
    }


settings = Settings()
