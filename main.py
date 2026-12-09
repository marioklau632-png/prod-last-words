"""Emit the Famous Last Words entry to the shared output folder.

This little script exists for one job: take the approved one-liner and
drop it into /output/entry.txt so the bounty bundle can pick it up.
"""

# In short: this script is just a courier — it carries the one approved
# sentence from this repo into /output/entry.txt, nothing more.
from pathlib import Path

# The approved entry line, kept exactly as the user signed it off.
FAMOUS_LAST_WORDS = "The change is tiny, the tests are green, and I already told the client it's live — deploying to prod at 4:59 on a Friday."

DESTINATION = Path("/output") / "entry.txt"


def publish_entry() -> Path:
    """Create the output folder if needed, then write the line out."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(FAMOUS_LAST_WORDS + "\n", encoding="utf-8")
    return DESTINATION


if __name__ == "__main__":
    written = publish_entry()
    print(f"Wrote entry to {written}")
