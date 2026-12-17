"""Cat's Out-of-Office: writes the cat's one-line auto-reply.

The program is deterministic: it always writes the same single line to
/output/entry.txt (or ./entry.txt when /output is unavailable, so the
entry can be smoke-tested locally).
"""

import os

LINE = (
    "Auto-reply: my human is on vacation, the house is mine, and your "
    "email has been sat upon. I shall release it when I feel like it. "
    "I will not feel like it."
)


def output_path() -> str:
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> None:
    # Gate self-check: 1-200 characters, not only white space.
    assert LINE.strip(), "line must not be blank"
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate allows 1-200"
    assert "\n" not in LINE, "the auto-reply is one line"
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
