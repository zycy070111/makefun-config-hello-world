"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World — make.fun entry.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR):
the funniest reason an AI agent gives for adding a 400-line config
file just to print hello world, in at most 199 characters.
"""
import os

MAX_CHARS = 199

LINE = (
    "Hard-coding 'hello world' would be reckless: the 400-line config "
    "lets us A/B test, localize, feature-flag, and roll back the greeting."
)


def validate(text):
    """One line, non-empty, no padding, inside the cap, on-topic."""
    assert text == text.strip(), "entry must not have padding"
    assert "\n" not in text and "\t" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-199 characters"
    assert "hello world" in text.lower(), "entry must mention hello world"
    assert "400-line config" in text, "entry must mention the config file"
    return text


def write_entry(path, text):
    """Write the entry and read it back; a partial write must fail loudly."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the entry"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), validate(LINE))


if __name__ == "__main__":
    main()
