"""Write the entry text for One-Line Office Joke Laugh-Off.

The program writes one fixed line of plain text to /output/entry.txt
when that directory exists, and to entry.txt in the current directory
otherwise, so the same file can be checked locally.
"""

import os

# The entry text: 105 characters, one line, inside the 1 to 200 gate.
LINE = (
    'My manager calls micromanaging "calibration," so I calibrated '
    "my resume while he calibrated my font size."
)


def main() -> None:
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
