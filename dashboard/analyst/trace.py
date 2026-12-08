"""The analyst's Langfuse client."""
from langfuse import Langfuse

from .keys import secret


def langfuse_client() -> Langfuse:
    """Langfuse from LANGFUSE_PUBLIC_KEY / LANGFUSE_SECRET_KEY / LANGFUSE_BASE_URL, read from ROOT/.env first and
    then the environment (keys.secret). Without keys the SDK logs a warning and traces nothing."""
    return Langfuse(public_key=secret("LANGFUSE_PUBLIC_KEY"), secret_key=secret("LANGFUSE_SECRET_KEY"),
                    base_url=secret("LANGFUSE_BASE_URL") or secret("LANGFUSE_HOST"))
