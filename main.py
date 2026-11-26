"""The 3AM Commit Message — writes the single funniest one-line commit message."""
import os

LINE = "fix: changed one character at 3am, everything works now, I refuse to find out which character it was"


def main():
    # Gate: the sealed scorer requires 1 to 139 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 139 and LINE.strip(), "entry line outside the 1-139 gate"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
