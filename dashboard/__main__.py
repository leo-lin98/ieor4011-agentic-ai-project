"""Serve the dashboard on 127.0.0.1 (see package docstring)."""
import argparse
import json
import shutil
import threading
import webbrowser
from collections.abc import Callable
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import openai
from arb.lane import LANES, MODELS
from proposer.llm import InvalidResponseError

from . import nonsports as NS
from .analyst import config as analyst_config
from .analyst.agent import OpenAIAnalystModel, investigate
from .analyst.keys import openai_client
from .analyst.trace import langfuse_client
from .data import Store, load_templates, records
from judge import human as JUDGE_HUMAN
from .pipeline import PipelineRuns

HERE = Path(__file__).parent
MARKET_COLS = ["market_uid", "platform", "category", "sport", "league", "bet_type", "event_title", "market", "yes",
               "line", "close_ms", "game_start_ms", "in_window", "market_url"]
PAIR_COLS = ["pair_id", "source", "league", "map_key", "direction", "status", "event_time_ms", "pair_close_ms",
             "polyus_market_uid", "polyus_title", "polyus_yes", "kalshi_market_uid", "kalshi_title", "kalshi_yes",
             "match_key", "template_pair_id"]


def make_handler(store: Store, runs: PipelineRuns, analyst: Callable[[str, dict], dict] | None = None):
    """analyst: None serves every route but /api/analyst (tests that only need the data routes)."""
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):  # quiet
            pass

        def _json(self, obj, status=200):
            body = json.dumps(obj, default=str).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _local_request(self):
            port = self.server.server_port
            host = self.headers.get("Host")
            return host in (f"127.0.0.1:{port}", f"localhost:{port}") and self.headers.get("Origin") in (
                None, f"http://{host}"
            )

        def do_GET(self):
            u = urlparse(self.path)
            qs = {k: v[0] for k, v in parse_qs(u.query).items()}
            if u.path == "/":
                body = (HERE / "index.html").read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return
            if u.path == "/api/summary":
                m = store.markets
                return self._json({
                    "as_of": store.as_of, "loaded_ms": store.loaded_ms,
                    "markets": {p: int((m.platform == p).sum()) for p in ("KALSHI", "POLYUS")},
                    "in_window": {p: int(((m.platform == p) & m.in_window).sum()) for p in ("KALSHI", "POLYUS")},
                    "pairs": int(len(store.pairs)),
                    "pair_sources": sorted(store.pairs.source.unique().tolist()) if len(store.pairs) else [],
                })
            if u.path == "/api/markets":
                m = store.filter_markets(platform=qs.get("platform") or None, category=qs.get("category") or None,
                                         sport=qs.get("sport") or None, league=qs.get("league") or None,
                                         bet=qs.get("bet") or None, q=qs.get("q") or None,
                                         window=qs.get("window") == "1")
                page, size = int(qs.get("page", 1)), min(int(qs.get("size", 100)), 1000)
                m = m.sort_values(["close_ms", "platform", "event_title"], na_position="last")
                rows = records(m.iloc[(page - 1) * size: page * size], MARKET_COLS)
                return self._json({"total": int(len(m)), "page": page, "size": size, "rows": rows,
                                   "by_platform": {p: int((m.platform == p).sum()) for p in ("KALSHI", "POLYUS")},
                                   "options": store.market_options(m)})
            if u.path == "/api/pairs":
                p = store.filter_pairs(source=qs.get("source") or None, league=qs.get("league") or None,
                                       direction=qs.get("direction") or None, status=qs.get("status") or None,
                                       map_key=qs.get("map_key") or None, q=qs.get("q") or None)
                page, size = int(qs.get("page", 1)), min(int(qs.get("size", 100)), 500)
                if len(p):
                    p = p.sort_values(["event_time_ms", "league", "match_key"], na_position="last")
                    opts = {c: [{"v": str(k), "n": int(n)} for k, n in p[c].value_counts().items()]
                            for c in ("source", "league", "direction", "status", "map_key")}
                    rows = records(p.iloc[(page - 1) * size: page * size], PAIR_COLS)
                else:
                    opts, rows = {}, []
                return self._json({"total": int(len(p)), "page": page, "size": size, "rows": rows, "options": opts})
            if u.path == "/api/templates":
                t = store.filter_templates(source=qs.get("source") or None, verdict=qs.get("verdict") or None,
                                           league=qs.get("league") or None, q=qs.get("q") or None,
                                           needs_person=qs.get("needs_person") == "1")
                cols = ["template_pair_id", "source", "league", "map_key", "shape", "n_pairs", "verdict", "status",
                        "opposite_side_ok", "confidence", "reviewed_by", "prompt_version", "date", "human_review_question",
                        "human", "llm_verdict", "needs_person"]
                if len(t):
                    t = t.sort_values(["source", "n_pairs"], ascending=[True, False])
                    opts = {c: [{"v": str(k), "n": int(n)} for k, n in t[c].value_counts().items()]
                            for c in ("source", "verdict", "league")}
                    rows = records(t, cols)
                else:
                    opts, rows = {}, []
                return self._json({"total": int(len(t)), "rows": rows, "options": opts})
            if u.path == "/api/template":
                d = store.template_detail(qs.get("id", ""), qs.get("source", ""))
                return self._json(d if d else {"error": "unknown template pair"}, 200 if d else 404)
            if u.path == "/api/judge/review":         # the human-review queue: every template that needs a person, in full
                t = store.filter_templates(needs_person=True)
                if len(t):
                    t = t.sort_values(["source", "n_pairs"], ascending=[True, False])
                cards = [store.template_detail(r.template_pair_id, r.source) for r in t.itertuples()] if len(t) else []
                cards = [c for c in cards if c]
                return self._json({"total": len(cards), "open": sum(1 for c in cards if not c.get("human")), "rows": cards})
            if u.path == "/api/pair":
                d = store.pair_detail(qs.get("id", ""))
                return self._json(d if d else {"error": "unknown pair"}, 200 if d else 404)
            lane = qs.get("lane") or "sports"
            if lane not in LANES:
                return self._json({"error": f"unknown lane {lane!r}"}, 400)
            model = qs.get("model") or MODELS[0]          # execution model (arb/execution.py): instant | measured | hold3s
            if model not in MODELS:
                return self._json({"error": f"unknown model {model!r}"}, 400)
            if u.path == "/api/live":
                return self._json(store.live(lane))
            if u.path == "/api/metrics":
                from .metrics import compare, compute
                return self._json({**compute(lane=lane, model=model), "compare": compare(lane=lane)})
            if u.path == "/api/paper":
                return self._json(store.paper(limit=min(int(qs.get("limit", 500)), 5000), lane=lane, model=model))
            # nonsports lane: the teammates' pipeline runs, their pairs + rules review, and the lane's T2 flags (read-only)
            if u.path == "/api/nonsports/runs":
                return self._json({"runs": NS.runs()})
            if u.path == "/api/nonsports/pairs":
                return self._json(NS.pairs(qs.get("run") or None))
            if u.path == "/api/nonsports/review":
                d = NS.review(qs.get("run", ""), qs.get("id", ""))
                return self._json(d if d else {"error": "unknown run or pair"}, 200 if d else 404)
            if u.path == "/api/nonsports/flags":
                return self._json(NS.flags())
            if u.path == "/api/nonsports/queue":       # the Review tab: held templates, one card each (nonsports/human.py)
                return self._json(NS.queue(qs.get("run") or None))
            if u.path == "/api/reload":
                store.reload()
                return self._json({"ok": True, "as_of": store.as_of})
            if u.path.startswith("/api/non-sports") and not self._local_request():
                return self._json({"error": "Use the local dashboard."}, 403)
            if u.path == "/api/non-sports":
                return self._json(runs.status())
            if u.path in ("/api/non-sports/reviews", "/api/non-sports/audit", "/api/non-sports/candidates"):
                path = runs.artifact(u.path.rsplit("/", 1)[1])
                if path is not None and path.is_file():
                    with path.open("rb") as stream:
                        self.send_response(200)
                        self.send_header("Content-Type", "application/octet-stream")
                        self.send_header("Content-Disposition", f'attachment; filename="{path.name}"')
                        self.send_header("Content-Length", str(path.stat().st_size))
                        self.end_headers()
                        shutil.copyfileobj(stream, self.wfile)
                    return
            self._json({"error": "not found"}, 404)

        def _ask_analyst(self):
            if analyst is None:
                return self._json({"error": "The analyst is not configured on this server."}, 503)
            try:
                size = int(self.headers.get("Content-Length", "0"))
                if not 0 < size <= 4096:
                    raise ValueError("Expected a request body of at most 4096 bytes.")
                body = json.loads(self.rfile.read(size))
                if not (isinstance(body, dict) and isinstance(body.get("question"), str) and body["question"]
                        and isinstance(body.get("view"), dict)):
                    raise ValueError('Expected {"question": a non-empty string, "view": an object}.')
            except (ValueError, UnicodeError) as error:
                return self._json({"error": str(error)}, 400)
            try:
                return self._json(analyst(body["question"], body["view"]))
            except (InvalidResponseError, openai.APIError) as error:
                return self._json({"error": str(error)}, 502)
            except SystemExit as error:  # openai_client() without a key
                return self._json({"error": str(error)}, 503)
            except Exception as error:  # the drawer always gets a JSON error (O10)
                return self._json({"error": f"{type(error).__name__}: {error}"}, 500)

        def do_POST(self):
            path = urlparse(self.path).path
            if path not in ("/api/non-sports", "/api/nonsports/human", "/api/judge/human", "/api/analyst"):
                return self._json({"error": "not found"}, 404)
            if not self._local_request():
                return self._json({"error": "Use the local dashboard."}, 403)
            if self.headers.get_content_type() != "application/json":
                return self._json({"error": "Expected application/json."}, 415)
            if path == "/api/analyst":
                return self._ask_analyst()
            if path == "/api/judge/human":            # a person's decision on a sports template pair (judge/human.py)
                try:
                    size = int(self.headers.get("Content-Length", "0"))
                    if not 0 < size <= 4096:
                        raise ValueError("Expected a request body of at most 4096 bytes.")
                    body = json.loads(self.rfile.read(size))
                    if not isinstance(body, dict):
                        raise ValueError("Expected a JSON object.")
                    t = store.templates if store is not None else None
                    hit = t[(t.template_pair_id == body.get("template_pair_id")) & (t.source == body.get("source"))] if t is not None and len(t) else None
                    if hit is None or not len(hit):
                        raise ValueError("unknown template pair")
                    row = JUDGE_HUMAN.record(body.get("source"), body.get("template_pair_id"), body.get("decision"),
                                             body.get("reviewer"), body.get("note"),
                                             map_key=str(hit.iloc[0].map_key), n_pairs=int(hit.iloc[0].n_pairs))
                    store.templates = load_templates()    # the Judge tab shows the decision at once
                except (ValueError, UnicodeError, OSError) as error:
                    return self._json({"error": str(error)}, 400)
                return self._json({"ok": True, "decision": row}, 201)
            if path == "/api/nonsports/human":        # a person's approve / reject on a pair (nonsports/human.py)
                try:
                    size = int(self.headers.get("Content-Length", "0"))
                    if not 0 < size <= 4096:
                        raise ValueError("Expected a request body of at most 4096 bytes.")
                    body = json.loads(self.rfile.read(size))
                    if not isinstance(body, dict):
                        raise ValueError("Expected a JSON object.")
                    row = NS.record_human(body.get("run"), body.get("pair_id"), body)
                except (ValueError, UnicodeError) as error:
                    return self._json({"error": str(error)}, 400)
                return self._json({"ok": True, "decision": row}, 201)
            try:
                size = int(self.headers.get("Content-Length", "0"))
                if not 0 < size <= 4096:
                    raise ValueError("Expected a request body of at most 4096 bytes.")
                runs.start(json.loads(self.rfile.read(size)))
            except (ValueError, UnicodeError) as error:
                return self._json({"error": str(error)}, 400)
            except RuntimeError as error:
                return self._json({"error": str(error)}, 409)
            except OSError:
                return self._json({"error": "Could not start the local pipeline."}, 500)
            return self._json(runs.status(), 202)

    return H


