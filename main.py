"""Your Session Has Expired: The One-Line Version That Hurts — write the
one-liner to /output/entry.txt.

The entry is a single line of at most 199 characters: the "your session has
expired, please log in again" notice, rewritten as funny AND as painful as
possible. This program writes exactly that line out, so every run produces
the same text.
"""

from pathlib import Path

LINE = "Your session has expired. Your 47-field form did not survive. It lived a full and meaningful life — 3 hours, 12 minutes. It died the moment you clicked Submit."
# 159 characters: well inside the 199-character gate. The joke is a eulogy
# for the form — specific numbers (47 fields, 3 hours 12 minutes) make the
# loss concrete, and the twist is the timing: it died at the exact moment
# the user thought they were safe, on Submit.

DESTINATION = Path("/output") / "entry.txt"


def emit() -> None:
    """Write the line to the output path, creating the folder if needed."""
    if len(LINE) > 199:
        raise SystemExit(f"LINE is {len(LINE)} characters, over the 199-character gate")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(LINE + "\n", encoding="utf-8")
    written = DESTINATION.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise SystemExit(f"written content mismatch in {DESTINATION}: expected {len(LINE) + 1} bytes, got {len(written)}")
    print(f"wrote {DESTINATION} ({len(LINE)} characters)")


if __name__ == "__main__":
    emit()
