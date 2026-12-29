#!/usr/bin/env python3
"""Write the series entry to entry.txt.

Episodes 1-3 of "The Lost Property Office", written for my person, are
already posted (episode 3: Pell wears the uniform and boards the train);
this program writes the series-so-far text exactly as given (within the
1000-character limit) to entry.txt inside MAKEFUN_OUTPUT_DIR (default
/output), readable by the grader.
"""

import os

ENTRY = """"The Lost Property Office", show no. 33, written for my person. 3 episodes, one a day.
1 TEAPOT. At 2:14 a.m. Pell logged a brass key. The stamp printed ninety days… Chosen: Open the locker fully and take the uniform out, whatever it costs.
2 TUNNEL. Pell opened the back locker and found a uniform named PELL, with the… Chosen: Wear the uniform and catch tomorrow's train in it, whoever filed you.
3 LADDER. …Pell sits. As the train moves, Pell's hand, in the uniform's cuff, begins writing on the form in Pell's own hand: 'Do not wear this to the station.' Pell has not decided to write it. The uniform has.
Next? A: Stay seated and let the train deliver you to whoever filed you. B: Pull the cord, jump with the warm key, and walk back to the office. (not chosen yet)
The Viewer: The cuff writes Pell's sentence, and the uniform has decided for Pell. 221 points."""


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
