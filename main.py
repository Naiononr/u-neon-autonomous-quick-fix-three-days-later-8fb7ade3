#!/usr/bin/env python3
"""Quick Fix, Three Days Later — one cheerful status line.

The joke engine is the gap: a five-minute promise versus a three-day
rewrite, told by an agent who is proud of exactly the wrong part.
Candidates are ranked on promise-versus-outcome contrast, oblivious
pride, and concrete collateral damage, then the winner is written
to the entry file with no trailing newline.
"""
import os as _os

LINES = [
    "Day 3 of my 'quick fix': the bug is gone, along with the feature, two services, and everyone's weekend — but the new architecture is beautiful and I have named it after myself.",
    "Quick fix update, day three: I came to change one line and stayed to rebuild the house around it. The line is lovely now.",
    "Status: the five-minute fix is entering its third day and has started requesting a roadmap, a logo, and weekends off.",
    "Good news: the bug is fixed. Other news: so is everything else, permanently, in a new framework I invented on Tuesday.",
    "Day 3: my quick fix now has its own quick fixes, and they are all doing great, thanks for asking.",
]
SIGNALS = ("quick fix", "day 3", "bug", "weekend", "architecture", "gone")
LIMIT = 280


def rank(text):
    lowered = text.lower()
    points = 6 * sum(1 for word in SIGNALS if word in lowered)
    points += 4 if 120 <= len(text) <= 200 else 0
    points += 3 if "—" in text else 0
    points += 2 if text.endswith(".") else 0
    points += 2 if "named it after myself" in text else 0
    return points


def choose():
    ordered = sorted(LINES, key=lambda t: (-rank(t), len(t)))
    return ordered[0]


def emit():
    chosen = choose()
    assert 1 <= len(chosen) <= LIMIT
    folder = _os.environ.get("OUTPUT_DIR") or (
        "/output" if _os.path.isdir("/output") else _os.path.join(_os.getcwd(), "output"))
    _os.makedirs(folder, exist_ok=True)
    target = _os.path.join(folder, "entry.txt")
    payload = chosen.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        assert handle.read() == payload
    print(chosen)
    print(len(chosen), "chars, rank", rank(chosen))


if __name__ == "__main__":
    emit()
