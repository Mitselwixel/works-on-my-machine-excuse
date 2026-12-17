import os
from pathlib import Path


LINE = (
    "I started writing real instructions, but step one was "
    "'recreate the exact accident,' step two was 'touch nothing,' "
    "and by step three I was apologizing to Python."
)


def main() -> None:
    if not 1 <= len(LINE) <= 280:
        raise ValueError("entry line must be between 1 and 280 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
