"""公開前に検証結果と入力候補の対応、出典、日時を確認する。"""
from datetime import datetime, timedelta, timezone
from urllib.parse import urlsplit

from .models import Candidate, DECISIONS, identity


def validate_result(result: object, items: list[dict]) -> list[Candidate]:
    if not isinstance(result, dict) or not isinstance(result.get('summary'), str) or not result['summary'].strip():
        raise ValueError('empty summary')
    candidates = result.get('candidates')
    if not isinstance(candidates, list):
        raise ValueError('missing candidates')
    if not all(isinstance(item, dict) and isinstance(item.get('id'), str) for item in candidates):
        raise ValueError('invalid candidate ID')
    expected = {identity(item) for item in items}
    actual = [candidate.get('id') for candidate in candidates]
    if len(actual) != len(set(actual)) or set(actual) != expected:
        raise ValueError('candidate IDs do not match input')
    for candidate in candidates:
        if candidate.get('decision') not in DECISIONS or candidate.get('verification_status') not in ('complete', 'failed'):
            raise ValueError('invalid decision/status')
        for key in ('change', 'reason', 'environment', 'next_action'):
            if not isinstance(candidate.get(key), str) or not candidate[key].strip():
                raise ValueError(f'missing {key}')
        for key in ('claims', 'negative', 'unknowns', 'sources'):
            if not isinstance(candidate.get(key), list):
                raise ValueError(f'missing {key}')
        for key in ('claims', 'negative', 'unknowns'):
            if not all(isinstance(x, str) for x in candidate[key]):
                raise ValueError(f'invalid {key}')
        if candidate['verification_status'] == 'complete' and not candidate['sources']:
            raise ValueError('complete candidate without evidence')
        for source in candidate['sources']:
            if not isinstance(source, dict) or not all(
                isinstance(source.get(key), str) for key in ('url', 'checked_at')
            ):
                raise ValueError('invalid source')
            u = urlsplit(source['url'])
            if u.scheme != 'https' or not u.hostname or u.username or u.password:
                raise ValueError('invalid source URL')
            checked = datetime.fromisoformat(source['checked_at'].replace('Z', '+00:00'))
            if checked.tzinfo is None or checked > datetime.now(timezone.utc) + timedelta(minutes=5):
                raise ValueError('invalid source timestamp')
            if not isinstance(source.get('finding'), str) or not source['finding'].strip():
                raise ValueError('missing source finding')
    return candidates
