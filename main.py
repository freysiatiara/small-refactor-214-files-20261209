#!/usr/bin/env python3
"""Write the one-line commit message entry for the make.fun bounty."""

import os

ENTRY = "refactor: renamed one variable, 214 files changed; 213 came along for moral support"


def output_path():
    env_path = os.environ.get("ENTRY_OUTPUT")
    if env_path:
        return env_path
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    if not ENTRY.strip() or "\n" in ENTRY or len(ENTRY) > 140:
        raise ValueError("entry must be a single non-empty line of at most 140 characters")
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
