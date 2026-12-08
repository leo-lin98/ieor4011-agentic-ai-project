"""Run one retrieval experiment against a frozen evaluation version."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

from evaluation.retrieval.evaluate_event_sample import evaluate, load_cases, load_results, query_uid
from embeddings.search import configs

ROOT = Path(__file__).resolve().parents[2]
FROZEN = ROOT / 'evaluation/retrieval/frozen'


def checked_manifest(version='v4'):
    if version not in ('v3', 'v4'):
        raise ValueError(f'Unknown frozen evaluation version: {version}')
    manifest = json.loads((FROZEN / version / 'manifest.json').read_text(encoding='utf-8'))
    for name, expected in manifest['files_sha256'].items():
        path = ROOT / name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f'Frozen file missing or changed: {path}')
    if configs()[2] != manifest['mapping_sha256']:
        raise ValueError('Current category mappings differ from the frozen evaluation mappings')
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', required=True, help='Directory for experiment outputs (outside the frozen set)')
    parser.add_argument('--version', choices=('v3', 'v4'), default='v4')
    parser.add_argument('--model', default='google/embeddinggemma-300m')
    parser.add_argument('--revision', default='57c266a740f537b4dc058e1b0cda161fd15afa75')
    parser.add_argument('--representation', default='title', choices=('title', 'title_options'))
    parser.add_argument('--device', choices=('cpu', 'mps', 'cuda'))
    args = parser.parse_args()
    try:
        manifest = checked_manifest(args.version)
        rows = load_cases(ROOT / manifest['evaluation'])
        out = Path(args.output_dir).resolve()
        frozen_roots = [(ROOT / 'evaluation/retrieval/frozen').resolve(), (ROOT / 'data/embeddings/frozen').resolve()]
        if any(out == p or p in out.parents for p in frozen_roots):
            raise ValueError('Experiment output must be outside the frozen directories')
        out.mkdir(parents=True, exist_ok=True)
        results_file = out / 'retrieval.json'
        command = [sys.executable, '-m', 'embeddings.embed', '--profiles', str(ROOT / manifest['profile_snapshot']),
                   '--query-platform', 'POLYUS', '--scope', manifest['scope'], '--top-k', '10', '--top-only',
                   '--model', args.model, '--revision', args.revision, '--representation', args.representation,
                   '--output', str(results_file)]
        if args.device:
            command += ['--device', args.device]
        for row in rows:
            command += ['--query-id', query_uid(row)]
        subprocess.run(command, cwd=ROOT, check=True)
        results, pool, metadata = load_results(results_file, {query_uid(row) for row in rows})
        metrics = evaluate(rows, results, pool, allow_missing_queries=True)
        metrics['run'] = {key: metadata.get(key) for key in ('model', 'resolved_revision', 'representation', 'mapping_sha256', 'scope', 'top_k', 'input_snapshot')}
        (out / 'metrics.json').write_text(json.dumps(metrics, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
        print(f'Wrote {results_file} and {out / "metrics.json"}')
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
