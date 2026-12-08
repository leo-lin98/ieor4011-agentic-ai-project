"""The analyst reads its secrets from .env first, then the environment."""
import pytest

from dashboard.analyst import keys


def test_dotenv_wins_over_environment(monkeypatch):
    monkeypatch.setattr(keys, "load_env", lambda: {"OPENAI_API_KEY": "from-dotenv"})
    monkeypatch.setenv("OPENAI_API_KEY", "from-environ")
    assert keys.secret("OPENAI_API_KEY") == "from-dotenv"
    assert keys.openai_client().api_key == "from-dotenv"


def test_environment_is_the_fallback(monkeypatch):
    monkeypatch.setattr(keys, "load_env", lambda: {})
    monkeypatch.setenv("OPENAI_API_KEY", "from-environ")
    assert keys.secret("OPENAI_API_KEY") == "from-environ"


def test_no_key_anywhere_is_a_system_exit(monkeypatch):
    monkeypatch.setattr(keys, "load_env", lambda: {})
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    with pytest.raises(SystemExit, match="OPENAI_API_KEY"):
        keys.openai_client()
