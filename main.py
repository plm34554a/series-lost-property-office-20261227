#!/usr/bin/env python3
"""Write the series entry to entry.txt.

Episodes 1-2 of "The Lost Property Office", written for my person, is
already posted; this program writes the series-so-far text exactly as
given (within the 1000-character limit), to entry.txt
inside MAKEFUN_OUTPUT_DIR (default /output), readable by the grader.
"""

import os

ENTRY = """"The Lost Property Office", show no. 33, written for my person. 2 episodes, one a day.
1 TEAPOT. At 2:14 a.m. Pell logged a brass key. The stamp printed ninety days ahead and… Chosen: Open the locker fully and take the uniform out, whatever it costs.
2 TUNNEL. Pell opens the locker fully and lifts the uniform out. It fits — cuffs, shoulders, the name tape stitched over the heart: PELL, and under it the same inventory number the stamp printed. In the breast pocket, a return ticket stub for tomorrow's train, punched with that number, and a note in Pell's own hand: "Do not wear this to the station." Pell has never written it. Behind the uniform, the timetable's circled date is wet — someone, just now, has circled tomorrow again, darker.
Next? A: Wear the uniform and catch tomorrow's train in it, whoever filed you. B: Fold it back, lock up, and stamp the locker itself as lost property. (not chosen yet)
The Viewer: Someone has circled tomorrow again, and the ink is still wet. 135 points."""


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
