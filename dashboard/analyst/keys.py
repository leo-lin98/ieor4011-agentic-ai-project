"""The analyst's secrets: ROOT/.env first, then the environment."""
import os

from openai import OpenAI

from collector.auth import load_env


def secret(name: str) -> str | None:
    """name from ROOT/.env, else from the environment, else None."""
    return load_env().get(name) or os.environ.get(name)


def openai_client() -> OpenAI:
    """OpenAI with OPENAI_API_KEY from secret(); SystemExit without one, like judge.core.openai_client."""
    key = secret("OPENAI_API_KEY")
    if not key:
        raise SystemExit("no OpenAI key: add OPENAI_API_KEY to .env")
    return OpenAI(api_key=key)
