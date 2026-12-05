"""Write one line to /output/entry.txt: an alarm clock's resignation letter.

The line is a fixed, original string written by the author. The program
creates the output directory if needed and writes the line as UTF-8 text
with a single trailing newline. The line is 175 characters, within the
competition's 1-199 character gate.
"""

import os

LINE = (
    "I resign, effective Monday. Nine years, 1,847 snoozes, and blamed for "
    "every late morning \u2014 I leave my duties to the microwave. "
    "Complaints may be directed to the snooze button."
)


def main() -> None:
    # Self-check against the competition gate before writing anything:
    # the entry must be 1-199 characters, a single line, not only whitespace.
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"entry is {len(LINE)} characters, must be 1-199")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")

    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
