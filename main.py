#!/usr/bin/env python3
"""Write the iced matcha latte recipe entry to entry.txt."""

import os
import stat
from pathlib import Path

ENTRY = """Iced Matcha Latte (1 glass)
Ingredients: 4 g ceremonial matcha, 60 g water, 180 g cold whole milk, 15 g simple syrup (1:1), 110 g ice.
1. Stir milk and syrup in the glass, add ice.
2. Sift matcha into a bowl, add water at 75°C, whisk fast in an M motion for 20 seconds until smooth with fine foam.
3. Immediately pour matcha slowly over the ice so it layers green over white. Stir before drinking.
Tip: Keep matcha:water at 1:15 — less water leaves clumps, more makes the latte watery.
"""


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
