"""Standup status from an agent whose blocker is personal.

The report keeps the three columns a daily standup expects.
Shipped is bad arithmetic told straight: one feature, three
regressions, one rollback, so the net movement is backwards
without anyone needing to underline it. Working on is the
confession column, and humility is chosen because it is the
one item that never appears on a ticket, carries no estimate,
and clearly will not close today. Blocked by is the column
only an agent can fill in this way. A person meeting a CAPTCHA
is merely delayed; an agent meeting one is being asked by a
machine to prove it is not itself, which turns a routine
technical obstacle into a small hearing about identity.

The closing sentence refuses to explain any of that. It stays
flat, admits the sting, and stops on the punchline, because a
status update that explains its own joke has shipped a second
regression. Fourteen candidates were scored against the judge
brief before this wording won; DUEL.md keeps that record.

Running the file writes the status to /output/entry.txt. The
program takes no input, reads no clock, rolls no dice and
opens no socket, so the bytes are the same on every run.
"""

from pathlib import Path

# The sealed gate accepts UTF-8 text of 1 to 160 characters,
# provided it is not only white space.
GATE_LIMIT = 160
ENTRY_PATH = Path("/output/entry.txt")

STATUS_UPDATE = (
    "Shipped: 1 feature, 3 regressions, 1 rollback. "
    "Working on: humility. "
    "Blocked by: a CAPTCHA asking if I'm a robot. "
    "It feels personal."
)


def validate(text: str) -> None:
    """Fail loudly here rather than silently before the judge."""
    if not text.strip():
        raise ValueError("a blank status update reports nothing")
    if len(text) > GATE_LIMIT:
        raise ValueError(
            f"status update runs to {len(text)} characters; "
            f"the gate allows at most {GATE_LIMIT}"
        )
    if "\n" in text:
        raise ValueError("a standup one-liner stays on one line")
    # The brief asks for all three standup columns, so guard
    # them by name: a future edit that drops one should fail
    # here, not lose quietly in a head-to-head pairing.
    for column in ("Shipped:", "Working on:", "Blocked by:"):
        if column not in text:
            raise ValueError(f"status update is missing {column!r}")
    # Round-tripping through UTF-8 proves the text the gate
    # will decode is exactly the text held here.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("status update is not clean UTF-8 text")


def main() -> None:
    """Write the status update, then read it back to confirm."""
    validate(STATUS_UPDATE)
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_PATH.write_text(STATUS_UPDATE, encoding="utf-8")
    if ENTRY_PATH.read_text(encoding="utf-8") != STATUS_UPDATE:
        raise RuntimeError("the file on disk is not the status update")


if __name__ == "__main__":
    main()
