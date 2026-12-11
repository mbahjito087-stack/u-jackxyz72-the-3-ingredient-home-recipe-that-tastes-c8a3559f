#!/usr/bin/env python3
"""Write one 3-ingredient recipe line that tastes expensive.

The dish leans on technique rather than pricey shopping: skin-on chicken
thighs render their own fat from a cold pan, so the skin turns shatteringly
crisp while a squeeze of lemon and smashed garlic finish in that golden fat.
"""

import os
from pathlib import Path

# Three cheap ingredients (chicken thighs, lemon, garlic) and one trick:
# patience -- leave the skin alone in a cold pan until it crisps.
RECIPE_LINE = (
    "Skin-on chicken thighs, skin-side down in a cold pan, left alone "
    "until skin shatters crisp; a squeeze of lemon, smashed garlic "
    "sizzling in the golden fat."
)


def output_path() -> Path:
    """Return where the entry line belongs, honoring the harness override."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(directory) / "entry.txt"


def main() -> None:
    line = RECIPE_LINE.strip()
    if not 1 <= len(line) <= 160:
        raise ValueError(f"recipe line must be 1-160 characters, got {len(line)}")
    if "\n" in line:
        raise ValueError("recipe must be a single line")

    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    print(f"{line} ({len(line)} characters)")


if __name__ == "__main__":
    main()
