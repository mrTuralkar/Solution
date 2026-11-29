
import os
from pathlib import Path

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parents[3]

load_dotenv(BASE_DIR / ".env")


def get_database_url() -> str:

    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise RuntimeError("DATABASE_URL is missing")

    return database_url


def get_default_provider() -> str:

    return os.getenv(
        "DEFAULT_LLM_PROVIDER",
        "gemini",
    ).strip().lower()


def get_api_key(provider: str) -> str:

    env_name = f"{provider.upper()}_API_KEY"

    api_key = os.getenv(env_name, "").strip()

    if not api_key:
        raise RuntimeError(
            f"{env_name} is not configured"
        )

    return api_key


def get_model_name(provider: str) -> str:

    env_name = f"{provider.upper()}_MODEL"

    model_name = os.getenv(env_name, "").strip()

    if not model_name:
        raise RuntimeError(
            f"{env_name} is not configured"
        )

    return model_name


def get_llm_timeout() -> int:

    timeout = int(
        os.getenv("LLM_TIMEOUT_SECONDS", "60")
    )

    if timeout <= 0:
        raise ValueError("LLM timeout must be positive")

    return timeout


def get_max_output_tokens() -> int:

    max_tokens = int(
        os.getenv("LLM_MAX_OUTPUT_TOKENS", "1024")
    )

    if max_tokens <= 0:
        raise ValueError("Token limit must be positive")

    return max_tokens
