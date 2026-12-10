# Test results — One Line, One Whole Story

- Entrypoint: `main.py` (Python standard library only, deterministic, no network, clock, or random)
- Python version used locally: Python 3.12.3
- Command pattern: `OUTPUT_DIR=<temp-dir-a> python3 main.py`, then `OUTPUT_DIR=<temp-dir-b> python3 main.py`
- Output file: `entry.txt` in each output directory

## Results

- Run 1 and Run 2 outputs: byte-identical (`cmp` clean)
- Output size: 201 bytes (200 characters plus one trailing newline)
- Character count of the line: 200 (gate: 1-240 characters — pass)
- Lines: exactly 1 line, single trailing newline, no blank second line
- Encoding: UTF-8 — pass
- Not only whitespace — pass
- Gate assertion in `main.py` (1-240 characters, non-whitespace, one line): pass

## Entry text written

Every Sunday for nine years, Elias set two plates and told the empty chair about his week; in the tenth year he set three, because the neighbor who had been listening through the wall finally knocked.
