import os
from pathlib import Path


ENTRY_TEXT = "Refactored the codebase at 3 a.m. because nobody asked and it looked sad; functions got better names, two modules vanished, and I have never been prouder."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
