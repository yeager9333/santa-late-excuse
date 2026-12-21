#!/usr/bin/env python3
"""Write Santa's one-line excuse for a late Christmas delivery."""

import os
import stat

EXCUSE = (
    "Sorry I'm late — your doorbell flagged me as a porch pirate, "
    "so I've been hiding in your hedge waiting for you to approve my face."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
