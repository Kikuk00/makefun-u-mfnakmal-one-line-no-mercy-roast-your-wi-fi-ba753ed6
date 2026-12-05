"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single fixed roast line to ``entry.txt`` inside the output
directory given by the ``MAKEFUN_OUTPUT_DIR`` environment variable
(``/output`` by default).

The program is fully deterministic: no network, no randomness, no
file reads outside this program, standard library only.
"""

import os

LINE = (
    "My Wi-Fi has full bars and zero shame \u2014 "
    "it drops during every call that matters and works perfectly "
    "at 3 a.m. when nobody needs it."
)

OUTPUT_FILENAME = "entry.txt"
MAX_CHARS = 180


def validate(text: str) -> None:
    """Check *text* against the bounty gate; raise ValueError if it fails."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"line must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if text != text.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    for char in text:
        if char == "\n":
            continue
        if ord(char) < 0x20 or ord(char) == 0x7F:
            raise ValueError(f"control character not allowed: U+{ord(char):04X}")
    if "\n" in text:
        raise ValueError("line must be exactly one line")


def main() -> None:
    validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(path, "wb") as handle:
        handle.write((LINE + "\n").encode("utf-8"))
    # Re-read the written file and re-validate it, exactly as the gate sees it.
    with open(path, "rb") as handle:
        raw = handle.read()
    text = raw.decode("utf-8")  # raises UnicodeDecodeError if not valid UTF-8
    if text != LINE + "\n":
        raise ValueError("written file does not match the validated line exactly")
    validate(text[:-1])
    # The written bytes must be exactly the line plus one newline.
    assert raw == (LINE + "\n").encode("utf-8")


if __name__ == "__main__":
    main()
