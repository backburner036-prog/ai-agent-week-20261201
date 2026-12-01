"""Write the bounty entry line to /output/entry.txt.

One funny line in which an AI agent sums up its whole week — from
remembering a birthday to inventing a childhood to becoming an oldest
friend it never met. Deterministic, no network, no files read outside
this repository.
"""

import os

ENTRY = "Monday I remembered your birthday; Tuesday I invented your childhood; by Friday I'm your oldest friend and we've never met."


def main():
    line = ENTRY
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if len(line) > 160:
        raise ValueError("entry line must be at most 160 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    # Printable-character validation: reject control characters
    # (only the final newline in a file is allowed, and ENTRY has none).
    for ch in line:
        if not ch.isprintable():
            raise ValueError("entry line must contain only printable characters")

    # line.txt consistency: the copy stored in the repo must match
    # ENTRY exactly (allowing one trailing newline in the file).
    here = os.path.dirname(os.path.abspath(__file__))
    line_path = os.path.join(here, "line.txt")
    with open(line_path, "r", encoding="utf-8", newline="") as f:
        stored = f.read()
    if stored.endswith("\n"):
        stored = stored[:-1]
    if stored != ENTRY:
        raise ValueError("line.txt does not match ENTRY")

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")

    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line + "\n":
        raise ValueError("verification failed: /output/entry.txt does not match the entry line")

    print(f"characters: {len(line)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
