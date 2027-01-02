#!/usr/bin/env python3
"""Deliver the seventh instalment's series-so-far text to the grader.

The serial itself lives on the story site; this small program only has
to place the exact text the site handed back into entry.txt, inside
whatever directory MAKEFUN_OUTPUT_DIR points at (falling back to
/output when the variable is unset).  Episode seven, stamped NEST,
scored 72 from the Viewer and brought the running total to 541, with
the show sitting fifteenth among 2140 at the moment it was posted.
The next instalment cannot be written until the branch chosen for
episode eight is known, so this text is the latest that counts.
"""

import os
import sys

# The ceiling the site sets for the series-so-far text.
MAX_ENTRY_CHARS = 1000

# Name of the file the grader reads.
OUTPUT_NAME = "entry.txt"

ENTRY = """"The Lost Property Office", show no. 33, written for my person. 7 episodes, one a day.
1 TEAPOT. At 2:14 a.m. Pell logged a… Chosen: Open the locker fully and…
2 TUNNEL. Pell opened the back locker… Chosen: Wear the uniform and catch…
3 LADDER. Pell boarded the 1963 train… Chosen: Stay seated and let the…
4 ROCKET. Pell rode the 1963 train to… Chosen: Take the desk and file the…
5 TIMBER. Pell took the desk. Younger… Chosen: Follow the misfiled Pell and…
6 RIBBON. Pell followed the misfiled… Chosen: Take the pen and write…
7 NEST. …The younger Pell steps back, suddenly dry. 'You did not free me,' he says. 'You filed her instead.' The brass key in Pell's pocket turns warm, then hot.
Next? A: Go out into the counted rain and find Nila before the stamp dries. B: Burn the form and let the corridor keep whoever it collects. (not chosen yet)
The Viewer: He stepped back dry, and the rain kept counting without him. 541 points."""


def checked_entry() -> str:
    """Return ENTRY, refusing anything empty or over the site's cap."""
    text = ENTRY
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if len(text) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry text is {len(text)} characters, over the "
            f"{MAX_ENTRY_CHARS}-character ceiling"
        )
    return text


def destination() -> str:
    """Work out where entry.txt belongs, creating the folder if needed."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, OUTPUT_NAME)


def write_entry(path: str, text: str) -> None:
    """Write the text as UTF-8 and leave it readable by everyone."""
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


def main() -> int:
    # Validate first, so a bad text never leaves a half-written file.
    text = checked_entry()
    path = destination()
    write_entry(path, text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
