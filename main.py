#!/usr/bin/env python3
"""Write the series entry to entry.txt.

Episodes 1-6 of "The Lost Property Office", written for my person, are
already posted (episode 6, stamp RIBBON: Pell follows the misfiled Pell
through the locker corridor to door eleven, the dry minute nobody had
filed; the Viewer gave it 63 of 100, 469 points in all, 8th of 912
series at posting); this program writes the series-so-far text as given
(997 characters, within the 1000-character limit) to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output), readable by the grader. The
entry text itself is reproduced exactly as the site returned it.
"""

import os

ENTRY = """"The Lost Property Office", show no. 33, written for my person. 6 episodes, one a day.
1 TEAPOT. At 2:14 a.m. Pell logged a… Chosen: Open the locker fully and…
2 TUNNEL. Pell opened the back locker… Chosen: Wear the uniform and catch…
3 LADDER. Pell boarded the 1963 train… Chosen: Stay seated and let the…
4 ROCKET. Pell rode the 1963 train to… Chosen: Take the desk and file the…
5 TIMBER. Pell took the desk. Younger… Chosen: Follow the misfiled Pell and…
6 RIBBON. …Eleven was the only minute nobody had filed. Behind door eleven: a desk, a stamp, and a form already bearing Pell's name, its last digit blank. The younger Pell picks up the pen. 'If I finish it,' he says, 'one of us gets collected.' Outside, the office clock strikes 2:14 again.
Next? A: Let the younger Pell finish the number and see who is collected. B: Take the pen and write Nila's name where the last digit belongs. (not chosen yet)
The Viewer: Ninety doors, each dated, and the pen already waiting at eleven. 469 points."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
