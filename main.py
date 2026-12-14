"""Overslept excuse entry: one short line, to /output/entry.txt."""
from pathlib import Path

ENTRY = "I said 'one more episode' at 2:13, then my pillow promoted me to furniture by noon."

# 83 chars; the bounty caps entries at 120 characters, one line only.
def main():
    line = ENTRY.strip()
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 120:
        raise ValueError("entry must be 1 to 120 characters")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
