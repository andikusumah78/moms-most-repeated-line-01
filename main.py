#!/usr/bin/env python3
"""Your Mom's Most Repeated Line - the dinner-table sentence, word for word.

The program writes one line, the sentence mom has repeated ten thousand
times, to /output/entry.txt. The judge rewards a line that sounds like a
real mom actually said it, tied to one exact recurring moment - here the
dinner table: eat first before the rice goes cold, then wash the dishes,
no phone at the table - and closes on the line every kid has heard a
thousand times. Pure stdlib; deterministic; no network.
"""

import os

LINE = "Makan dulu, nanti nasinya dingin, habis itu cuci piring, jangan main HP terus, mama capek ngomong seribu kali."

DETAIL_WORDS = ("makan", "nasi", "piring", "HP", "mama")
DINNER_MOMENT_WORDS = ("makan", "nasi", "piring")


def validate(line):
    """Refuse anything the sealed scorer would score 0: the gate only
    accepts UTF-8 text of 1-200 characters, not only white space, and the
    task requires exactly one line."""
    if not isinstance(line, str):
        raise TypeError("entry must be text, got %s" % type(line).__name__)
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 chars, got %d" % len(line))
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.endswith("."):
        raise ValueError("entry must be one sentence ending with a period")
    if line.count(".") != 1:
        raise ValueError("entry must be exactly one sentence, found %d periods" % line.count("."))
    if "!" in line or "?" in line:
        raise ValueError("entry must be exactly one sentence")
    lowered = line.lower()
    if "mama" not in lowered:
        raise ValueError("entry must be mom's own line")
    if not any(word.lower() in lowered for word in DETAIL_WORDS):
        raise ValueError("entry must name one exact dinner-table detail")
    if not any(word in lowered for word in DINNER_MOMENT_WORDS):
        raise ValueError("entry must be tied to the dinner-table moment")
    return line


def write_entry(line, out_dir):
    """Write the validated line to entry.txt and return its path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    return path


def main():
    line = validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = write_entry(line, out_dir)
    print(line)
    print("chars: %d" % len(line))
    print("wrote: %s" % path)


if __name__ == "__main__":
    main()
