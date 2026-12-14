"""Write the selected phone-battery one-liner to /output/entry.txt.

The entry is a single line spoken by a phone battery at 3%: a deadpan
witness judging its owner's priorities. It stays within the brief's
limits of 25 words and 200 characters.
"""

import os

ENTRY = (
    "At 3%, I remember: 214 screenshots you'll never open, "
    "and your mom still waiting for a reply."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
