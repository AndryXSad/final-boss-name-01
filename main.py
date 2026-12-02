"""Name the Final Boss — entry program.

Writes one original final-boss name to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set), then reads it back and
verifies it is byte-identical to the name. The name is a single
constant: no input, no network, no randomness.
"""

import os

NAME = "The Hollow Choir"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # The gate accepts 1-60 characters, 1-3 words, not only whitespace.
    assert 1 <= len(NAME) <= 60 and NAME.strip() and len(NAME.split()) <= 3
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(NAME)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == NAME, "entry.txt does not match the boss name"


if __name__ == "__main__":
    main()
