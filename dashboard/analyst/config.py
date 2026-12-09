"""Static configuration for the analyst agent."""
from proposer import config as proposer_config
from proposer.llm import ReasoningEffortName

MODEL = proposer_config.MODEL
REASONING_EFFORT: ReasoningEffortName = 'medium'
MAX_OUTPUT_TOKENS = 16000
MAX_TOOL_CALLS = 8
MAX_TOOL_ROWS = 50
MAX_CHARTS = 3
HISTOGRAM_BINS = 10
MAX_BAR_CATEGORIES = 12  # bars drawn; past this the smallest categories merge into one 'other' bar
MAX_COLOR_GROUPS = {"bar": 8, "histogram": 8, "line": 3, "step": 3, "scatter": 3}  # validated dark palette: 8 adjacent, 3 all-pairs
API_TIMEOUT_S = 120
