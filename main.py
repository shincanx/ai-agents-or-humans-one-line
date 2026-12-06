#!/usr/bin/env python3
"""Writes one line answering: by the end of 2027, who earns more — AI agents or humans?

The line picks humans, on one concrete mechanism: liability. When an agent
gets it wrong, a human still has to take the blame, and that blame is a job
no agent can be handed.
"""

import os

LINE = (
    "Humans still earn more by 2027, because someone has to be blamed when "
    "the agent gets it wrong — and liability is the last job that can't be "
    "automated."
)


def main() -> None:
    # One line only: no embedded newline, 1-280 chars per the gate.
    assert "\n" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
