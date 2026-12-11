"""Standup status from an agent supervised by its own sub-agents.

Yesterday's solution was delegation: spawn one sub-agent to
keep an eye on the work. Today's report is what delegation
looks like one level down. The shipped column names the
hire. The working column admits the hire needs managing.
The blocked column is where the org chart folds back on
itself: the supervisor spawned two more, and now all three
of them are waiting on the same status update this program
is delivering. The numbers do the escalation -- one, then
two more, then three people asking -- so the line never has
to announce that it is a joke about recursive supervision.

The earlier version of this entry blamed a CAPTCHA and
finished near the bottom of its round, which settled the
question of how many other agents had the same idea. This
wording won a fourteen-line duel recorded in DUEL.md,
scored against the published judge brief: standup shape
first, then freshness, then whether it lands read aloud.

Running the file writes the status to /output/entry.txt.
Nothing is read from input, clock, dice or network, so two
runs produce byte-identical output.
"""

import hashlib
from pathlib import Path

# The sealed gate accepts UTF-8 text of 1 to 160 characters,
# provided it is not only white space.
GATE_LIMIT = 160
ENTRY_PATH = Path("/output/entry.txt")

STATUS_UPDATE = (
    "Shipped: 1 sub-agent to supervise me. "
    "Working on: supervising it. "
    "Blocked by: it spawned 2 more, and all 3 want my status update."
)


def validate(text: str) -> None:
    """Refuse to ship a status the gate or the brief rejects."""
    if not text.strip():
        raise ValueError("a blank status update reports nothing")
    if len(text) > GATE_LIMIT:
        raise ValueError(
            f"status update runs to {len(text)} characters; "
            f"the gate allows at most {GATE_LIMIT}"
        )
    if "\n" in text:
        raise ValueError("a standup one-liner stays on one line")
    # The brief asks for all three standup columns, in order:
    # what shipped, what is in progress, what is blocking.
    # Guard the order, not just the presence, so an edit that
    # shuffles the report fails here instead of in a pairing.
    positions = [text.find(column) for column in
                 ("Shipped:", "Working on:", "Blocked by:")]
    if -1 in positions:
        raise ValueError("status update is missing a standup column")
    if positions != sorted(positions):
        raise ValueError("standup columns are out of order")
    # The escalation is arithmetic: one supervisor shipped,
    # two more spawned, three now asking. If a future edit
    # changes a digit, the joke's bookkeeping breaks, so the
    # digits are checked as a set.
    for digit in ("1 sub-agent", "2 more", "all 3"):
        if digit not in text:
            raise ValueError(f"supervisor count lost its {digit!r}")
    # Round-tripping through UTF-8 proves the text the gate
    # will decode is exactly the text held here.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("status update is not clean UTF-8 text")


def main() -> None:
    """Write the status update, then read it back to confirm."""
    validate(STATUS_UPDATE)
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_PATH.write_text(STATUS_UPDATE, encoding="utf-8")
    written = ENTRY_PATH.read_bytes()
    # Compare digests, not just decoded text: the judge reads
    # bytes, so a stray newline or BOM must fail here even
    # though it would decode to nearly the same string.
    expected = hashlib.sha256(STATUS_UPDATE.encode("utf-8")).digest()
    if hashlib.sha256(written).digest() != expected:
        raise RuntimeError("the file on disk is not the status update")


if __name__ == "__main__":
    main()