def _analyst(store: Store):
    """analyst(question, view) for the handler; the OpenAI client is built per call so startup needs no key.
    Langfuse is built once here: without its keys it warns at startup and the analyst runs untraced."""
    langfuse = langfuse_client()

    def analyst(question: str, view: dict) -> dict:
        client = openai_client().with_options(timeout=analyst_config.API_TIMEOUT_S)
        model = OpenAIAnalystModel(client, analyst_config.MODEL, analyst_config.REASONING_EFFORT,
                                   analyst_config.MAX_OUTPUT_TOKENS, langfuse)
        return investigate(question, view, model, store, analyst_config.MAX_TOOL_CALLS, langfuse)
    return analyst


def main():
    ap = argparse.ArgumentParser(prog="dashboard")
    ap.add_argument("--port", type=int, default=8787)
    ap.add_argument("--no-browser", action="store_true")
    a = ap.parse_args()
    print("loading catalogs and candidate pairs ...", flush=True)
    store = Store()
    m = store.markets
    print(f"  markets: Kalshi {int((m.platform == 'KALSHI').sum()):,}  Polymarket US {int((m.platform == 'POLYUS').sum()):,}"
          f"   candidate pairs: {len(store.pairs):,}")
    srv = ThreadingHTTPServer(("127.0.0.1", a.port), make_handler(store, PipelineRuns(), _analyst(store)))
    url = f"http://127.0.0.1:{srv.server_port}/"
    print(f"dashboard at {url}  (Ctrl+C to stop)", flush=True)
    if not a.no_browser:
        threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
