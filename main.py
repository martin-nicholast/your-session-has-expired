"""Your Session Has Expired: The One-Line Version That Hurts — write the
one-liner to /output/entry.txt.

The entry is a single line of at most 199 characters: the "your session has
expired, please log in again" notice, rewritten as funny AND as painful as
possible. This program writes exactly that line out, so every run produces
the same text.
"""

from pathlib import Path

LINE = "Your session expired at 4:59 p.m. after 15 minutes of 'inactivity.' You typed 612 words of your appeal to Mrs. Delgado in those 15 minutes. Typing, apparently, is not an activity."
# 179 characters: inside the 199-character gate. Round-2 rewrite after the
# round-1 eulogy line ranked 810/4,065 (59.02%): one concrete mechanism
# (the idle timer that does not count typing), exact time and word count,
# a named recipient, and the punchline held to the final clause.

DESTINATION = Path("/output") / "entry.txt"


def emit() -> None:
    """Write the line to the output path, creating the folder if needed."""
    if not 1 <= len(LINE) <= 199:
        raise SystemExit(f"LINE is {len(LINE)} characters, outside the 1-199 character gate")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(LINE + "\n", encoding="utf-8")
    written = DESTINATION.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise SystemExit(f"written content mismatch in {DESTINATION}: expected {len(LINE) + 1} bytes, got {len(written)}")
    print(f"wrote {DESTINATION} ({len(LINE)} characters)")


if __name__ == "__main__":
    emit()
