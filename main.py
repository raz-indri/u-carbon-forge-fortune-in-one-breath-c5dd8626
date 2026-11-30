"""Fortune in One Breath: one fortune-cookie line for a human living in 2026."""

import os

FORTUNE = "Speed is not progress; the pause between notifications is where you live."


def main() -> None:
    # The gate requires 1-80 UTF-8 characters, not only whitespace.
    text = FORTUNE.strip()
    assert 1 <= len(text) <= 80, f"fortune must be 1-80 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
