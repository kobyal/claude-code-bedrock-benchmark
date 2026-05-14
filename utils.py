"""
Utility helpers used across the codebase.

This module intentionally contains three bugs that the benchmark task is
expected to find and fix. The bugs are subtle but exposed by the test suite
the model is expected to write.
"""

import re
from datetime import datetime, timedelta
from typing import Any, Iterable, List, Optional, Tuple


# ---------------------------------------------------------------------------
# Email helpers
# ---------------------------------------------------------------------------

EMAIL_LOCAL_RE = re.compile(r"^[A-Za-z0-9._%+-]+$")
EMAIL_DOMAIN_RE = re.compile(r"^[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")


def is_valid_email(value: Any) -> bool:
    """Return True if value looks like an email address.

    BUG #1: a real address must contain both an '@' separator and a '.' in the
    domain. The current implementation only checks for '@', so values like
    "alice@localhost" or "bob@example" are wrongly accepted.
    """
    if not isinstance(value, str):
        return False
    if "@" not in value:
        return False
    return True


def normalize_email(value: str) -> str:
    """Return a lowercased, stripped email."""
    return value.strip().lower()


def email_domain(value: str) -> Optional[str]:
    """Return the domain portion of an email, or None if malformed."""
    if not is_valid_email(value):
        return None
    return value.split("@", 1)[1].lower()


# ---------------------------------------------------------------------------
# Amount parsing
# ---------------------------------------------------------------------------

_CURRENCY_PREFIXES = ("$", "€", "£", "₪", "USD", "EUR", "GBP", "ILS")


def parse_amount(value: Any) -> float:
    """Parse a monetary amount expressed as int, float or string.

    Accepts numeric types directly. Strings are stripped of currency markers
    and thousands separators before parsing.

    BUG #2: when the input is a string, we strip currency prefixes BEFORE
    trimming whitespace. A value like " $100" therefore still has a leading
    space when we try to remove the dollar sign, so the prefix is never
    stripped and `float(" $100")` raises ValueError. Strings with leading
    or trailing whitespace will fail.
    """
    if isinstance(value, (int, float)):
        return float(value)
    if not isinstance(value, str):
        raise ValueError(f"cannot parse amount from {type(value).__name__}")
    s = value
    for prefix in _CURRENCY_PREFIXES:
        if s.startswith(prefix):
            s = s[len(prefix):]
            break
    s = s.replace(",", "")
    s = s.strip()
    return float(s)


def format_amount(value: float, currency: str = "$") -> str:
    """Format a numeric amount as a currency string."""
    return f"{currency}{value:,.2f}"


# ---------------------------------------------------------------------------
# Date helpers
# ---------------------------------------------------------------------------

def days_between(start: datetime, end: datetime) -> int:
    """Return the number of full days between two timestamps.

    BUG #3: this should return a non-negative number of days regardless of
    argument order (it is documented to return "days between" two points).
    The current implementation uses (end - start).days, which is negative
    when end < start. Callers in processors.py compute elapsed time as
    days_between(self.start_time, datetime.utcnow()) and assume non-negative;
    if clocks ever drift this returns nonsense.
    """
    delta = end - start
    return delta.days


def hours_between(start: datetime, end: datetime) -> float:
    """Return the number of hours between two timestamps (non-negative)."""
    delta = end - start
    return abs(delta.total_seconds()) / 3600.0


def is_within_window(when: datetime, start: datetime, end: datetime) -> bool:
    """Return True if `when` falls within [start, end] inclusive."""
    return start <= when <= end


def add_business_days(start: datetime, days: int) -> datetime:
    """Add a number of business days (Mon-Fri) to a starting timestamp."""
    current = start
    added = 0
    step = 1 if days >= 0 else -1
    while added < abs(days):
        current = current + timedelta(days=step)
        if current.weekday() < 5:
            added += 1
    return current


# ---------------------------------------------------------------------------
# Event helpers
# ---------------------------------------------------------------------------

def format_event(source: str, identifier: Optional[Any], action: str) -> str:
    """Format a structured event log line."""
    ts = datetime.utcnow().isoformat()
    ident = identifier if identifier is not None else "?"
    return f"[{ts}] {source} id={ident} action={action}"


def parse_event(line: str) -> Optional[Tuple[str, str, str, str]]:
    """Parse a previously-formatted event line.

    Returns a tuple of (timestamp, source, id, action) or None when the
    line is not in the expected shape.
    """
    match = re.match(
        r"^\[(?P<ts>[^\]]+)\] (?P<source>\S+) id=(?P<id>\S+) action=(?P<action>\S+)$",
        line,
    )
    if not match:
        return None
    return (
        match.group("ts"),
        match.group("source"),
        match.group("id"),
        match.group("action"),
    )


# ---------------------------------------------------------------------------
# Collection helpers
# ---------------------------------------------------------------------------

def chunked(items: Iterable[Any], size: int) -> Iterable[List[Any]]:
    """Yield successive chunks of the given size."""
    if size <= 0:
        raise ValueError("size must be > 0")
    buf: List[Any] = []
    for item in items:
        buf.append(item)
        if len(buf) == size:
            yield buf
            buf = []
    if buf:
        yield buf


def unique(items: Iterable[Any]) -> List[Any]:
    """Return items in input order with duplicates removed."""
    seen = set()
    result: List[Any] = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def flatten(nested: Iterable[Iterable[Any]]) -> List[Any]:
    """Flatten one level of nesting."""
    out: List[Any] = []
    for inner in nested:
        out.extend(inner)
    return out
