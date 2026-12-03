"""One structured-output call to OpenAI's Responses API, following proposer/llm.py (same errors, same handling)."""
import logging
from typing import Protocol

from openai import APIError, AsyncOpenAI
from openai.types.responses import EasyInputMessageParam
from openai.types.shared_params import Reasoning
from pydantic import ValidationError

from match_review.schema import ReviewResponse
from proposer.llm import InvalidResponseError, ProposerCallError, ReasoningEffortName, _is_transient
from proposer.prompt import Message

logger = logging.getLogger(__name__)


class ReviewClient(Protocol):
    """Anything that can answer one review call. `name` goes into the cache key."""

    name: str

    async def review(self, messages: list[Message]) -> ReviewResponse:
        ...


class OpenAIReviewClient:
    """Calls the Responses API with strict structured outputs. temperature is never sent."""

    def __init__(self, client: AsyncOpenAI, model: str, reasoning_effort: ReasoningEffortName, max_output_tokens: int):
        self._client = client
        self._model = model
        self._effort: ReasoningEffortName = reasoning_effort
        self._max_output_tokens = max_output_tokens
        self.name = f'{model}|{reasoning_effort}|{max_output_tokens}'

    async def review(self, messages: list[Message]) -> ReviewResponse:
        try:
            response = await self._client.responses.parse(
                model=self._model,
                input=[EasyInputMessageParam(role=m['role'], content=m['content']) for m in messages],
                text_format=ReviewResponse,
                reasoning=Reasoning(effort=self._effort),
                max_output_tokens=self._max_output_tokens,
            )
        except ValidationError as exc:
            raise InvalidResponseError(f'the response does not match the schema: {exc}') from exc
        except APIError as exc:
            if not _is_transient(exc):
                raise
            logger.warning('review API call failed', extra={'error_type': type(exc).__name__, 'model': self._model})
            raise ProposerCallError(f'API call failed: {type(exc).__name__}: {exc}') from exc
        if response.status == 'incomplete':
            reason = response.incomplete_details.reason if response.incomplete_details else None
            raise InvalidResponseError(f'the response is incomplete: {reason}')
        for item in response.output:
            if item.type == 'message':
                for part in item.content:
                    if part.type == 'refusal':
                        raise InvalidResponseError(f'the model refused: {part.refusal}')
        if response.output_parsed is None:
            raise InvalidResponseError('the model returned no parsed output')
        return response.output_parsed
