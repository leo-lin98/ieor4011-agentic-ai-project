"""T5 acceptance: POST /api/analyst route + Analyst drawer (plan §3 "Endpoint"/"Applying the view", §4 step 5).

The sandbox forbids binding sockets (ledger O8), so the handler class from `make_handler` is driven
in-process: a fake request whose `makefile("rb")` is the raw HTTP request and whose `sendall` captures
the response (StreamRequestHandler's default wbufsize=0 writes through `_SocketWriter.sendall`).
"""
import io
import json
import re
from pathlib import Path

import pytest

PORT = 8765
LOCAL = f"127.0.0.1:{PORT}"
INDEX = Path(__file__).resolve().parents[1] / "dashboard" / "index.html"
SENTINEL_KEY = "sk-test-SENTINEL-not-a-real-key"
VIEW = {"lane": "sports", "tab": 4, "sel": None, "run": None}


class _Request:
    def __init__(self, raw: bytes):
        self._raw = raw
        self.sent = bytearray()

    def makefile(self, mode, *args):
        assert mode == "rb", mode
        return io.BytesIO(self._raw)

    def sendall(self, b):
        self.sent += bytes(b)


class _Server:
    server_port = PORT


class _Runs:
    def __init__(self):
        self.started = []

    def start(self, payload):
        self.started.append(payload)

    def status(self):
        return {"state": "running"}


class _Analyst:
    """Fake `analyst(question, view) -> dict`; `error` makes it raise instead."""

    def __init__(self, error):
        self.calls = []
        self.error = error

    def __call__(self, question, view):
        self.calls.append((question, view))
        if self.error is not None:
            raise self.error
        return {"plan": ["look at trades"], "tool_calls": [], "stop_reason": "answered",
                "finding": {"summary": "s", "findings": [], "open_questions": []}, "view_spec": VIEW}


def _raw(path, body: bytes, host, content_type):
    head = f"POST {path} HTTP/1.1\r\nHost: {host}\r\nContent-Type: {content_type}\r\nContent-Length: {len(body)}\r\n\r\n"
    return head.encode() + body


def _send(handler_cls, raw: bytes):
    req = _Request(raw)
    handler_cls(req, ("127.0.0.1", 1), _Server())
    head, _, body = bytes(req.sent).partition(b"\r\n\r\n")
    status = int(head.split(b"\r\n", 1)[0].split()[1])
    return status, json.loads(body), bytes(req.sent)


def _post_analyst(analyst, payload, host, content_type):
    from dashboard.__main__ import make_handler
    body = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
    return _send(make_handler(object(), _Runs(), analyst), _raw("/api/analyst", body, host, content_type))


def test_valid_local_post_returns_analyst_dict_as_is():
    analyst = _Analyst(None)
    status, body, _ = _post_analyst(analyst, {"question": "why did trade 3 lose?", "view": VIEW}, LOCAL,
                                    "application/json")
    assert status == 200
    assert body == analyst("x", {})  # exactly the analyst's dict
    assert analyst.calls[0] == ("why did trade 3 lose?", VIEW)


@pytest.mark.parametrize("payload, host, content_type, expected", [
    ({"question": "q", "view": VIEW}, "evil.example:80", "application/json", 403),
    ({"question": "q", "view": VIEW}, LOCAL, "text/plain", 415),
    (b"", LOCAL, "application/json", 400),
    (json.dumps({"question": "q" * 4100, "view": VIEW}).encode(), LOCAL, "application/json", 400),
    (b"{not json", LOCAL, "application/json", 400),
    (["q", VIEW], LOCAL, "application/json", 400),
    ({"view": VIEW}, LOCAL, "application/json", 400),
    ({"question": "", "view": VIEW}, LOCAL, "application/json", 400),
    ({"question": 7, "view": VIEW}, LOCAL, "application/json", 400),
    ({"question": "q"}, LOCAL, "application/json", 400),
    ({"question": "q", "view": ["sports", 4]}, LOCAL, "application/json", 400),
    ({"question": "q", "view": "sports"}, LOCAL, "application/json", 400),
], ids=["non-local", "content-type", "empty-body", "body-over-4096", "bad-json", "not-object",
        "no-question", "empty-question", "question-not-str", "no-view", "view-list", "view-str"])
def test_rejected_requests_never_reach_analyst(payload, host, content_type, expected):
    analyst = _Analyst(None)
    status, body, _ = _post_analyst(analyst, payload, host, content_type)
    assert status == expected
    assert isinstance(body.get("error"), str) and body["error"]
    assert analyst.calls == []


def _invalid_response():
    from proposer.llm import InvalidResponseError
    return InvalidResponseError("model returned no parsed output")


