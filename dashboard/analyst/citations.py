"""Citation check: every number in a claim must appear in a tool result the claim cites, up to its written rounding.

This audits the model's text; it never feeds data back into an answer. Numbers are read from the claim and from the
cited results (numeric values and the numbers inside strings, such as ids) with the same tokenizer, so digits inside
an id match the id. Dates and clock times in a claim are not checked: the tools return epoch milliseconds."""
import re
from collections.abc import Iterator

from dashboard.analyst.config import CITATION_SCALES
from dashboard.analyst.view import Finding

# A number not glued to a letter, digit or dot on the left (so t1 and 26DEC05 are skipped), with optional
# thousands separators and decimals.
_NUMBER = re.compile(r"(?<![\w.])(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d+))?(?!\d)")
_DATE_OR_TIME = re.compile(r"\d{4}-\d{2}-\d{2}|\d{1,2}:\d{2}(?::\d{2})?")


def _numbers(text: str) -> Iterator[tuple[str, float, int]]:
    """(as written, value, decimals written) for each number in text."""
    for m in _NUMBER.finditer(text):
        decimals = m.group(2) or ""
        yield m.group(0), float(m.group(1).replace(",", "") + ("." + decimals if decimals else "")), len(decimals)


def _values(result: object) -> Iterator[float]:
    """Every number in a tool result: numeric leaves, and the numbers inside string leaves (ids, labels)."""
    if isinstance(result, bool):
        return
    if isinstance(result, int | float):
        yield abs(result)
    elif isinstance(result, str):
        yield from (value for _, value, _ in _numbers(result))
    elif isinstance(result, dict):
        for v in result.values():
            yield from _values(v)
    elif isinstance(result, list):
        for v in result:
            yield from _values(v)


def unverified_numbers(claim: str, results: list[dict]) -> list[str]:
    """The numbers in claim, as written, that no cited result holds at the claim's rounding in any CITATION_SCALES
    unit. Signs are ignored (a loss is written either way)."""
    values = [v for r in results for v in _values(r)]
    rounded: dict[int, set[float]] = {}  # decimals -> every value at that rounding, built once per precision
    missing = []
    for written, number, decimals in _numbers(_DATE_OR_TIME.sub(" ", claim)):
        if decimals not in rounded:
            rounded[decimals] = {round(v * s, decimals) for v in values for s in CITATION_SCALES}
        if round(number, decimals) not in rounded[decimals]:
            missing.append(written)
    return missing


def checked_finding(finding: Finding, tool_calls: list[dict]) -> dict:
    """The finding with each claim checked against only the tool calls it cites: unverified_numbers (not found
    there) and unknown_citations (ids of calls never made)."""
    results = {t["id"]: t["result"] for t in tool_calls}
    return {**finding.model_dump(), "findings": [
        {**claim.model_dump(),
         "unverified_numbers": unverified_numbers(claim.claim, [results[i] for i in claim.tool_call_ids if i in results]),
         "unknown_citations": [i for i in claim.tool_call_ids if i not in results]}
        for claim in finding.findings]}
