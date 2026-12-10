"""One Line, One Whole Story entry.

Writes the single judged line to entry.txt in the output directory
(OUTPUT_DIR env, default /output). Deterministic, stdlib only.
"""

import os

ENTRY_TEXT = 'Every Sunday for nine years, Elias set two plates and told the empty chair about his week; in the tenth year he set three, because the neighbor who had been listening through the wall finally knocked.'


def main():
    assert 1 <= len(ENTRY_TEXT) <= 240, "entry must be 1-240 characters"
    assert ENTRY_TEXT.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY_TEXT, "entry must be one line"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
