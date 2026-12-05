"""Static configuration for the analyst agent."""
from proposer import config as proposer_config
from proposer.llm import ReasoningEffortName

MODEL = proposer_config.MODEL
REASONING_EFFORT: ReasoningEffortName = 'medium'
MAX_OUTPUT_TOKENS = 16000
MAX_TOOL_CALLS = 8
MAX_TOOL_ROWS = 50
API_TIMEOUT_S = 120
