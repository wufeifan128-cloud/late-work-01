"""Late to work excuse entry.

Ridiculous but believable enough to say to a manager: the
bus, the umbrella and the dignity all left without her.
"""

import os

LINE = (
    "Sorry I'm late — my bus, my umbrella and my dignity all "
    "left without me, and I had to chase down at least one "
    "of the three."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
