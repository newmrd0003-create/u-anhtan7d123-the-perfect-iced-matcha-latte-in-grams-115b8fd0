#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams.

Ceremonial matcha whisked thick at a 1:10 ratio, floated over
iced sweetened milk so the layers stay clean until the first
stir. Every quantity is weighed in grams; nothing is guessed.
"""

import os
from pathlib import Path

RECIPE = (
    "Whisk 4g ceremonial matcha with 40g water at 75°C until glossy "
    "and lump-free. Fill a glass with 120g ice, pour in 150g cold "
    "milk and 12g honey syrup, then float the matcha slowly over "
    "the back of a spoon. Stir once. Tip: keep water under 80°C — "
    "hotter water turns matcha bitter; a 1:10 matcha-to-water "
    "whisk gives a thick, sweet layer."
)
LIMIT = 500
REQUIRED = ("4g ceremonial matcha", "40g water", "150g cold milk",
            "12g honey syrup", "75°C")


def check(text):
    """The recipe must fit the cap and name every weighed part."""
    if not text.strip() or text != text.strip():
        raise ValueError("recipe must not carry stray whitespace")
    if len(text) > LIMIT:
        raise ValueError("recipe exceeds 500 characters")
    for part in REQUIRED:
        if part not in text:
            raise ValueError(f"recipe is missing {part}")
    return text


def output_path():
    """Honour $MAKEFUN_OUTPUT_DIR, else write under /output."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    line = check(RECIPE)
    assert len(line) == 335, len(line)
    output_path().write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
