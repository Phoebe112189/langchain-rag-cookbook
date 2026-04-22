from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Dict, List, Optional, Tuple

_EN_MONTHS = {
    "january": 1,
    "february": 2,
    "march": 3,
    "april": 4,
    "may": 5,
    "june": 6,
    "july": 7,
    "august": 8,
    "september": 9,
    "october": 10,
    "november": 11,
    "december": 12,
}


@dataclass
class DateCandidate:
    dt: datetime
    source: str
    raw: str


def _safe_dt(year: int, month: int, day: int) -> Optional[datetime]:
    try:
        return datetime(year, month, day, tzinfo=timezone.utc)
    except ValueError:
        return None


def _parse_structured_date(text: str) -> Optional[DateCandidate]:
    raw = text or ""

    # e.g. 22 January 2026 / 22 Jan 2026
    m = re.search(
        r"(?<!\d)(\d{1,2})\s+([A-Za-z]{3,9})\s*,?\s*(20\d{2})(?!\d)",
        raw,
        flags=re.IGNORECASE,
    )
    if m:
        day = int(m.group(1))
        mon_txt = m.group(2).lower()
        year = int(m.group(3))
        mon = _EN_MONTHS.get(mon_txt)
        if mon is None:
            for k, v in _EN_MONTHS.items():
                if k.startswith(mon_txt):
                    mon = v
                    break
        if mon is not None:
            dt = _safe_dt(year, mon, day)
            if dt is not None:
                return DateCandidate(dt=dt, source="header", raw=m.group(0))

    # e.g. 2026-03-27 / 2026年3月27日 / 2026/03/27
    m = re.search(
        r"(?<!\d)(20\d{2})\s*[-/.年]\s*(\d{1,2})\s*[-/.月]\s*(\d{1,2})(?:\s*日)?(?!\d)",
        raw,
    )
    if m:
        dt = _safe_dt(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        if dt is not None:
            return DateCandidate(dt=dt, source="header", raw=m.group(0))

    # e.g. 20260327
    m = re.search(r"(?<!\d)(20\d{2})(\d{2})(\d{2})(?!\d)", raw)
    if m:
        dt = _safe_dt(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        if dt is not None:
            return DateCandidate(dt=dt, source="header", raw=m.group(0))

    return None


def _extract_filename_dates(text: str) -> List[DateCandidate]:
    raw = text or ""
    out: List[DateCandidate] = []

    for m in re.finditer(r"(?<!\d)(20\d{2})(\d{2})(\d{2})(?!\d)", raw):
        dt = _safe_dt(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        if dt is not None:
            out.append(DateCandidate(dt=dt, source="filename", raw=m.group(0)))

    for m in re.finditer(r"(?<!\d)(\d{2})(\d{2})(\d{2})(?!\d)", raw):
        year = 2000 + int(m.group(1))
        dt = _safe_dt(year, int(m.group(2)), int(m.group(3)))
        if dt is not None:
            out.append(DateCandidate(dt=dt, source="filename", raw=m.group(0)))

    # Keep unique by ISO date, preserving order.
    seen = set()
    uniq: List[DateCandidate] = []
    for c in out:
        key = c.dt.date().isoformat()
        if key in seen:
            continue
        seen.add(key)
        uniq.append(c)
    return uniq


def _nearest_filename_candidate(
    structured: Optional[DateCandidate], filename_candidates: List[DateCandidate]
) -> Optional[DateCandidate]:
    if not filename_candidates:
        return None
    if structured is None:
        return filename_candidates[0]
    return min(filename_candidates, key=lambda c: abs((c.dt.date() - structured.dt.date()).days))


def resolve_date_metadata(structured_text: str, filename_text: str) -> Dict[str, object]:
    """
    Dual-channel date resolver with consistency gates.

    Returns fields:
    - publish_date_iso
    - observation_time
    - date_parse_source: header|filename|fallback
    - date_conflict: bool
    - date_conflict_reason: enum string when conflict=true
    """
    structured = _parse_structured_date(structured_text)
    filename_candidates = _extract_filename_dates(filename_text)
    filename_pick = _nearest_filename_candidate(structured, filename_candidates)

    conflict = False
    reason = ""

    if structured and filename_pick:
        diff_days = abs((structured.dt.date() - filename_pick.dt.date()).days)
        if structured.dt.year != filename_pick.dt.year:
            conflict = True
            reason = "YEAR_MISMATCH_FROM_FILENAME"
        elif diff_days > 31:
            conflict = True
            reason = "DATE_DISTANCE_EXCEEDS_31D"
        # <=31 accepted (<=7 exact consistency, 8-31 tolerant)

    chosen: Optional[DateCandidate]
    parse_source = "fallback"
    if structured is not None:
        chosen = structured
        parse_source = "header"
    elif filename_pick is not None:
        chosen = filename_pick
        parse_source = "filename"
    else:
        chosen = None

    result: Dict[str, object] = {
        "date_parse_source": parse_source,
        "date_conflict": bool(conflict),
        "date_conflict_reason": reason,
    }

    if chosen is not None:
        result["publish_date_iso"] = chosen.dt.date().isoformat()
        result["observation_time"] = int(chosen.dt.timestamp())

    return result
