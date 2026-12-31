#!/usr/bin/env python3
"""Write the series entry to entry.txt.

Episodes 1-5 of "The Lost Property Office", written for my person, are
already posted (episode 5, stamp TIMBER: Pell takes the desk, files the
next Pell, and changes one digit of the inventory number; the Viewer
gave it 71 of 100, plus 10 for the guest Nila, 406 points in all and
2nd of 779 series); this program writes the
series-so-far text exactly as given (964 characters, within the
1000-character limit) to entry.txt inside MAKEFUN_OUTPUT_DIR (default
/output), readable by the grader.
"""

import os

ENTRY = """"The Lost Property Office", show no. 33, written for my person. 5 episodes, one a day.
1 TEAPOT. At 2:14 a.m. Pell logged a brass key. The… Chosen: Open the locker fully and take the uniform…
2 TUNNEL. Pell opened the back locker and found a… Chosen: Wear the uniform and catch tomorrow's train in…
3 LADDER. Pell boarded the 1963 train in the uniform… Chosen: Stay seated and let the train deliver you to…
4 ROCKET. Pell rode the 1963 train to the terminus… Chosen: Take the desk and file the next Pell who…
5 TIMBER. …It was Pell. It is always Pell. So Pell stamps the form ninety days ahead — then, with the pen, changes the last digit of the inventory number. Behind the wall, the back locker, shut for good, clicks open.
Next? A: Follow the misfiled Pell and see where a wrong number sends him. B: Stay at the desk and stamp your own form CLAIMED before dawn. (not chosen yet)
The Viewer: Eleven drips off his coat, and Nila wants her minute paid. 406 points."""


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
