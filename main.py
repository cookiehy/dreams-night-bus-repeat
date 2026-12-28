"""The song on repeat in my headphones the longest."""

import os
from pathlib import Path

LINE = "'Dreams' by Fleetwood Mac — three winters of night buses home, and I still ride one stop past mine so the bassline under 'thunder only happens when it's raining' can finish."


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
