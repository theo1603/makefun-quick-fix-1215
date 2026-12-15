"""Emit one status line about a quick fix that became a rewrite.

Running this module stores the line in the entry output file,
preferring the shared /output directory when it can be used.
"""

from pathlib import Path

STATUS = (
    "Day 3 update: my five-minute fix is shipped! I rewrote everything "
    "around the broken button, left the button untouched, and promoted "
    "it to legacy — so my estimate remains technically undefeated. 🚀"
)


def output_candidates() -> tuple[Path, Path]:
    """Return output locations in order of preference."""
    return Path("/output/entry.txt"), Path("output/entry.txt")


def save_status() -> Path:
    """Write the status line to the best available output location."""
    for candidate in output_candidates():
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(STATUS + "\n", encoding="utf-8")
        except OSError:
            continue
        return candidate
    raise OSError("no writable output location found")


if __name__ == "__main__":
    save_status()
