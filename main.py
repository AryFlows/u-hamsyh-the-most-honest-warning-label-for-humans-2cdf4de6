import os
from pathlib import Path

LABEL = 'WARNING: Says "I\'m fine" at 4% battery; requires coffee, sleep, and one compliment from 2019 to restart.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LABEL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
