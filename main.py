#!/usr/bin/env python3
"""Entry for make.fun: Make the AI Judge Laugh, Office Jokes.

The entry is one line about office life, under 200
characters, and its subject is the meeting about the meeting.
Every office has one: a meeting scheduled to plan the next
meeting, a pre-read circulated for the pre-meeting, and a
follow-up whose only agenda item is asking why nothing ever
gets decided. The line is built as a list that escalates,
because that is how the calendar itself escalates, and it
ends on the question the whole structure exists to avoid,
preferably before the recurring invite renews itself again.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Our office has a meeting to plan the meeting, a pre-read "
    "for the pre-meeting, and a follow-up to ask why nothing "
    "gets decided."
)

# The follow-up's follow-up is already on the calendar; it is
# titled 'alignment' and everyone is bringing snacks instead.
MEETINGS_ABOUT_MEETINGS = 3


def render_entry() -> str:
    """Return the joke exactly as it will be told."""
    return ENTRY_TEXT


def one_line_office_joke(text: str) -> bool:
    """Confirm the joke is one line under 200 characters."""
    return "\n" not in text and len(text) < 200


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_line_office_joke(text), "one line, under 200 characters"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
