"""検知・検証・通知で共有する候補の識別方法と判定区分。"""
from datetime import datetime, timedelta, timezone
from enum import IntEnum
import re
from typing import Literal, TypedDict, get_args

JST = timezone(timedelta(hours=9))
MAX_CONSECUTIVE_FAILURES = 3
URL_IN_TEXT = re.compile(r'https?://[A-Za-z0-9._~:/?#@!$&*+,;=%+-]+')
Decision = Literal['要検討', '要実測', '保留', '対象外']
DECISIONS = get_args(Decision)
DECISION_ICONS = dict(zip(DECISIONS, ('🔵', '🟢', '🟡', '🔴'), strict=True))


class JudgeExit(IntEnum):
    SUCCESS = 0
    ERROR = 1
    PARTIAL = 2
    LOCKED = 3


class Source(TypedDict):
    url: str
    checked_at: str
    finding: str


class Candidate(TypedDict):
    id: str
    decision: Decision
    verification_status: Literal['complete', 'failed']
    change: str
    reason: str
    environment: str
    next_action: str
    claims: list[str]
    negative: list[str]
    unknowns: list[str]
    sources: list[Source]


class Judgment(TypedDict):
    summary: str
    candidates: list[Candidate]


def identity(item: dict) -> str:
    return item['source'] + '|' + item['key']


def item_time(value):
    if not value:
        return None
    try:
        stamp = datetime.fromisoformat(value.replace('Z', '+00:00'))
    except (AttributeError, TypeError, ValueError):
        return None
    return stamp if stamp.tzinfo else stamp.replace(tzinfo=timezone.utc)


def newest_items(items):
    # 同じ検知回では全候補の検知日時が等しいため、発生日時で比較
    earliest = datetime.min.replace(tzinfo=timezone.utc)
    return sorted(items, key=lambda it: (item_time(it.get('fetched')) or earliest,
                                         item_time(it.get('event_time')) or earliest),
                  reverse=True)
