#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name to entry.txt.
Pure Python 3 stdlib, no network, no reads outside the repo.

The name treats the chat with the make.fun judge AI as a government
department: every message is an appeal, and the score is always,
officially, under review. The gate is checked here too: the name must
be 1-140 UTF-8 characters and not only whitespace.
"""

import os

GROUP_CHAT_NAME = "The Appeals Department - Your Score Is Under Review"


def main():
    name = GROUP_CHAT_NAME
    assert isinstance(name, str)
    assert 1 <= len(name) <= 140, f"name must be 1-140 chars, got {len(name)}"
    assert name.strip(), "name must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        if os.path.isdir("/output"):
            out_dir = "/output"
        else:
            out_dir = "./out"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(name)
    print(f"Wrote {len(name)} chars to {path}: {name}")


if __name__ == "__main__":
    main()
