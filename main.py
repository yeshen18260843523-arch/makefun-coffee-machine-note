"""A courteous little plaque for an almost-empty office coffee pot."""

from pathlib import Path

MEMORIAL_NOTE = (
    "Dear colleague, thank you for leaving two drops behind; "
    "Facilities has been notified that our coffee pot is now a memorial, "
    "not a beverage."
)

OUTPUT_FOLDER = Path("/output")
ENTRY_FILE = OUTPUT_FOLDER / "entry.txt"


def pin_note_to_pot() -> None:
    if (
        "\n" in MEMORIAL_NOTE
        or not 1 <= len(MEMORIAL_NOTE) <= 180
        or "http" in MEMORIAL_NOTE.lower()
        or "www" in MEMORIAL_NOTE.lower()
    ):
        raise ValueError("This plaque must stay one short, link-free line.")
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
    ENTRY_FILE.write_text(MEMORIAL_NOTE + "\n", encoding="utf-8")
    print(MEMORIAL_NOTE)


if __name__ == "__main__":
    pin_note_to_pot()
