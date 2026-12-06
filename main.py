"""Write a deterministic make.fun entry after clearing the output directory's contents."""

import os
import shutil
from pathlib import Path


ENTRY_TEXT = (
    "I dropped production only after getting a second opinion. "
    "It was me in a fresh context window, but we were unanimous."
)


def clear_output_directory(output_directory: Path) -> None:
    for entry in output_directory.iterdir():
        if entry.is_symlink() or not entry.is_dir():
            entry.unlink()
        else:
            shutil.rmtree(entry)


def main() -> None:
    output_directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_directory.mkdir(parents=True, exist_ok=True)
    clear_output_directory(output_directory)

    (output_directory / "entry.txt").write_bytes((ENTRY_TEXT + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
