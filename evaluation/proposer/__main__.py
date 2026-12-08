"""Compare two system prompts on a frozen event-pair fixture, or score saved outputs."""
import argparse
import hashlib
import json
import os
from collections.abc import Callable
from datetime import UTC, datetime, timedelta
from pathlib import Path
from uuid import uuid4

from langfuse import Evaluation, Langfuse
from openai import AsyncOpenAI

from collector.config import ROOT
from evaluation.proposer.fixtures import Fixture, score_case, score_saved
from proposer import config
from proposer.llm import OpenAIProposerClient
from proposer.prompt import SYSTEM_PROMPT
from proposer.propose import Accepted
from proposer.tracing import LiteSettings, ProposerTracing, decision, finish, open_lite_database, print_cost

DEFAULT_CASES = Path(__file__).with_name('cases.json')
PROMPTS = {
    'baseline': SYSTEM_PROMPT,
    'settlement-example': SYSTEM_PROMPT + (
        '\n\nSettlement-rule example: Two markets both ask whether a bill passes by June 30. '
        'One settles YES when the legislature approves the bill, while the other requires the bill '
        'to be signed into law. The bill can pass without being signed by the deadline, so return no match.'
    ),
}


def import_fixture(sdk: Langfuse, fixture: Fixture):
    name = f'proposer-{fixture.fixture_hash}'
    sdk.create_dataset(name=name, metadata={'fixture_sha256': fixture.fixture_hash, 'input_sha256': fixture.input_hash})
    item_ids = {}
    for case in fixture.cases:
        item_id = f'{fixture.fixture_hash}:{case.id}'
        sdk.create_dataset_item(
            dataset_name=name, id=item_id, input=case.inputs(), expected_output=case.expected_ids(),
        )
        item_ids[item_id] = case.id
    dataset = sdk.get_dataset(name)
    if {item.id for item in dataset.items} != item_ids.keys():
        raise RuntimeError('Lite did not return the expected fixture items')
    return dataset, item_ids


def preflight(sdk: Langfuse, database: Path) -> None:
    started = datetime.now(UTC) - timedelta(seconds=5)
    probe = sdk.run_experiment(
        name='proposer-preflight', data=[{'input': 'availability check'}], task=lambda **_: 'ok',
        experiment_id=uuid4().hex,
    )
    sdk.flush()
    runs = sdk.api.experiments.list(from_start_time=started, id=probe.experiment_id)
    if not any(run.id == probe.experiment_id for run in runs.data):
        raise RuntimeError('Langfuse Lite could not read back the preflight experiment')
    with open_lite_database(database) as db:
        if db.execute('SELECT 1 FROM observations WHERE experiment_id = ? LIMIT 1',
                      (probe.experiment_id,)).fetchone() is None:
            raise RuntimeError('LANGFUSE_LITE_DB must point to the database used by the Lite server')


def _evaluate(*, output, expected_output=None, **_) -> list[Evaluation]:
    scores = score_case(expected_output, output)
    return [Evaluation(name=name, value=value) for name, value in (scores or {}).items()]


