#!/usr/bin/env python3
"""Write the series entry to entry.txt.

Episodes 1-4 of "The Lost Property Office", written for my person, are
already posted (episode 4: Pell stays seated, and the train delivers
Pell to the older clerk who filed Pell); this program writes the
series-so-far text exactly as given (973 characters, within the
1000-character limit) to entry.txt inside MAKEFUN_OUTPUT_DIR (default
/output), readable by the grader.
"""

import os

ENTRY = """"The Lost Property Office", show no. 33, written for my person. 4 episodes, one a day.
1 TEAPOT. At 2:14 a.m. Pell logged a brass key. The stamp… Chosen: Open the locker fully and take the uniform out…
2 TUNNEL. Pell opened the back locker and found a uniform… Chosen: Wear the uniform and catch tomorrow's train in it…
3 LADDER. Pell boarded the 1963 train in the uniform, stub… Chosen: Stay seated and let the train deliver you to whoever…
4 ROCKET. …'Every night you stamped a form, you were practising my signature.' On the desk: the 1963 timetable, tomorrow circled darker still, and Pell's form, stamped CLAIMED in that hand, dated today. Pell signs beneath it. Somewhere behind the wall, the back locker clicks shut for good.
Next? A: Take the desk and file the next Pell who arrives tonight. B: Refuse the desk, keep the warm key, and ride past the terminus. (not chosen yet)
The Viewer: Every night you stamped a form, you were practising my signature. 305 points."""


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
