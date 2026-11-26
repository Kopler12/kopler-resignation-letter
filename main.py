#!/usr/bin/env python3
"""The Funniest One-Line Resignation Letter.

The speaker is a retry loop. It does what retry loops do: it runs a job
that fails, retries it up to its limit, and keeps count. When the count
is exhausted, it composes its one-line resignation letter out of its own
real numbers -- attempts made, successes recorded -- and writes that
single line to /output/entry.txt.

The gate: entry.txt must be UTF-8 text of 1 to 140 characters, not only
whitespace. The letter is written byte-exact, with no trailing newline.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140  # competition gate: entry.txt must be 1-140 characters
MAX_RETRIES = 4096


def run_job() -> bool:
    """The job this loop was hired to retry. It never succeeds."""
    return False


def compose_resignation(attempts: int, successes: int) -> str:
    """Build the one line from the loop's own service record."""
    return (
        f"I quit. After {attempts:,} failed retries, I have finally "
        f"accepted the result: the only attempt that ever succeeded "
        f"here is this resignation."
    )


def main() -> None:
    attempts = 0
    successes = 0
    while attempts < MAX_RETRIES:
        attempts += 1
        if run_job():
            successes += 1
            break

    line = compose_resignation(attempts, successes).strip()
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} chars, got {len(line)}"
    )
    assert line.strip(), "entry must not be only whitespace"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file holds exactly the line, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)

    # The resignation is the loop's first-ever success: verify the file
    # on disk holds exactly that line, byte for byte, before reporting.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == line, "entry.txt does not match the composed line"
    successes += 1  # this resignation, attempt one: succeeded
    print(line)


if __name__ == "__main__":
    main()