def _run_prompt(
    settings: LiteSettings, sdk: Langfuse, dataset, item_ids: dict[str, str], fixture: Fixture,
    name: str, api_key: str, output_dir: Path, concurrency: int,
    openai_factory: Callable[..., AsyncOpenAI],
) -> None:
    run_id = uuid4().hex
    tracing = ProposerTracing(sdk, run_id, capture_content=True)
    system_prompt = PROMPTS[name]
    cases = {case.id: case for case in fixture.cases}
    saved_cases = {}
    failures = []
    metadata = {
        'fixture_sha256': fixture.fixture_hash, 'input_sha256': fixture.input_hash,
        'prompt_sha256': hashlib.sha256(system_prompt.encode()).hexdigest(),
        'prompt': name, 'model': config.MODEL, 'reasoning_effort': config.REASONING_EFFORT,
        'max_output_tokens': config.MAX_OUTPUT_TOKENS, 'api_max_retries': config.API_MAX_RETRIES,
        'api_timeout_seconds': config.API_TIMEOUT_S, 'validation_retries_allowed': 1,
        'concurrency': concurrency,
    }

    async def task(*, item, **_) -> dict:
        case_id = item_ids[item.id]
        case = cases[case_id]
        if failures:
            saved_cases[case_id] = {'outcome': 'skipped'}
            return saved_cases[case_id]
        try:
            async with openai_factory(
                api_key=api_key, max_retries=config.API_MAX_RETRIES, timeout=config.API_TIMEOUT_S,
            ) as openai:
                client = OpenAIProposerClient(
                    openai, config.MODEL, config.REASONING_EFFORT, config.MAX_OUTPUT_TOKENS, tracing=tracing,
                )
                outcome = await tracing.propose(
                    client, case.kalshi_event, case.polyus_event, system_prompt=system_prompt,
                )
        except Exception as exc:
            failures.append(exc)
            saved_cases[case_id] = {'outcome': 'error', 'kind': type(exc).__name__}
            return saved_cases[case_id]

        comparable = decision(outcome)
        if isinstance(outcome, Accepted):
            saved_cases[case_id] = {**comparable, 'matches': [m.model_dump(mode='json') for m in outcome.matches]}
        else:
            saved_cases[case_id] = {**comparable, 'reason': outcome.reason}
        return comparable

    result = dataset.run_experiment(
        name=f'proposer-{name}', run_name=f'proposer-{name}-{run_id}', experiment_id=run_id,
        task=task, max_concurrency=concurrency, metadata=metadata, evaluators=[_evaluate],
    )
    sdk.flush()
    completed = not failures and len(result.item_results) == len(cases) == len(saved_cases)
    costs = tracing.cost_report(settings.database, pairs_sent=len(tracing.pairs), completed=completed)
    saved = {
        **metadata, 'experiment_id': result.experiment_id, 'dataset': dataset.name,
        'item_ids': {case_id: item_id for item_id, case_id in item_ids.items()},
        'cases': saved_cases, 'cost': costs,
    }
    saved['quality'] = score_saved(fixture, saved)
    path = output_dir / f'{name}.json'
    path.write_text(json.dumps(saved, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    print(f'{name} experiment {result.experiment_id} saved to {path}')
    print_cost(costs)
    print(json.dumps(saved['quality'], sort_keys=True))
    if not completed:
        raise RuntimeError(f'{name} did not finish every case. See {path}') from (failures[0] if failures else None)


def run_comparison(
    fixture: Fixture, settings: LiteSettings, api_key: str, output_dir: Path, concurrency: int,
    *, openai_factory: Callable[..., AsyncOpenAI] = AsyncOpenAI,
) -> None:
    settings.check_health()
    sdk = settings.client()
    try:
        preflight(sdk, settings.database)
        dataset, item_ids = import_fixture(sdk, fixture)
        output_dir.mkdir(parents=True, exist_ok=False)
        for name in PROMPTS:
            _run_prompt(settings, sdk, dataset, item_ids, fixture, name, api_key, output_dir,
                        concurrency, openai_factory)
    finally:
        finish(sdk)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    run = commands.add_parser('run', help='Run the baseline and settlement example on the same cases')
    run.add_argument('--fixture', type=Path, default=DEFAULT_CASES)
    run.add_argument('--output-dir', type=Path)
    run.add_argument('--concurrency', type=int, default=2)
    score = commands.add_parser('score', help='Apply current review labels to saved outputs without model calls')
    score.add_argument('--fixture', type=Path, default=DEFAULT_CASES)
    score.add_argument('results', type=Path, nargs='+')
    args = parser.parse_args()
    try:
        fixture = Fixture.read(args.fixture)
        if args.command == 'score':
            for path in args.results:
                saved = json.loads(path.read_text(encoding='utf-8'))
                print(json.dumps({'results': str(path), **score_saved(fixture, saved)}, sort_keys=True))
            return
        if args.concurrency < 1:
            parser.error('--concurrency must be positive')
        settings = LiteSettings.from_environment()
        if not settings:
            parser.error('Set the loopback LANGFUSE_BASE_URL and the two Lite placeholder keys.')
        api_key = os.environ.get('OPENAI_API_KEY')
        if not api_key:
            parser.error('Export OPENAI_API_KEY before running the experiment.')
        path = args.output_dir or ROOT / '.langfuse' / 'proposer-experiments' / uuid4().hex
        run_comparison(fixture, settings, api_key, path, args.concurrency)
    except Exception as exc:
        parser.exit(1, f'proposer experiment failed: {exc}\n')


if __name__ == '__main__':
    main()
