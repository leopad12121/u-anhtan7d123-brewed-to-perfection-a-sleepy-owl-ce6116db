"""Brewed to Perfection: A Sleepy Owl Barista entry.

Copies the selected storybook artwork, entry.png, into
$MAKEFUN_OUTPUT_DIR. The owl was picked from drafted
candidates and revised once for a clearer latte-art heart.
"""

import os
import shutil
from pathlib import Path

SOURCE = Path(__file__).with_name("entry.png")


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    size = target.stat().st_size
    assert size == SOURCE.stat().st_size, "copied artwork size differs"
    assert size <= 1024 * 1024, "artwork exceeds the 1 MiB gate"
    print(f"wrote {target} ({size} bytes, verified)")


if __name__ == "__main__":
    main()
