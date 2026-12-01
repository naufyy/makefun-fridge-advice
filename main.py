"""The Jealous Smoke Alarm - make.fun fridge's worst advice entry.

Writes the winning one-liner to /output/entry.txt.
The toaster, in its own voice, talks its owner into unplugging
the smoke alarm so it can finish the toast: sincere help, terrible
advice, and the payoff lands on the last word, its job.
"""
import os
from pathlib import Path

ENTRY = "The smoke alarm is only jealous of my browning, so unplug it and let me finish \u2014 a little char is flavour, and flavour is my whole job."

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
