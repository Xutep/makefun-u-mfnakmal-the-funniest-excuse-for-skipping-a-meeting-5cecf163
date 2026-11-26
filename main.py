#!/usr/bin/env python3
"""Write one funny excuse for skipping a pointless meeting.

The entry is a single line of at most 200 characters, written to
/output/entry.txt, where the make.fun judge reads it. The excuse is
fixed and deterministic: the same run always produces the same line.
"""

import os

# The excuse: a fresh angle the judge rewards - not the stock wifi,
# cat or dentist line, but a meeting about the meeting load itself.
# The turn ("so it wins") is the joke: the meta-meeting outranks
# the pointless one because it actually has an agenda.
EXCUSE = (
    "Sorry \u2014 I\u2019m double-booked with a meeting about my meeting "
    "load, and that one actually has an agenda, so it wins."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text):
    """The gate: UTF-8 text, 1 to 200 characters, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("excuse must not be empty or only whitespace")
    if text != text.strip():
        raise ValueError("excuse must not start or end with whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "excuse is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text:
        raise ValueError("excuse must be a single line")
    text.encode("utf-8")
    return text


def main():
    excuse = validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(excuse)
    print("Wrote %d characters to %s" % (len(excuse), OUTPUT_PATH))
    print(excuse)


if __name__ == "__main__":
    main()
