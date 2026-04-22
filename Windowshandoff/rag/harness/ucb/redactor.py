from __future__ import annotations

import re
from typing import List

SECRET_PATTERNS = [
    re.compile(r"(?i)\b(bearer)\s+[A-Za-z0-9_\-\.=+/]+\b"),
    re.compile(r"(?i)\b(api[_-]?key|token|secret|password)\b\s*[:=]\s*([^\s]+)"),
    re.compile(r"(?i)\bsk-[A-Za-z0-9]{12,}\b"),
]

PATH_PATTERNS = [
    re.compile(r"/Users/[^/\s]+/Library/Caches/[^\s]+"),
    re.compile(r"/private/var/folders/[^\s]+"),
    re.compile(r"/var/folders/[^\s]+"),
]

TRACEBACK_PREFIX = re.compile(r"^Traceback \(most recent call last\):\s*$", re.MULTILINE)


def redact_text(text: str) -> str:
    redacted = text or ""
    for pattern in SECRET_PATTERNS:
        redacted = pattern.sub("[REDACTED]", redacted)
    for pattern in PATH_PATTERNS:
        redacted = pattern.sub("[PATH]", redacted)
    # Avoid storing multiple identical traceback prefixes.
    redacted = TRACEBACK_PREFIX.sub("Traceback (most recent call last):", redacted)
    return redacted


def extract_error_lines(text: str, max_lines: int = 10) -> List[str]:
    lines = []
    for line in (text or "").splitlines():
        lower = line.lower()
        if "error" in lower or "exception" in lower or "traceback" in lower or "failed" in lower:
            lines.append(line.strip())
        if len(lines) >= max_lines:
            break
    return lines


def clip_text(text: str, head: int = 2048, tail: int = 2048) -> str:
    clean = redact_text(text)
    if len(clean) <= head + tail + 64:
        return clean
    return f"{clean[:head]}\n\n...[truncated]...\n\n{clean[-tail:]}"


def summarize_terminal_output(text: str, head: int = 1600, tail: int = 800) -> str:
    clean = redact_text(text)
    error_lines = extract_error_lines(clean)
    if len(clean) <= head + tail:
        excerpt = clean
    else:
        excerpt = f"{clean[:head]}\n\n...[truncated]...\n\n{clean[-tail:]}"
    if error_lines:
        excerpt = (
            excerpt
            + "\n\n[error_lines]\n"
            + "\n".join(error_lines[:10])
        )
    return excerpt.strip()
