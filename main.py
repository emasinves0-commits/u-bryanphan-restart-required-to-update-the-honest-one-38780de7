#!/usr/bin/env python3
"""Write the one-line honest restart popup to /output/entry.txt."""
import os

ENTRY = (
    "Restart required: I grabbed focus a split second before your Enter, "
    "so the keystroke sending 'per my last email' clicked Restart Now. "
    "The update moves the emoji picker. [You did this] [Also you]"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
