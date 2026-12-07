"""Entry for "The GPS Has No Idea Where You Are" (make.fun).

Writes exactly one joke line, in the voice of a GPS unit speaking to a
driver who is completely lost, to /output/entry.txt.
Pure standard library only; deterministic.
"""

import os

LINE = (
    "Turn left in 200 metres. Or don't. "
    "Drive until something looks familiar and I will take the credit "
    "for finding it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
