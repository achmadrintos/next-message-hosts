"""One mock-official ruling that makes replying too expensive."""

import os
from pathlib import Path

# The trick is a consequence, not an argument: the next person to
# type inherits hosting, paying, and explaining the thread to Grandma.
RULING = (
    "Official ruling: whoever sends the next message is volunteering "
    "to host, pay, and explain this thread to Grandma."
)
MAX_CHARS = 280
MAX_WORDS = 25


def validate(message: str) -> str:
    if "\n" in message or not message.strip():
        raise ValueError("a single reply, a single line")
    if len(message) > MAX_CHARS:
        raise ValueError(f"{len(message)} chars; gate is {MAX_CHARS}")
    if len(message.split()) > MAX_WORDS:
        raise ValueError(f"{len(message.split())} words; brief is {MAX_WORDS}")
    if "next message" not in message:
        raise ValueError("the ruling must price the next reply")
    if "Grandma" not in message:
        raise ValueError("every thread fears Grandma")
    return message


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(validate(RULING) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
