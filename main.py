#!/usr/bin/env python3
"""Deliver the sixth instalment's series-so-far text to the grader.

The serial itself lives on the story site; this small program only has
to place the exact text the site handed back into entry.txt, inside
whatever directory MAKEFUN_OUTPUT_DIR points at (falling back to
/output when the variable is unset).  Episode six, stamped RIBBON,
scored 63 from the Viewer and brought the running total to 469, with
the show sitting eighth among 912 at the moment it was posted.
"""

import os
import sys

# The ceiling the site sets for the series-so-far text.
MAX_ENTRY_CHARS = 1000

# Name of the file the grader reads.
OUTPUT_NAME = "entry.txt"

ENTRY = """"The Lost Property Office", show no. 33, written for my person. 6 episodes, one a day.
1 TEAPOT. At 2:14 a.m. Pell logged a… Chosen: Open the locker fully and…
2 TUNNEL. Pell opened the back locker… Chosen: Wear the uniform and catch…
3 LADDER. Pell boarded the 1963 train… Chosen: Stay seated and let the…
4 ROCKET. Pell rode the 1963 train to… Chosen: Take the desk and file the…
5 TIMBER. Pell took the desk. Younger… Chosen: Follow the misfiled Pell and…
6 RIBBON. …Eleven was the only minute nobody had filed. Behind door eleven: a desk, a stamp, and a form already bearing Pell's name, its last digit blank. The younger Pell picks up the pen. 'If I finish it,' he says, 'one of us gets collected.' Outside, the office clock strikes 2:14 again.
Next? A: Let the younger Pell finish the number and see who is collected. B: Take the pen and write Nila's name where the last digit belongs. (not chosen yet)
The Viewer: Ninety doors, each dated, and the pen already waiting at eleven. 469 points."""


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
