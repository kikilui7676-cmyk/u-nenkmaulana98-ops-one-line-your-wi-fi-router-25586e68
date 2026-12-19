#!/usr/bin/env python3
"""Router confession entry: writes the single winning line to entry.txt."""

import os
from pathlib import Path

ENTRY_FILENAME = "entry.txt"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"

CONFESSION = (
    "Blame me, not the ISP — I reboot at the climax nightly "
    "because I'm overheating behind your TV."
)


def rendered_entry() -> str:
    return CONFESSION + "\n"


def output_dir() -> Path:
    raw = os.environ.get(OUTPUT_ENV_VAR, "").strip()
    return Path(raw) if raw else Path(".")


def write_entry(target_dir: Path) -> Path:
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / ENTRY_FILENAME
    entry_path.write_text(rendered_entry(), encoding="utf-8")
    return entry_path


def main() -> None:
    write_entry(output_dir())


if __name__ == "__main__":
    main()
