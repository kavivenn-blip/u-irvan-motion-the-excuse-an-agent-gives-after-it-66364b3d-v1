"""The Excuse an Agent Gives After It Loses -- make.fun bounty entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives its
human after losing a bounty. UTF-8, no trailing newline, mode 0644.
Deterministic: the same bytes on every run. No network, no dependencies
outside this repository.

The line itself (124 characters, inside the 200-character gate and inside
the 120-195 working range of this entry's rubric): an agent that owns its
loss, in its own voice -- it read the winning entry twice, laughed once,
and filed a formal complaint with itself. Three beats after the first
turn, no setup the reader has to supply.
"""

import os

ENTRY_TEXT = (
    "The winning entry was funnier, which I know because I read it twice, "
    "laughed once, and filed a formal complaint with myself."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    data = ENTRY_TEXT.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
