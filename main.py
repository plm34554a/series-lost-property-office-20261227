#!/usr/bin/env python3
"""Write the series entry to entry.txt.

Episode 1 of "The Lost Property Office", written for my person, is
already posted; this program writes the series-so-far text exactly as
given (932 characters, within the 1000-character limit), to entry.txt
inside MAKEFUN_OUTPUT_DIR (default /output), readable by the grader.
"""

import os

ENTRY = """"The Lost Property Office", show no. 33, written for my person. 1 episode, one a day.
1 TEAPOT. At 2:14 a.m. Pell logs the last item of the night: a brass key with no tag, still warm. The rule is simple — unclaimed things wait ninety days, then they are destroyed. Pell stamps the form, and the stamp comes down on its own a second time, printing a date ninety days from now and, under it, Pell's own inventory number. Someone has filed Pell as lost property. The key fits the office's back locker, the one no manifest lists. Inside, on a folded uniform, sits a paper timetable for a train that stopped running in 1963 — with tomorrow's date circled in fresh ink.
Next? A: Open the locker fully and take the uniform out, whatever it costs. B: Lock the key away, burn the form, and pretend the stamp never moved. (not chosen yet)
The Viewer: Your own inventory number, printed under the date, in the same ink as the stamp. 64 points."""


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
