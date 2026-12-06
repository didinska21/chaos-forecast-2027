"""Write the 2027 economic-crisis forecast to entry.txt."""

from argparse import ArgumentParser
from pathlib import Path


ENTRY = "In 2027's jobs crisis, 300 people will queue for a dishwasher job. \"I used to own a restaurant.\""


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("/output"),
        help="directory to receive entry.txt (default: /output)",
    )
    output_dir = parser.parse_args().output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        ENTRY + "\n", encoding="utf-8", newline="\n"
    )


if __name__ == "__main__":
    main()