def _api_error():
    import httpx
    import openai
    return openai.APIConnectionError(request=httpx.Request("POST", "https://x"))


@pytest.mark.parametrize("make_error, expected", [
    (_invalid_response, 502),
    (_api_error, 502),
    (lambda: SystemExit("no OpenAI key: set OPENAI_API_KEY"), 503),
], ids=["invalid-response", "openai-api-error", "no-key"])
def test_analyst_failures_map_to_upstream_errors(make_error, expected, monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", SENTINEL_KEY)
    status, body, raw = _post_analyst(_Analyst(make_error()), {"question": "q", "view": VIEW}, LOCAL,
                                      "application/json")
    assert status == expected
    assert isinstance(body.get("error"), str) and body["error"]
    assert SENTINEL_KEY.encode() not in raw


def test_non_sports_post_still_starts_pipeline():
    from dashboard.__main__ import make_handler
    runs = _Runs()
    analyst = _Analyst(None)
    status, body, _ = _send(make_handler(object(), runs, analyst),
                            _raw("/api/non-sports", b'{"limit": 5}', LOCAL, "application/json"))
    assert status == 202 and body == {"state": "running"}
    assert runs.started == [{"limit": 5}]
    assert analyst.calls == []


def test_index_has_analyst_drawer_wired_to_endpoint():
    html = INDEX.read_text()
    assert re.search(r'id=["\']analyst["\']', html)
    assert "/api/analyst" in html
    assert "View set by analyst" in html
    assert "Back to my view" in html
    # model text in the analyst render code is escaped: some analyst-named function passes the summary through esc(
    blocks = re.findall(r"(?:function\s+\w*[Aa]nalyst\w*|const\s+\w*[Aa]nalyst\w*\s*=)(.*?)(?=\n(?:async\s+)?function |\nconst |\Z)",
                        html, re.S)
    assert any(re.search(r"esc\([^)]*summary", b) for b in blocks)


# ---------------------------------------------------------------- developer tests (T5 implementor)

def test_unexpected_analyst_error_returns_json_500():
    status, body, _ = _post_analyst(_Analyst(FileNotFoundError("no paper state")), {"question": "q", "view": VIEW},
                                    LOCAL, "application/json")
    assert status == 500
    assert body == {"error": "FileNotFoundError: no paper state"}


def test_analyst_closure_builds_the_model_per_call_from_config(monkeypatch):
    import dashboard.__main__ as M
    from dashboard.analyst import config

    def no_key():
        raise SystemExit("no OpenAI key")

    monkeypatch.setattr(M, "openai_client", no_key)
    langfuse = object()
    monkeypatch.setattr(M, "langfuse_client", lambda: langfuse)
    store = object()
    analyst = M._analyst(store)  # building it must not need a key
    with pytest.raises(SystemExit):
        analyst("q", VIEW)

    built, ran = [], []

    class FakeModel:
        def __init__(self, *args):
            built.append(args)

    def fake_investigate(*args):
        ran.append(args)
        return {"ok": True}

    client, options = object(), []

    class FakeClient:
        def with_options(self, **kwargs):
            options.append(kwargs)
            return client

    monkeypatch.setattr(M, "openai_client", FakeClient)
    monkeypatch.setattr(M, "OpenAIAnalystModel", FakeModel)
    monkeypatch.setattr(M, "investigate", fake_investigate)
    assert analyst("why?", VIEW) == {"ok": True}
    assert options == [{"timeout": config.API_TIMEOUT_S}]
    assert built == [(client, config.MODEL, config.REASONING_EFFORT, config.MAX_OUTPUT_TOKENS, langfuse)]
    question, view, model, got_store, budget, got_langfuse = ran[0]
    assert (question, view, type(model), got_store, budget) == ("why?", VIEW, FakeModel, store, config.MAX_TOOL_CALLS)
    assert got_langfuse is langfuse  # one client, built once, traces both the model turns and the loop


def test_render_analyst_shows_stop_reason():
    """Developer test (final fix F2): plan §3, the loop says which stop happened, so the panel shows it escaped."""
    block = re.search(r"function renderAnalyst\(.*?\n}", INDEX.read_text(), re.S).group(0)
    assert re.search(r"esc\([^)]*stop_reason", block)


def test_render_analyst_marks_unverified_claims():
    """A claim whose numbers are not in its cited results, or that cites a call never made, is badged, escaped."""
    block = re.search(r"function renderAnalyst\(.*?\n}", INDEX.read_text(), re.S).group(0)
    assert re.search(r"unverified_numbers\.map\(esc\)", block) and re.search(r"unknown_citations\.map\(esc\)", block)
