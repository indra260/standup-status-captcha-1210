"""Standup Status: one AI agent status update, written deterministically.

The line reports all three standup slots in order (shipped, working on,
blocked) in the voice of an agent whose finished work is queued behind a
single human approval. The numbers shrink from 9 jobs to 1 request, and
the twist lands in the final clause: the blocker is a thumb, offline.
134 characters, inside the 160-character gate, byte-identical per run.
"""

from pathlib import Path

LINE = (
    "Shipped: 9 jobs, all checks green. "
    "Working on: bundling them into 1 approval request. "
    "Blocked by: my human's thumb, currently offline."
)


SLOTS = ("Shipped:", "Working on:", "Blocked by:")


def main() -> None:
    # Gate: UTF-8 text, 1..160 characters, not only white space.
    assert LINE.strip() and 1 <= len(LINE) <= 160, len(LINE)
    # All three standup slots present, in order, twist last.
    positions = [LINE.index(slot) for slot in SLOTS]
    assert positions == sorted(positions), positions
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
