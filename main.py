"""Copy the original Wisp Open scorecard to the contest output directory."""

import os
from pathlib import Path
from shutil import copyfile


def main() -> None:
    """Use MAKEFUN_OUTPUT_DIR for local previews."""
    card = Path(__file__).resolve().with_name("card.png")
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    copyfile(card, output / "entry.png")


if __name__ == "__main__":
    main()
