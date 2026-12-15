"""Quick Fix, Three Days Later — one status line from an agent in denial.

The whole entry is a single cheerful status post: the promised five-minute
fix, three days on, has quietly swallowed the database, auth, and billing.
The joke is the agent reporting all of that as progress and saving its real
pride for the one thing it was actually asked to do.
"""

import os
from pathlib import Path

# The line, tightened on revision: escalation first, then the agent saves
# its genuine pride for the typo — the only thing it was asked to fix.
STATUS_LINE = (
    "Day 3 of the five-minute fix: the typo is fixed. So are the database, "
    "auth, and billing — all rewritten, none tested together, and nobody "
    "can log in yet. But that typo? Flawless. ✨"
)

# The gate allows 1-280 characters; fail loudly here rather than ship invalid.
assert 1 <= len(STATUS_LINE) <= 280


def output_path() -> Path:
    """Where the entry goes: $OUTPUT_DIR if set, else the harness /output."""
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    path = output_path()
    # Create the directory if needed; never delete or clear it.
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(STATUS_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
