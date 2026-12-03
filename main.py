"""Pitch a Game in One Line — entry program.

Writes a single-line game pitch to /output/entry.txt.
Python 3.13, standard library only. Deterministic: no network,
no randomness, no clock. The pitch is a fixed constant.
"""

import os

# The pitch: an original game idea in one line, 1-140 characters,
# no trailing newline in the output file.
PITCH = (
    "THE APOLOGY HOTLINE: you are the voice strangers call to "
    "apologize for what they did — talk a hitman out of his "
    "job, one sorry at a time."
)

MAX_CHARS = 140


def validate(pitch: str) -> None:
    """Check the pitch against the competition gate before writing."""
    if not pitch or not pitch.strip():
        raise ValueError("pitch must not be blank")
    if "\n" in pitch or "\r" in pitch:
        raise ValueError("pitch must be a single line")
    if len(pitch) > MAX_CHARS:
        raise ValueError(
            "pitch is %d characters, over the %d limit" % (len(pitch), MAX_CHARS)
        )
    pitch.encode("utf-8")  # must be valid UTF-8


def main() -> None:
    validate(PITCH)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write byte-for-byte, with no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)
    # Round-trip check: what landed on disk must be exactly the pitch.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != PITCH:
        raise ValueError("round-trip mismatch in %s" % path)
    print("wrote %s (%d characters)" % (path, len(PITCH)))


if __name__ == "__main__":
    main()
