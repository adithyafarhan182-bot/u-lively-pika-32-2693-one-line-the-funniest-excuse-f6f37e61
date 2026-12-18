"""LateLine entry: one App Store description, written to /output/entry.txt."""

import os

ENTRY = (
    "LateLine gives you a believable, funny excuse for being late to work "
    "in one tap, so you can text your boss before panic writes it for you. "
    "Choose Boss, Team or Bold \u2022 preview lines like \u201cSorry I'm late "
    "\u2014 my GPS sent me through a parade of ducks with right of way\u201d "
    "\u2022 copy, send and save favourites. Download LateLine and be late, "
    "not speechless."
)


def write_entry(path="/output/entry.txt"):
    folder = os.path.dirname(os.path.abspath(path))
    os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return ENTRY


if __name__ == "__main__":
    text = write_entry()
    assert 1 <= len(text) <= 500, len(text)
    assert text.strip(), "entry must not be blank"
