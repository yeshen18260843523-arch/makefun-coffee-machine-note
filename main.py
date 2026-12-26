"""A sticky note for the office coffee machine, polite but pointed."""

from collections import namedtuple

Note = namedtuple("Note", ["addressee", "thanks", "sting"])

sticky = Note(
    addressee="To whoever left two heroic drops in the pot:",
    thanks="thank you for the tasting menu,",
    sting="the rest of us will be savoring it in shifts.",
)


def render(note: Note) -> str:
    rendered = f"{note.addressee} {note.thanks} {note.sting}"
    if len(rendered) > 180 or len(rendered.splitlines()) != 1:
        raise ValueError("sticky note must be a single line of at most 180 characters")
    return rendered


if __name__ == "__main__":
    text = render(sticky)
    print(text)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as out:
            out.write(text + "\n")
    except OSError:
        pass
