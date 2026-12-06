"""The analyst's Langfuse client."""
import os

from langfuse import Langfuse

from collector.auth import load_env


def langfuse_client() -> Langfuse:
    """Langfuse from LANGFUSE_PUBLIC_KEY / LANGFUSE_SECRET_KEY / LANGFUSE_BASE_URL, read from the environment and
    then ROOT/.env like judge.core.openai_client. Without keys the SDK logs a warning and traces nothing."""
    env = load_env()

    def get(name: str) -> str | None:
        return os.environ.get(name) or env.get(name)

    return Langfuse(public_key=get("LANGFUSE_PUBLIC_KEY"), secret_key=get("LANGFUSE_SECRET_KEY"),
                    base_url=get("LANGFUSE_BASE_URL") or get("LANGFUSE_HOST"))
