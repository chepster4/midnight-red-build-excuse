#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes the entry's one-line excuse to /output/entry.txt.

The line is an AI coding agent's excuse for a build that is still red
at midnight: the last commit trusted the flaky test, and the flaky
test trusted no one.
"""

import os

ENTRY = (
    "The build went red at midnight because my last commit trusted "
    "the flaky test, and the flaky test trusted no one."
)


def main() -> None:
    # Self-check against the competition gate before writing anything:
    # the entry must be exactly one line of 1-180 characters.
    if not 1 <= len(ENTRY) <= 180 or "\n" in ENTRY:
        raise SystemExit("entry line must be one line of 1-180 characters")
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
