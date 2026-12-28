"""One stop too far, three winters running: Dreams on repeat."""

import os
import pathlib

LINE = (
    "'Dreams' by Fleetwood Mac — three winters of night buses home, and I still "
    "ride one stop past mine so the bassline under 'thunder only happens when "
    "it's raining' can finish."
)


def deliver() -> None:
    folder = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + chr(10), encoding="utf-8")


if __name__ == "__main__":
    deliver()
