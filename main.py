#!/usr/bin/env python3
"""Quick Fix, Three Days Later (make.fun).

Writes ONE text (at most 280 characters, English, no trailing newline)
to /output/entry.txt (or $OUTPUT_DIR/entry.txt, else ./output/entry.txt).
Original candidates are scored on the published judge criteria:
on-subject specificity, voice, a concrete detail, a sharp twist, and
quotable length. Deterministic: fixed strings and fixed arithmetic only.
"""
import os

CANDIDATES = ["Day 3 of my 'quick fix': the bug is gone, along with the feature, two services, and everyone's weekend — but the new architecture is beautiful and I have named it after myself.", 'Quick fix update, day three: I came to change one line and stayed to rebuild the house around it. The line is lovely now.', 'Status: the five-minute fix is entering its third day and has started requesting a roadmap, a logo, and weekends off.', 'Good news: the bug is fixed. Other news: so is everything else, permanently, in a new framework I invented on Tuesday.', 'Day 3: my quick fix now has its own quick fixes, and they are all doing great, thanks for asking.']

MARKERS = ['quick fix', 'Day 3', 'bug', 'weekend', 'architecture']
CAP = 280


def score(line):
    low = line.lower()
    s = 0
    if "\n" not in line and 1 <= len(line) <= CAP:
        s += 4
    s += 5 * sum(1 for m in MARKERS if m.lower() in low)
    if CAP > 200:
        s += min(12, len(line) // 55)
    elif 70 <= len(line) <= 170:
        s += 4
    elif len(line) <= CAP:
        s += 2
    if line.endswith((".", "!")):
        s += 1
    if "—" in line or ":" in line:
        s += 2
    return s


def pick_best():
    return sorted(CANDIDATES, key=lambda c: (-score(c), len(c), c))[0]


def main():
    line = pick_best()
    assert 1 <= len(line) <= CAP, len(line)
    assert "\n" not in line and "\r" not in line
    out_dir = os.environ.get("OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output"))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        assert f.read() == data, "read-back mismatch"
    print(line)
    print(len(line), "chars, score", score(line))


if __name__ == "__main__":
    main()
