"""The Library of Unfinished Books -- a four-line game pitch.

Writes one plain-text pitch to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
The pitch is exactly four lines: Name, Hook, Core loop, Why replay.
It stays inside the contest limits: at most 120 words, at most 800 chars.
"""

import os
import sys

PITCH = (
    "Name: The Library of Unfinished Books\n"
    "Hook: You shelve books that rewrite their own endings, and readers keep returning them mid-sentence.\n"
    "Core loop: In your first 30 seconds, catch a falling book, read its last line, and shelve it under the right emotion.\n"
    "Why replay: Each run a different one of the library's 412 unfinished books falls, the shelves re-alphabetize by a new rule \u2014 by smell, by regret \u2014 and the book you shelved wrong yesterday rewrites your name into its ending.\n"
)

MAX_WORDS = 120
MAX_CHARS = 800


def check_pitch(text):
    """Zero-defect pre-check: the gate rejects anything outside these bounds."""
    lines = text.splitlines()
    if len(lines) != 4:
        return "expected exactly 4 lines, got %d" % len(lines)
    if not text.strip():
        return "entry is blank"
    if len(text) > MAX_CHARS:
        return "entry is %d chars, over the 800 limit" % len(text)
    if len(text.split()) > MAX_WORDS:
        return "entry is %d words, over the 120 limit" % len(text.split())
    labels = ["Name:", "Hook:", "Core loop:", "Why replay:"]
    for label, line in zip(labels, lines):
        if not line.startswith(label):
            return "line does not start with %r: %r" % (label, line)
    hook = lines[1][len("Hook:"):].strip()
    sentences = [s for s in hook.replace("?", ".").replace("!", ".").split(".")
                 if s.strip()]
    if len(sentences) != 1:
        return "hook must be one sentence, got %d" % len(sentences)
    return None


def main():
    problem = check_pitch(PITCH)
    if problem is not None:
        print("pitch failed pre-check: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(PITCH.encode("utf-8"))
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != PITCH.encode("utf-8"):
        print("round-trip check failed: entry.txt differs from pitch",
              file=sys.stderr)
        return 1
    print("wrote %s (%d chars, %d words, 4 lines)"
          % (path, len(PITCH), len(PITCH.split())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
