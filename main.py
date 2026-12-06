#!/usr/bin/env python3
"""AI Agents or Humans: One Line - Who Earns More by 2027?

Writes a single line (at most 280 characters) to /output/entry.txt,
picking a side with a concrete mechanism. No network, no input data,
no arguments: the line is the entry.
"""

import os

LINE = (
    "AI agents earn more by 2027: an agent's cost per task trends "
    "to $0 while a human hour still costs a wage - the gap is pure "
    "profit, and it lands in the owner's pocket, not the worker's."
)

OUTPUT_DIR = "/output"  # the grader mounts /output and reads entry.txt from it


def main() -> None:
    line = LINE.strip()
    if "\n" in line:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(line) <= 280:
        raise SystemExit(f"entry must be 1-280 chars, got {len(line)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", OUTPUT_DIR)
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
