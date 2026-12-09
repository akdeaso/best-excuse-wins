"""Best Excuse Wins - make.fun entry.

Writes one single-sentence excuse for missing a deadline
(gate: 1-140 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt).
"""

import os

TEXT = (
    "I ran rm -rf on the release folder at 03:12, and my backup drive "
    "has refused to speak to me ever since."
)

MAX_CHARS = 140

_FORBIDDEN = set(range(0x00, 0x20)) | {0x7F, 0x85, 0x2028, 0x2029}


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry text is empty or whitespace only")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry text is %d characters, over the %d gate" % (len(text), MAX_CHARS)
        )
    for ch in text:
        if ord(ch) in _FORBIDDEN:
            raise ValueError("entry text holds forbidden character U+%04X" % ord(ch))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, no extra lines")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    import re

    if not re.search(r"\b\d{2}:\d{2}\b", text):
        raise ValueError("excuse must carry an exact timestamp")
    return text


def main():
    text = validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    out_path = os.path.join(out_dir, "entry.txt") if out_dir else "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
