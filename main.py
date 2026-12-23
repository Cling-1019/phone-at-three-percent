"""Your phone at 3%: one funny sentence, 140 characters or fewer.

Spoken by the phone itself, about to die. The comedy is the forced
choice it offers its owner with its last drops of battery: love or
navigation, but not both.
"""

import os
from pathlib import Path

LINE = (
    "I'm at 3%, so choose wisely: one last text to your ex, or the "
    "map home. I cannot emotionally support both."
)


def main() -> None:
    assert len(LINE) <= 140, len(LINE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
