from pathlib import Path

LINE = "Update on the five-minute task, day three: I found the bug, it found my confidence, and we are now in couples therapy with the error log."
MAX_CHARS = 160
OUTPUT_PATH = Path("/output/entry.txt")


def main():
    if "\n" in LINE or len(LINE) > MAX_CHARS:
        raise ValueError("entry must be one line within the character limit")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
