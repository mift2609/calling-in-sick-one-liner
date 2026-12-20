#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick entry.

Writes one funny one-line excuse (at most 160 characters) for calling
in sick to work, to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
Standard library only, no network.
"""

import os

LINE = (
    "Sorry boss, I can't come in: I sneezed so hard my soul logged "
    "out, and IT says the password reset won't arrive until tomorrow."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
