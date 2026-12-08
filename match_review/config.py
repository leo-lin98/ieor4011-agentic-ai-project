"""Static configuration for the combined review."""
from pathlib import Path

from collector.config import DATA, ROOT
from proposer import config as proposer_config
from proposer.llm import ReasoningEffortName

REVIEW_VERSION = 'match-review-1'
PROMPT_VERSION = 'match-review-prompt-6'

MODEL = proposer_config.MODEL
REASONING_EFFORT: ReasoningEffortName = 'high'
MAX_OUTPUT_TOKENS = 32000
API_MAX_RETRIES = proposer_config.API_MAX_RETRIES
API_TIMEOUT_S = 300
CONCURRENCY = 16
SEARCH_REASONING_EFFORT: ReasoningEffortName = 'medium'
SEARCH_MAX_OUTPUT_TOKENS = 16000
FACT_CHECK_REASONING_EFFORT: ReasoningEffortName = 'medium'
CANDIDATES_PER_QUERY = proposer_config.CANDIDATES_SENT
MAX_MARKETS_PER_CALL = 10          # larger events are split into parts (run.event_pairs)

POLICY_PATH = ROOT / 'policy' / 'match_review.yaml'
# Not data/non_sports_runs: nonsports.flag picks the latest run there automatically. A run here goes live
# only when someone passes it explicitly: python -m nonsports.flag --run <dir>.
RUNS_DIR = DATA / 'match_review_runs'
CACHE_PATH = DATA / 'match_review' / 'responses.sqlite3'
CASES_PATH = ROOT / 'evaluation' / 'match_review' / 'known_divergences.json'


def run_dir(root: Path, run_id: str) -> Path:
    """Return the folder of one run (named run-* like the existing pipeline's)."""
    return root / f'run-{run_id}'
