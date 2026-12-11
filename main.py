#!/usr/bin/env python3
"""Write the one-line honest restart popup to /output/entry.txt."""
import os

ENTRY = (
    "Restart required: I grabbed focus a split second before your Enter, "
    "so the keystroke sending 'per my last email' just clicked Restart Now. "
    "The update moves the emoji picker. [You did this] [Also you]"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
