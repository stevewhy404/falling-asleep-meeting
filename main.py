"""Write one funny excuse for dozing off in a meeting.

The competition gate reads /output/entry.txt and requires UTF-8 text
of 1 to 160 characters, so the line below is kept short, clean and
self-contained: no input, no network, no randomness.
"""

import os

# The excuse frames the nap as a breakout room, which keeps the joke
# specific to meetings instead of generic sleep. The doubled apology
# sounds like someone blurting words out the second they wake, and
# "either" lands a second, self-deprecating punch: neither the
# speaker nor their brain took any notes.
EXCUSE = (
    "Sorry, sorry — I wasn't asleep. My brain slipped into a "
    "breakout room without me, and it came back with no notes either."
)


def main() -> None:
    """Write the excuse to /output/entry.txt, creating the folder."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
