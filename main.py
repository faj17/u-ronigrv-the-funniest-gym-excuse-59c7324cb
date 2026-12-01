"""The Funniest Gym Excuse — make.fun entry.

Writes one line, the funniest excuse for skipping the gym today,
to /output/entry.txt (no trailing newline).

The line is built from two halves so the setup and the payoff stay
separate in the source: the setup names the absurd injury, the punch
relabels that injury as a workout and closes the day. Validation runs
every gate the sealed scorer enforces plus the house style limits
(single line, at most 40 words) before anything is written.
"""

import os

# The excuse, split at the turn: setup first, payoff last.
SETUP = "Skipping the gym today \u2014 I pulled a muscle reaching for the remote,"
PUNCH = "so I'm counting that as cardio and calling it a day."

# House limits for the artifact.
MAX_CHARS = 200
MAX_WORDS = 40
OUTPUT_PATH = "/output/entry.txt"


def entry_parts():
    """Return the non-empty parts of the entry, stripped, in order."""
    return [part.strip() for part in (SETUP, PUNCH) if part.strip()]


def assemble():
    """Join the setup and the payoff into the single entry line."""
    return " ".join(entry_parts())


def count_words(text):
    """Count whitespace-separated words, the way a reader would."""
    return len(text.split())


def validate(text):
    """Enforce every gate the entry must pass, in order of cheapness.

    Raises ValueError naming the failed gate; returns the text
    unchanged when every check passes.
    """
    checks = [
        (lambda t: bool(t and t.strip()), "entry must not be blank"),
        (lambda t: len(t) >= 1, "entry must be at least 1 character"),
        (lambda t: len(t) <= MAX_CHARS, "entry must be 1-200 characters"),
        (lambda t: count_words(t) <= MAX_WORDS, "entry must be at most 40 words"),
        (lambda t: "\n" not in t and "\r" not in t, "entry must be a single line"),
        (lambda t: t == t.strip(), "entry must not have leading or trailing whitespace"),
        (lambda t: "gym" in t.lower(), "entry must mention the gym"),
        (lambda t: t.endswith("."), "entry must end with a full stop"),
        (lambda t: all(a != b for a, b in zip(t.split(), t.split()[1:])),
         "entry must not repeat a word consecutively"),
    ]
    for check, message in checks:
        if not check(text):
            raise ValueError(message)
    return text


def write_entry(text):
    """Write the validated entry with no trailing newline."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main():
    entry = validate(assemble())
    write_entry(entry)


if __name__ == "__main__":
    main()
