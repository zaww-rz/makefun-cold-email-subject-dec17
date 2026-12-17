"""Write the cold-email subject line formula entry (final)."""

from pathlib import Path

ENTRY = (
    "Formula: Idea to [specific outcome] at [company]; "
    "Example: Idea to fill Tuesday hygiene slots at Northwind Dental"
)


def render() -> str:
    """Return the entry exactly as it should be written, with one newline."""
    return ENTRY + "\n"


def main() -> None:
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render(), encoding="utf-8")
    except OSError:
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
