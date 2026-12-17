"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes one subject line (at most 200 characters) to /output/entry.txt:
a bug report whose reporter is obviously the one at fault. The app
charged the reporter twice -- for the subscription the reporter
bought twice, to be safe. The blunder convicts itself in the last
four words, and the reporter never notices.
"""

import os

# The bug-report subject line: 72 characters, inside the 1-200 gate.
LINE = "The app charged me twice for the subscription I bought twice to be safe."


def check_line(text):
    """Gate conditions: UTF-8 text of 1 to 200 characters, not only space.

    The judge reads exactly this one line, so it must also carry the
    self-own in plain sight: charged twice up front, bought twice in
    the middle, and the oblivious motive landing last.
    """
    assert 1 <= len(text) <= 200, len(text)
    assert text.strip()
    assert "\n" not in text
    assert "charged me twice" in text
    assert "the subscription" in text
    assert "bought twice" in text
    # The mirror is the joke: two charges, two purchases, one reporter
    # who sees only the first pair and reports it as the bug.
    assert text.count("twice") == 2
    assert text.endswith("to be safe.")
    return text


def main():
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
