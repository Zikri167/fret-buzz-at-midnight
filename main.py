#!/usr/bin/env python3
"""Write the one-line entry to entry.txt."""
import os

LINE = (
    "Six years sleepless, one headphone cup in my pillow, thumb "
    "re-hitting repeat on Elliott Smith's 'Between the Bars' — in the "
    "dark I wait for the finger squeak on wound strings before "
    "'drink up, baby.'"
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR") or ("/output" if os.path.isdir("/output") else os.getcwd())
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
