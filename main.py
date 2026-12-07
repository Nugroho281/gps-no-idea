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

MAX_CHARS = 200


def validate(line: str) -> str:
    """The gate takes 1-200 UTF-8 chars: refuse a line that cannot pass it."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over the 200 cap")
    return line


def render() -> str:
    return validate(LINE)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(render())


if __name__ == "__main__":
    main()
