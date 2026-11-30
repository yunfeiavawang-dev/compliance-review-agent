"""Configuration loading and model provider abstraction."""

import os
from dataclasses import dataclass, field
from dotenv import load_dotenv

load_dotenv()


def _get_secret(key: str, default: str = "") -> str:
    """Read from env vars first, then Streamlit secrets as fallback."""
    val = os.getenv(key)
    if val:
        return val
    try:
        import streamlit as st
        return st.secrets.get(key, default)
    except Exception:
        return default


@dataclass
class LLMConfig:
    provider: str = "ark"
    model: str = "doubao-seed-evolving"
    base_url: str = ""
    api_key: str = ""
    temperature: float = 0.3
    max_tokens: int = 4096


@dataclass
class EmbeddingConfig:
    provider: str = "local"
    model_name: str = "BAAI/bge-small-zh-v1.5"
    dimension: int = 512
    base_url: str = ""
    api_key: str = ""


@dataclass
class DatabaseConfig:
    path: str = "data/compliance.db"


@dataclass
class ChromaConfig:
    persist_dir: str = ".chroma"
    collection_name: str = "compliance_policies"


@dataclass
class AppConfig:
    llm: LLMConfig = field(default_factory=LLMConfig)
    embedding: EmbeddingConfig = field(default_factory=EmbeddingConfig)
    database: DatabaseConfig = field(default_factory=DatabaseConfig)
    chroma: ChromaConfig = field(default_factory=ChromaConfig)


def load_config() -> AppConfig:
    llm_provider = _get_secret("LLM_PROVIDER", "ark")

    if llm_provider == "ark":
        llm = LLMConfig(
            provider="ark",
            model=_get_secret("ARK_MODEL", "doubao-seed-evolving"),
            base_url=_get_secret("ARK_BASE_URL", "https://ark.cn-beijing.volces.com/api/v3"),
            api_key=_get_secret("ARK_API_KEY"),
            temperature=0.3,
        )
    else:
        llm = LLMConfig(
            provider="openai",
            model=_get_secret("OPENAI_MODEL", "gpt-4o-mini"),
            base_url="https://api.openai.com/v1",
            api_key=_get_secret("OPENAI_API_KEY"),
            temperature=0.3,
        )

    embedding_provider = _get_secret("EMBEDDING_PROVIDER", "local")
    if embedding_provider == "ark":
        embedding = EmbeddingConfig(
            provider="ark",
            model_name=_get_secret("ARK_EMBEDDING_ENDPOINT_ID"),
            dimension=2560,
            base_url=_get_secret("ARK_BASE_URL", "https://ark.cn-beijing.volces.com/api/v3"),
            api_key=_get_secret("ARK_API_KEY"),
        )
    elif embedding_provider == "local":
        embedding = EmbeddingConfig(
            provider="local",
            model_name="BAAI/bge-small-zh-v1.5",
            dimension=512,
        )
    else:
        embedding = EmbeddingConfig(
            provider="openai",
            model_name=_get_secret("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small"),
            dimension=1536,
            api_key=_get_secret("OPENAI_API_KEY"),
        )

    return AppConfig(llm=llm, embedding=embedding)
