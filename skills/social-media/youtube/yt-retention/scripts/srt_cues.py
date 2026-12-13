#!/usr/bin/env python3
"""srt_cues.py - small local SRT subtitle parser for yt-retention.

Local replacement for the `deadair.load` helper from the yt-edit sibling
skill, which is not installed here. Only standard library, no dependency.

    from srt_cues import load as load_cues
    cues = load_cues("transcript.srt")   # [(start_seconds, end_seconds, text), ...]

SRT format handled:
  - blocks separated by blank lines
  - optional numeric sequence line
  - time range line: HH:MM:SS,mmm --> HH:MM:SS,mmm
    (milliseconds may use a comma or a dot)
  - one or more text lines per cue, joined with a single space
  - files with a BOM or odd bytes are read with utf-8-sig and errors="replace"
"""

import re

_TIME_RE = re.compile(
    r"^\s*(\d+):(\d{2}):(\d{2})[,.](\d{1,3})\s*-->\s*"
    r"(\d+):(\d{2}):(\d{2})[,.](\d{1,3})\s*$"
)


def _to_seconds(hours, minutes, seconds, millis):
    return (
        int(hours) * 3600
        + int(minutes) * 60
        + int(seconds)
        + int(millis) / 1000.0
    )


def load(path):
    """Return a list of (start_seconds, end_seconds, text) tuples from an SRT file."""
    with open(path, encoding="utf-8-sig", errors="replace") as fh:
        raw = fh.read()
    cues = []
    for block in re.split(r"\r?\n\s*\r?\n", raw.strip()):
        lines = [ln.strip() for ln in block.strip().splitlines() if ln.strip()]
        if not lines:
            continue
        # First line may be the numeric sequence number; drop it if present.
        if lines[0].isdigit():
            lines = lines[1:]
        if not lines:
            continue
        m = _TIME_RE.match(lines[0])
        if not m:
            continue
        start = _to_seconds(m.group(1), m.group(2), m.group(3), m.group(4))
        end = _to_seconds(m.group(5), m.group(6), m.group(7), m.group(8))
        text = " ".join(lines[1:])
        if end < start:
            start, end = end, start
        cues.append((start, end, text))
    cues.sort(key=lambda q: q[0])
    return cues
