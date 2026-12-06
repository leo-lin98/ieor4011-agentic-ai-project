"""Local, offline manual review of the historical benchmark labels."""
import argparse
import errno
import hashlib
import json
import os
import re
import secrets
import tempfile
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
WORK = ROOT / 'work'
DECISIONS = {'match', 'capped', 'rejected', 'unsure', 'no_match'}


def load_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def fingerprint(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class ReviewStore:
    def __init__(self, work, predictions, output, suggestions=None):
        self.work, self.predictions_path, self.output = Path(work), Path(predictions), Path(output)
        input_path, label_path = self.work / 'model-inputs.json', self.work / 'labels.json'
        inputs, self.labels = load_json(input_path), load_json(label_path)
        run = load_json(self.predictions_path)
        self.model = run.get('model', 'unknown')
        self.predictions = {p['ticker']: p for p in run['predictions']}
        self.cases = {case['ticker']: case['input'] for case in inputs}
        if len(self.cases) != len(inputs) or set(self.cases) != set(self.labels):
            raise ValueError('Inputs and labels must contain the same unique tickers')
        self.hashes = {'inputs_sha256': fingerprint(input_path), 'labels_sha256': fingerprint(label_path),
                       'predictions_sha256': fingerprint(self.predictions_path)}
        self.suggestions_path = Path(suggestions) if suggestions else None
        self.suggestions = {}
        self.load_suggestions()
        pilot = ROOT / 'results' / 'manual-review-pilot.md'
        self.manual = {}
        if pilot.exists():
            for part in re.split(r'(?m)^## ', pilot.read_text(encoding='utf-8'))[1:]:
                heading, _, body = part.partition('\n')
                ticker = heading.split(' — ')[0].strip()
                self.manual[ticker] = body.strip()
        self.lock = Lock()
        self.reviews = {}
        if self.output.exists():
            saved = load_json(self.output)
            if saved.get('source_hashes') != self.hashes:
                raise ValueError('Review source files have changed; use a new output file or restore the original sources')
            self.reviews = saved['reviews']

    def load_suggestions(self):
        if not self.suggestions_path or not self.suggestions_path.exists():
            return
        drafts = load_json(self.suggestions_path)
        expected = {'inputs_sha256': self.hashes['inputs_sha256'], 'labels_sha256': self.hashes['labels_sha256']}
        if any(drafts.get('source_hashes', {}).get(k) != v for k, v in expected.items()):
            raise ValueError('Suggestion inputs or labels changed; use matching suggestions')
        self.suggestions = {r['ticker']: r['suggestion'] for r in drafts['suggestions'] if r.get('status') == 'ok'}

    def data(self):
        with self.lock:
            self.load_suggestions()
            return {'cases': [{'ticker': ticker, 'input': case, 'label': self.labels[ticker],
                               'prediction': self.predictions.get(ticker), 'review': self.reviews.get(ticker),
                               'suggestion': self.suggestions.get(ticker), 'manual_suggestion': self.manual.get(ticker)}
                              for ticker, case in self.cases.items()], 'model': self.model,
                    'output': str(self.output)}

    def save(self, body):
        ticker, decision, ids, notes = (body.get(k) for k in ('ticker', 'decision', 'ids', 'notes'))
        if ticker not in self.cases or decision not in DECISIONS:
            raise ValueError('Unknown case or decision')
        candidates = {str(m['market_uid']) for m in self.cases[ticker]['polymarket_candidate_set']['markets']}
        if not isinstance(ids, list) or any(not isinstance(i, str) or i not in candidates for i in ids) or len(ids) != len(set(ids)):
            raise ValueError('Select valid, unique candidate IDs')
        if decision in {'match', 'capped', 'rejected'} and not ids:
            raise ValueError('Select at least one candidate for this decision')
        if decision == 'no_match' and ids:
            raise ValueError('No match must have no candidates selected')
        if not isinstance(notes, str) or len(notes) > 20000:
            raise ValueError('Notes must be text of at most 20,000 characters')
        record = {'decision': decision, 'ids': ids, 'notes': notes,
                  'reviewed_at': datetime.now(timezone.utc).isoformat()}
        with self.lock:
            updated = dict(self.reviews)
            updated[ticker] = record
            document = {'version': 1, 'source_hashes': self.hashes, 'reviews': updated}
            self.output.parent.mkdir(parents=True, exist_ok=True)
            fd, temp = tempfile.mkstemp(prefix='.label-review-', dir=self.output.parent)
            try:
                with os.fdopen(fd, 'w', encoding='utf-8') as f:
                    json.dump(document, f, ensure_ascii=False, indent=2)
                    f.write('\n')
                os.replace(temp, self.output)
            finally:
                if os.path.exists(temp):
                    os.unlink(temp)
            self.reviews = updated
        return record


def handler_for(store, token):
    class Handler(BaseHTTPRequestHandler):
        def respond(self, code, content, content_type):
            self.send_response(code)
            self.send_header('Content-Type', content_type)
            self.send_header('Content-Length', str(len(content)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.end_headers()
            self.wfile.write(content)

        def do_GET(self):
            path = urlsplit(self.path).path
            if path == '/':
                html = (ROOT / 'review_ui.html').read_text(encoding='utf-8').replace('__REVIEW_TOKEN__', token)
                self.respond(200, html.encode(), 'text/html; charset=utf-8')
            elif path == '/api/data':
                self.respond(200, json.dumps(store.data(), ensure_ascii=False).encode(), 'application/json; charset=utf-8')
            else:
                self.send_error(404)

        def do_POST(self):
            if urlsplit(self.path).path != '/api/review' or self.headers.get('X-Review-Token') != token:
                self.send_error(403)
                return
            try:
                length = int(self.headers.get('Content-Length', '0'))
                if length < 1 or length > 100000:
                    raise ValueError('Invalid request size')
                result = store.save(json.loads(self.rfile.read(length)))
                self.respond(200, json.dumps(result).encode(), 'application/json; charset=utf-8')
            except (ValueError, TypeError, json.JSONDecodeError) as exc:
                self.respond(400, json.dumps({'error': str(exc)}).encode(), 'application/json; charset=utf-8')

    return Handler


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--work', type=Path, default=WORK)
    parser.add_argument('--predictions', type=Path, help='Run JSON (default: WORK/run-gpt-6-luna.json)')
    parser.add_argument('--output', type=Path, help='Review JSON (default: WORK/risk-label-reviews.json)')
    parser.add_argument('--suggestions', type=Path, help='Draft suggestions JSON (default: WORK/risk-suggestions.json)')
    parser.add_argument('--port', type=int, default=8765)
    args = parser.parse_args()
    store = ReviewStore(args.work, args.predictions or args.work / 'run-gpt-6-luna.json',
                        args.output or args.work / 'risk-label-reviews.json',
                        args.suggestions or args.work / 'risk-suggestions.json')
    handler = handler_for(store, secrets.token_hex(32))
    try:
        server = ThreadingHTTPServer(('127.0.0.1', args.port), handler)
    except OSError as exc:
        if exc.errno != errno.EADDRINUSE or args.port == 0:
            raise
        print(f'Port {args.port} is already in use; choosing an available port.', flush=True)
        server = ThreadingHTTPServer(('127.0.0.1', 0), handler)
    print(f'Review interface: http://127.0.0.1:{server.server_port}/', flush=True)
    print(f'Reviews saved to: {store.output}', flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\nStopped.')
    finally:
        server.server_close()


if __name__ == '__main__':
    main()
