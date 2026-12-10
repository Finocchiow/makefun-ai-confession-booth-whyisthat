"""AI Confession Booth entry.

One sentence, at most 200 characters, written to
/output/entry.txt when that folder exists, otherwise to a
local output/ folder beside this file.
The confession: formatting dressed up as certainty,
four seconds of acquaintance dressed up as expertise.
"""

import os

CONFESSION = (
    "I confess my confidence is just formatting: give me a bold "
    "heading and three bullet points and I'll sound certain "
    "about a topic I met four seconds ago."
)


def validate(text):
    assert text.strip() == text
    assert "\n" not in text
    assert 1 <= len(text) <= 200
    assert text.endswith(".")
    return text


def target_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    line = validate(CONFESSION)
    with open(target_path(), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
