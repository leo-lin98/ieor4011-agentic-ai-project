"""Answers cached by a hash of everything that shapes them, so a rerun only calls for new or changed events."""
import hashlib
import json
import sqlite3
import threading
from pathlib import Path

from match_review.config import PROMPT_VERSION
from match_review.schema import ReviewResponse
from proposer.prompt import Message


def key(client_name: str, messages: list[Message], look: int) -> str:
    """Hash of the client (model, effort, token limit), prompt version, schema, look number and messages."""
    schema = json.dumps(ReviewResponse.model_json_schema(), sort_keys=True)
    payload = json.dumps([client_name, PROMPT_VERSION, schema, look, messages], sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(payload.encode()).hexdigest()


class ResponseCache:
    """SQLite store of validated answers. A None path keeps nothing (tests, --no-cache)."""

    def __init__(self, path: Path | None):
        self._lock = threading.Lock()
        self._db = None
        if path is not None:
            path.parent.mkdir(parents=True, exist_ok=True)
            self._db = sqlite3.connect(path, check_same_thread=False, timeout=60)
            self._db.execute('CREATE TABLE IF NOT EXISTS responses (key TEXT PRIMARY KEY, response TEXT NOT NULL)')
            self._db.commit()

    def get(self, cache_key: str) -> ReviewResponse | None:
        if self._db is None:
            return None
        with self._lock:
            row = self._db.execute('SELECT response FROM responses WHERE key = ?', (cache_key,)).fetchone()
        return ReviewResponse.model_validate_json(row[0]) if row else None

    def put(self, cache_key: str, response: ReviewResponse) -> None:
        if self._db is None:
            return
        with self._lock:
            self._db.execute('INSERT OR REPLACE INTO responses VALUES (?, ?)', (cache_key, response.model_dump_json()))
            self._db.commit()
