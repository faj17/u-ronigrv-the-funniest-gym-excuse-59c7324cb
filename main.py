"""The Funniest Gym Excuse — make.fun entry.

Writes one line, the funniest excuse for skipping the gym today,
to /output/entry.txt (no trailing newline).
"""

import os

SETUP = "Skipping the gym today \u2014 I pulled a muscle reaching for the remote,"
PUNCH = "so I'm counting that as cardio and calling it a day."


def assemble():
    return SETUP + " " + PUNCH


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > 200:
        raise ValueError("entry must be 1-200 characters")
    if len(text.split()) > 40:
        raise ValueError("entry must be at most 40 words")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    entry = validate(assemble())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
