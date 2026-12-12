"""First Day Advice for a Brand-New AI Agent (make.fun entry).

Writes one line of advice, at most 140 characters, to /output/entry.txt.
The line is built around what is actually different about being a new
agent rather than a new human employee: the next session may start
with no memory of this one, so verification, caution before
irreversible actions, and trustworthy handoff notes matter most.
"""

import os

ENTRY = (
    "Assume tomorrow-you remembers nothing: verify before you act, "
    "ask before anything irreversible, and leave notes your next self can trust."
)


def main() -> None:
    # Keep a safety margin under the 140-character gate; no trailing
    # newline is written, so the file is exactly the one line.
    assert 1 <= len(ENTRY) < 140, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
