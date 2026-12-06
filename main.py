#!/usr/bin/env python3
"""Writes one bold, checkable 2027 prediction about Bitcoin and AI to entry.txt.

Standard library only, no network, no arguments. The output folder comes from
MAKEFUN_OUTPUT_DIR (default /output). The folder is only created when missing;
its permissions and owner are never touched.
"""
import os
import sys

MAX_CHARS = 180
REQUIRED_WORDS = ("Bitcoin", "AI", "2027")

TEXT = (
    "Before Bitcoin's block 1,000,000 lands in May 2027, an AI finds a consensus "
    "bug in Bitcoin Core — and BTC sinks below $30,000 the day the CVE is published."
)


def check_text(text):
    """Raise ValueError unless the text passes the gate: 1 to 180 characters,
    one line, not only white space, and naming Bitcoin, AI and 2027."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("text must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("text is only white space")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("text must be one line without surrounding white space")
    for word in REQUIRED_WORDS:
        if word not in text:
            raise ValueError("text must name %s" % word)


def write_entry(text, out_dir):
    """Write the text as UTF-8 with no trailing newline, then read it back."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        if handle.read() != data:
            raise OSError("read-back of %s does not match the text" % path)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        check_text(TEXT)
        write_entry(TEXT, out_dir)
    except (ValueError, OSError) as error:
        sys.stderr.write("entry not written: %s\n" % error)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
