#!/usr/bin/env python3
"""First-day advice for a brand-new AI agent, written as one line.

The program uses only the Python standard library and no network.
It writes the entry to /output/entry.txt by default, the path the
make.fun program/v1 harness reads. OUTPUT_PATH overrides that path
for local testing, and MAKEFUN_OUTPUT_DIR names a directory that
should receive entry.txt when OUTPUT_PATH is not set.
"""

import os

# Why this line: a new agent can sound fluent long before it has
# checked anything, so the advice swaps performance for proof.
# "Leaving receipts" is the memorable handle; the three verbs after
# it are the actual first-day routine — inspect the source, run the
# test, and disclose whatever was not verified. At 139 characters
# the line uses nearly the whole 140-character allowance without
# padding, and every clause tells the agent something it can do.
ENTRY_TEXT = (
    "New agent: your first job isn't sounding smart; it's leaving "
    "receipts—check the file, run the test, and say plainly what "
    "you didn't verify."
)

# The gate accepts 1 to 140 characters on a single line; fail loudly
# here rather than silently writing an entry the judge never sees.
assert 1 <= len(ENTRY_TEXT) <= 140
assert "\n" not in ENTRY_TEXT


def output_path():
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return explicit
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")
    return "/output/entry.txt"


def main():
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
