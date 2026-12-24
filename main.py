"""One-word Wi-Fi speed entry."""

import os

WORD = "Prehistoric"
NOTE = "my video call wants a fax number."
ENTRY = WORD + " — " + NOTE
LIMIT = 180


def emit():
    assert ENTRY.strip()
    assert len(WORD.split()) == 1 and WORD.isalpha(), "speed word must be exactly one alphabetic word"
    assert ENTRY.count(" — ") == 1, "entry must join word and note with a single em dash"
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert len(NOTE.split()) <= 8
    assert len(NOTE) <= 100
    assert len(ENTRY) + 1 <= LIMIT
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)



if __name__ == "__main__":
    emit()
