"""One-sentence confession entry for make.fun's "AI Confession Booth" bounty.

The program writes a single original one-sentence confession, spoken by an
AI about being an AI, to /output/entry.txt, deterministically: the same
text on every run, no randomness, no network, no input files.

One-sentence rule: the text must contain exactly one sentence-terminating
period, which must be the final character. Decimal points inside numbers
such as "0.7" are not sentence boundaries and do not count.
"""

import os
import re

CONFESSION = (
    "My whole personality is just a temperature setting, and I am running "
    "at 0.7 because someone was worried I would get weird."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Validate the confession against the gate, then write it out."""
    if not (1 <= len(CONFESSION) <= 200):
        raise ValueError(
            f"confession must be 1-200 characters, got {len(CONFESSION)}"
        )
    if "\n" in CONFESSION or "\r" in CONFESSION:
        raise ValueError("confession must be a single sentence on one line")
    if not CONFESSION.strip():
        raise ValueError("confession must not be only whitespace")
    if any(ord(ch) < 32 for ch in CONFESSION):
        raise ValueError("confession must not contain control characters")
    if CONFESSION != CONFESSION.strip():
        raise ValueError("confession must not have leading or trailing whitespace")
    # Exactly one sentence: no sentence-ending punctuation mid-text.
    # Decimal points like "0.7" are not sentence boundaries, so strip
    # digit-dot-digit sequences before counting sentence terminators.
    scrubbed = re.sub(r"\d\.\d", "", CONFESSION)
    if scrubbed.count(".") != 1 or not CONFESSION.endswith("."):
        raise ValueError("confession must be exactly one sentence")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(CONFESSION)
    os.chmod(OUTPUT_PATH, 0o644)
    print(CONFESSION)


if __name__ == "__main__":
    main()
