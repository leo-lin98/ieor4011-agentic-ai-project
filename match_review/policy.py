"""Load and validate policy/match_review.yaml."""
import re
from decimal import Decimal, InvalidOperation
from pathlib import Path

import yaml

from match_review.config import POLICY_PATH

SCOPES = ('ordinary', 'exceptional', 'informational')
DECISIONS = ('approved', 'approved_with_exceptional', 'unsure', 'rejected')
TIERS = ('Equivalent', 'Minor', 'Material', 'Blocking')
ELIGIBILITY = ('eligible', 'eligible_capped', 'hold', 'excluded')
TOPICS = ('source', 'timing', 'threshold', 'yes_side', 'postponement', 'cancellation', 'revisions', 'tie_or_boundary')


def load(path: Path = POLICY_PATH) -> dict:
    """Return the policy, raising ValueError when it is malformed."""
    policy = yaml.safe_load(Path(path).read_text())
    if not isinstance(policy, dict) or not policy.get('version'):
        raise ValueError('The match-review policy needs a version')
    if set(policy.get('scopes') or {}) != set(SCOPES) or policy['scopes']['ordinary'] != 'rejected':
        raise ValueError(f'scopes must map exactly {SCOPES}, and ordinary must be rejected')
    decisions = policy.get('decisions') or {}
    if set(decisions) != set(DECISIONS):
        raise ValueError(f'decisions must be exactly {DECISIONS}')
    for name, value in decisions.items():
        if value.get('tier') not in TIERS or value.get('eligibility') not in ELIGIBILITY:
            raise ValueError(f'decision {name} needs a tier in {TIERS} and an eligibility in {ELIGIBILITY}')
    if not set(policy.get('core_topics') or []) <= set(TOPICS):
        raise ValueError(f'core_topics must be drawn from {TOPICS}')
    try:
        policy['boundary_tolerance'] = Decimal(str(policy['boundary_tolerance']))
    except (KeyError, InvalidOperation) as exc:
        raise ValueError('boundary_tolerance must be a decimal') from exc
    caps = policy.get('caps') or {}
    for name in ('per_trade_usd', 'per_pair_usd', 'per_clause_usd'):
        if caps.get(name) is not None and (not isinstance(caps[name], (int, float)) or caps[name] < 0):
            raise ValueError(f'caps.{name} must be a nonnegative number or null')
    if not isinstance(policy.get('second_look'), bool):
        raise ValueError('second_look must be true or false')
    search = policy.get('search') or {}
    if not isinstance(search.get('enabled'), bool):
        raise ValueError('search.enabled must be true or false')
    try:
        search['rare_probability'] = Decimal(str(search['rare_probability']))
    except (KeyError, InvalidOperation) as exc:
        raise ValueError('search.rare_probability must be a decimal') from exc
    if not 0 <= search['rare_probability'] <= 1:
        raise ValueError('search.rare_probability must be between 0 and 1')
    try:
        search['max_probability'] = Decimal(str(search.get('max_probability', search['rare_probability'])))
    except InvalidOperation as exc:
        raise ValueError('search.max_probability must be a decimal') from exc
    if not search['rare_probability'] <= search['max_probability'] <= 1:
        raise ValueError('search.max_probability must be between rare_probability and 1')
    if search.get('cannot_estimate') not in ('approve_capped', 'hold'):
        raise ValueError('search.cannot_estimate must be approve_capped or hold')
    if not isinstance(search.get('max_age_days'), (int, float)) or search['max_age_days'] <= 0:
        raise ValueError('search.max_age_days must be a positive number')
    for section, conf in (('search', search), ('fact_check', policy.get('fact_check') or {})):
        budget = conf.get('max_calls_per_run')
        if budget is not None and (not isinstance(budget, int) or budget < 0):
            raise ValueError(f'{section}.max_calls_per_run must be a nonnegative integer or null')
    policy['search'] = search
    fact = policy.get('fact_check') or {'enabled': False, 'max_age_days': 90}
    if not isinstance(fact.get('enabled'), bool):
        raise ValueError('fact_check.enabled must be true or false')
    if not isinstance(fact.get('max_age_days'), (int, float)) or fact['max_age_days'] <= 0:
        raise ValueError('fact_check.max_age_days must be a positive number')
    trusted = fact.get('trusted_domains') or []
    if not all(isinstance(d, str) and d for d in trusted):
        raise ValueError('fact_check.trusted_domains must be a list of domain names')
    fact['trusted_domains'] = [d.lower() for d in trusted]
    policy['fact_check'] = fact
    for section in ('watch_list', 'accepted'):
        items = []
        for item in policy.get(section) or []:
            if not item.get('name') or not item.get('pattern'):
                raise ValueError(f'each {section} item needs a name and a pattern')
            items.append({'name': item['name'], 'pattern': re.compile(item['pattern'], re.I)})
        policy[section] = items
    return policy
