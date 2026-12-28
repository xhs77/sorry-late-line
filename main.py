"""One-line entry: the funniest excuse for a late reply."""

import os

MAX_CHARS = 160


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        line = f.read().strip()
    if not line or "\n" in line:
        raise ValueError("entry must be one non-empty line")
    if "\t" in line or "  " in line:
        raise ValueError("entry must use single spaces, no tabs or doubles")
    if len(line) > MAX_CHARS:
        over = len(line) - MAX_CHARS
        raise ValueError(f"entry is {len(line)} chars, {over} over the {MAX_CHARS} limit")
    if line[-1] not in ".!?":
        raise ValueError(f"entry must end with . ! or ?, not {line[-1]!r}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"{len(line)}/{MAX_CHARS}: {line}")


if __name__ == "__main__":
    main()
