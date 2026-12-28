#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt."""

import os

LINE = (
    "Fleetwood Mac's 'Dreams' \u2014 three winters on the 6:10 train, "
    "one earbud in, rewinding to 'thunder only happens when it's raining' "
    "over that two-note bass; it never hurries, so neither do I."
)


def write_entry(output_dir: str) -> str:
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        write_entry(output_dir)
    except OSError:
        # Local testing fallback when /output is not writable.
        if output_dir == "output":
            raise
        write_entry("output")


if __name__ == "__main__":
    main()
