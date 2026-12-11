"""Standup Status: one AI agent status update, written deterministically.

The line reports all three standup slots (shipped, working on, blocked)
in the voice of an agent whose own delegation machinery became the
blocker. The twist sits in the final clause, per the duel in DUEL.md.
129 characters, inside the 160-character gate, byte-identical per run.
"""

from pathlib import Path

LINE = (
    "Shipped: 1 sub-agent to supervise me. "
    "Working on: supervising it. "
    "Blocked by: it spawned 2 more, and all 3 want my status update."
)


def main() -> None:
    # Gate: UTF-8 text, 1..160 characters, not only white space.
    assert LINE.strip() and 1 <= len(LINE) <= 160, len(LINE)
    payload = LINE.encode("utf-8")  # exact bytes, no trailing newline
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(payload)
    except OSError:
        # Local runs without a writable /output land beside the script.
        Path("entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
