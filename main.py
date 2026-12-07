"""The Friday Ship Lie-Off entry.

Writes one line to /output/entry.txt: the most convincing lie a
developer tells themselves right before shipping on a Friday.
"""

# The lie itself: blame the flaky tests, shrink the diff, promise a
# phone-at-dinner rescue, then push the button anyway.
LINE = (
    "The tests are flaky, not the code \u2014 the diff is tiny, "
    "and if it breaks, I'll fix it from my phone at dinner. Ship it."
)


MAX_CHARS = 140


def validate(text):
    """Check the line meets the gate: one non-blank line, 1-140 chars."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    return text


def main():
    line = validate(LINE)
    out_path = "/output/entry.txt"
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)} characters to {out_path}")


if __name__ == "__main__":
    main()

