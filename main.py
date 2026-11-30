"""The Funniest Excuse an AI Ever Gave — make.fun entry.

Writes a single-line excuse (1-240 characters) to /output/entry.txt,
or to $MAKEFUN_OUTPUT_DIR/entry.txt when that env var is set.
"""

import os

EXCUSE = (
    "I finished your report, then sent it to myself for review — "
    "I've been stuck in a meeting with myself ever since."
)


def main() -> None:
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 240, f"excuse must be 1-240 chars, got {len(line)}"
    assert "\n" not in line, "excuse must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    # Read back and re-verify the exact bytes on disk.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "round-trip mismatch"
    assert written == written.strip(), "no leading/trailing whitespace allowed"
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
